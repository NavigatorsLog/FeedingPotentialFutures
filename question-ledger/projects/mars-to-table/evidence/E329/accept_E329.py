"""E-329 checks G5, G6 (page), G8 and G9; G1 to G4, G6 (data) and G7 come from validate_geo.py. Usage: python3 accept_E329.py"""
import json, asyncio, subprocess, shutil, os
from playwright.async_api import async_playwright
SITE = "/home/claude/m2t_site2/site/walkthrough"
ARGS = ["--allow-file-access-from-files", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"]
TAGW = {"source": "printed", "derived": "worked out", "assumption": "modelling choice [CL]", "placeholder": "placeholder"}

async def page_checks():
    R = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=ARGS)
        for site in ("mars", "earth", "moon"):
            pg = await b.new_page(viewport={"width": 1280, "height": 800}); errs = []
            pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
            await pg.goto(f"file://{SITE}/structures.html?site={site}"); await pg.wait_for_function("window.__st && window.__st.ready", timeout=60000); await pg.wait_for_timeout(600)
            objs = await pg.evaluate("__st.objects"); seen = set(); bad = []; weak_flag_missing = []
            for o in objs:
                if o["name"] in seen: continue
                seen.add(o["name"]); t = (await pg.evaluate("n => __st.show(n)", o["name"]))["text"]
                if o["symbol"]:
                    if "Drawn as a symbol" not in t: bad.append((o["name"], "symbol"))
                    continue
                for k, g in (o["geo"] or {}).items():
                    if TAGW[g["tag"]] not in t: bad.append((o["name"], k, g["tag"]))
                if o["status"] == "dimensioned" and any(g["tag"] in ("assumption", "placeholder") for g in (o["geo"] or {}).values()) and "some sizes drawn here are not" not in t:
                    weak_flag_missing.append(o["name"])
            holds = await pg.evaluate("__st.holds"); li = await pg.evaluate("Array.from(document.querySelectorAll('#holds li')).map(x => x.textContent)")
            R[site] = {"panels": len(seen), "G5_bad": bad, "G5_weak_flag_missing": weak_flag_missing, "schema": await pg.evaluate("__st.schema"),
                       "G6_page_missing": [h for h in holds if not any(x.startswith(h + ":") for x in li)], "holds_listed": len(li), "errors": errs}
            await pg.close()
        # G8: a data file with the wrong schema is refused
        tmp = "/tmp/wt_g8"; shutil.rmtree(tmp, ignore_errors=True); shutil.copytree(SITE, tmp)
        p_js = f"{tmp}/data/structures_mars.js"; s = open(p_js).read().replace('"schema": "structures/2"', '"schema": "structures/1"'); open(p_js, "w").write(s)
        pg = await b.new_page(); await pg.goto(f"file://{tmp}/structures.html"); await pg.wait_for_timeout(2500)
        R["G8"] = {"refused": await pg.evaluate("!!(window.__st && window.__st.refused)"), "message": (await pg.inner_text("#view"))[:120], "canvas": await pg.evaluate("document.querySelectorAll('#view canvas').length")}
        await b.close()
    return R

if __name__ == "__main__":
    R = asyncio.run(page_checks())
    e = subprocess.run(["python3", "/home/claude/m2t_research/E328/accept_E328.py"], capture_output=True, text=True, cwd="/home/claude/m2t_research/E328")
    try:
        M = json.loads(e.stdout)
        R["G9"] = dict(moon=not M["A1_unknown_rec"] and not M["A1_missing_rec"] and all(v[0] for v in M["A2"].values()) and all(M["A3"].values()) and not M["A4"]["bad"], earth_mars_modules=M["A6"], console=M["A7_console_errors"])
    except Exception as err:
        R["G9"] = f"could not read: {err}; {e.stdout[-300:]} {e.stderr[-300:]}"
    print(json.dumps(R, indent=1, default=str))
