"""E-328 checks A1 to A7 (prereg_E328.md). Usage: python3 accept_E328.py [decoy scene.json for A5]"""
import json, asyncio, sys, subprocess, math
from playwright.async_api import async_playwright
URL = "file:///home/claude/m2t_site2/site/walkthrough/structures.html"
ARGS = ["--allow-file-access-from-files", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"]
REC = json.load(open("/home/claude/m2t_research/E327/structures_moon.json")); RECIDS = {r["id"] for r in REC["records"]}
P = {"vessel_d": 7.70, "growth": 17.52, "commons": 16.52, "spine_d": 3.44, "spine_len": 26.1, "pitch": 8.70, "lock_len": 1.6, "lock_d": 2.2}
ILLUS = {"distance only, direction illustrative", "value printed, position not given"}

def static_checks(objs, C):
    out = {}; recs = [o["rec"] for o in objs]
    out["A1_unknown_rec"] = sorted({r for r in recs if r not in RECIDS}); out["A1_missing_rec"] = sorted(RECIDS - set(recs))
    v = [o for o in objs if o["kind"] == "vessel"]; xs = sorted(o["pos"][0] for o in v if o["name"] in ("C1", "G2", "G4"))
    sp = [o for o in objs if o["kind"] == "cyl" and o["name"] == "Spine SP"]; lk = [o for o in objs if o["kind"] == "cyl" and o["rec"] == "M08"]
    meas = {"vessel_d": [o["d"] for o in v], "growth": [o["len"] for o in v if o["name"].startswith("G")], "commons": [o["len"] for o in v if o["name"] == "C1"],
            "spine_d": [o["d"] for o in sp], "spine_len": [o["len"] for o in sp], "pitch": [b - a for a, b in zip(xs, xs[1:])], "lock_len": [o["len"] for o in lk], "lock_d": [o["d"] for o in lk]}
    out["A2"] = {k: (bool(vals) and all(abs(x - P[k]) <= 0.02 for x in vals), [round(x, 3) for x in vals[:3]]) for k, vals in meas.items()}
    out["A3"] = {o["name"][:8]: (abs(math.hypot(o["pos"][0] - C[0], o["pos"][2] - C[2]) / 1000 - o["dist_km"]) / o["dist_km"] <= 0.01) for o in objs if o["kind"] in ("reactor", "pad")}
    return out

async def run():
    R = {}; errs = {s: [] for s in ("moon", "earth", "mars")}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=ARGS)
        for site in ("moon", "earth", "mars"):
            for w, h in ((1280, 800), (390, 844)):
                pg = await b.new_page(viewport={"width": w, "height": h})
                pg.on("console", lambda m, s=site: errs[s].append(m.text) if m.type == "error" else None); pg.on("pageerror", lambda e, s=site: errs[s].append(str(e)))
                await pg.goto(URL + f"?site={site}"); await pg.wait_for_function("window.__st && window.__st.ready", timeout=60000); await pg.wait_for_timeout(800)
                if site == "moon" and w == 1280:
                    R["site_seen"] = await pg.evaluate("__st.site"); R["title"] = await pg.title()
                    objs = await pg.evaluate("__st.objects"); names = sorted({o["name"] for o in objs}); bad = []
                    for n in names:
                        t = await pg.evaluate("n => __st.show(n)", n); o = next(x for x in objs if x["name"] == n)
                        if "How sure:" not in t["text"] or o["status"] not in t["text"]: bad.append(("status", n))
                        if o["status"] in ILLUS and "illustrative" not in (n + t["text"]): bad.append(("illus", n))
                    partners = [o for o in objs if o["status"].startswith("partner")]
                    R["A4"] = {"panels_checked": len(names), "bad": bad, "partner_objects": len(partners), "partner_children": sum(o["children"] for o in partners)}
                    for v in ("base", "inside", "site"):
                        await (pg.click("#vInside") if v == "inside" else pg.evaluate(f"__st.go('{v}')")); await pg.wait_for_timeout(400)
                        await pg.screenshot(path=f"/home/claude/m2t_research/E328/shot_{v}.png")
                elif site == "moon":
                    await pg.screenshot(path="/home/claude/m2t_research/E328/shot_phone.png")
                await pg.close()
        await b.close()
    R["A7_console_errors"] = errs
    return R

if __name__ == "__main__":
    if len(sys.argv) > 1:
        s = json.load(open(sys.argv[1])); print(json.dumps(static_checks(s["objects"], s["base_centre"]), indent=1)); sys.exit()
    sc = json.load(open("/home/claude/m2t_site2/site/walkthrough/data/structures_moon.json"))
    R = static_checks(sc["objects"], sc["base_centre"]); R.update(asyncio.run(run()))
    e = subprocess.run(["python3", "/home/claude/m2t_research/E326/accept_E326.py"], capture_output=True, text=True, cwd="/home/claude/m2t_research/E326")
    try:
        E = json.loads(e.stdout)
        R["A6"] = dict(earth=not E["A1_unknown_rec"] and not E["A1_missing_rec"] and all(v[0] for v in E["A2"].values()) and not E["A3_solid_undecided"] and not E["A4"]["bad"], mars_and_modules=E["A6_mars"])
    except Exception as err:
        R["A6"] = f"could not read: {err}; {e.stdout[-300:]} {e.stderr[-300:]}"
    print(json.dumps(R, indent=1, default=str))
