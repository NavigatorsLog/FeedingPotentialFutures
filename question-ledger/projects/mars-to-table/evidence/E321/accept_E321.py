"""E-321 acceptance checks A1 to A4 and A6 for a walkthrough module (argument 1 or 2), headless Chrome from disk. Derived from E-319's test."""
import json, sys, asyncio
from playwright.async_api import async_playwright
M = sys.argv[1]
PAGE = "file:///home/claude/m2t_site2/site/walkthrough/index.html?m=" + M
REC = json.load(open("/home/claude/m2t_research/E318/connections_D300.json" if M == "1" else "/home/claude/m2t_research/E320/connections_D310_D320.json"))
STATUS = "Design, from drawing D-300 Rev EG. Connections reviewed by AI (E-318), not by a human. Nothing here is measured." if M == "1" else "Design, from drawings D-310 and D-320 Rev EG. Connections reviewed by AI (E-320), not by a human. Nothing here is measured."
async def main():
    res = {}; errs = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
        pg = await b.new_page(viewport={"width": 1280, "height": 800})
        pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None); pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto(PAGE); await pg.wait_for_function("window.__wt && window.__wt.ready", timeout=30000); await pg.wait_for_timeout(1500)
        wt = await pg.evaluate("({n: __wt.nodes, m: __wt.nodeMeshes, ids: Object.keys(Object.fromEntries(__wt.links.flatMap(l => [[l.from,1],[l.to,1]])))})")
        ends = sorted({e for r in REC["records"] for e in (r["from"], r["to"])})
        nodeids = await pg.evaluate("Array.from(document.querySelectorAll('#pick option')).map(o => o.value).filter(Boolean)")
        res["A1"] = dict(pass_=all(e in nodeids for e in ends) and wt["n"] == wt["m"], ends=len(ends), missing=[e for e in ends if e not in nodeids])
        src = await pg.evaluate("__wt.pipeSources")
        res["A2"] = dict(pass_=all(" Rev EG, drawing line " in s and s.split(" | ")[1] for s in src), pipes=len(src))
        miss = []; st_ok = True
        for r in REC["records"]:
            for a, b2 in ((r["from"], r["to"]), (r["to"], r["from"])):
                txt = await pg.evaluate("id => __wt.showNode(id)", a)
                if b2 not in txt or r["line"] not in txt: miss.append(f"{a} -> {b2} ({r['line']})")
                if STATUS not in txt: st_ok = False
        res["A3"] = dict(pass_=not miss, checked=2 * len(REC["records"]), missing=miss[:10])
        lay = await pg.inner_text("#layout"); top = await pg.inner_text("#status")
        res["A4"] = dict(pass_=st_ok and STATUS in top and lay.startswith("Schematic"), panels_with_status=st_ok)
        await pg.evaluate("id => __wt.showNode(id)", "TK-NS-Gn" if M == "1" else "HX-Gn"); await pg.wait_for_timeout(500)
        shot = f"/home/claude/m2t_research/E321/accept_screenshot_m{M}.png"; await pg.screenshot(path=shot)
        canvas = await pg.evaluate("""() => { const c = document.querySelector('#view canvas'); const g = document.createElement('canvas'); g.width = 200; g.height = 120;
            const k = g.getContext('2d'); k.drawImage(c, 0, 0, 200, 120); const d = k.getImageData(0, 0, 200, 120).data; let s = 0, s2 = 0, n = d.length / 4;
            for (let i = 0; i < d.length; i += 4) { const v = (d[i] + d[i+1] + d[i+2]) / 3; s += v; s2 += v * v; } const m = s / n; return Math.sqrt(s2 / n - m * m); }""")
        res["A6"] = dict(pass_=not errs and canvas > 8.0, console_errors=errs[:5], pixel_sd=round(canvas, 2), floor=8.0)
        await b.close()
    res["all"] = all(v["pass_"] for k, v in res.items() if k.startswith("A"))
    json.dump(res, open(f"/home/claude/m2t_research/E321/accept_result_m{M}.json", "w"), indent=1); print(json.dumps({k: (v["pass_"] if isinstance(v, dict) else v) for k, v in res.items()}))
asyncio.run(main())
