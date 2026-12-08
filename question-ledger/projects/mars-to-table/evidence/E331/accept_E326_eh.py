"""E-326 checks A1 to A7 (prereg_E326.md). Usage: python3 accept_E326.py [decoy scene.json for A5]"""
import json, asyncio, sys, subprocess
from playwright.async_api import async_playwright
URL = "file:///home/claude/m2t_site2/site/walkthrough/structures.html"
ARGS = ["--allow-file-access-from-files", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"]
REC = json.load(open("/home/claude/m2t_research/E331/structures_earth_EH.json"))
RECIDS = {r["id"] for r in REC["records"]}
P = {"ch_in": 7.64, "ch_out": 8.00, "ch_len": 13.7, "ring": 1.0, "room": 7.40, "floor": 6.94, "vessel_d": 7.70, "growth": 17.52, "commons": 16.52}
ILLUS = {"distance only, direction illustrative", "value printed, position not given"}
NONSOLID = {"outlinebox", "endoutline", "marker", "route", "outline"}

def static_checks(objs):
    out = {}
    recs = [o["rec"] for o in objs]
    out["A1_unknown_rec"] = sorted({r for r in recs if r not in RECIDS}); out["A1_missing_rec"] = sorted(RECIDS - set(recs))
    ch = [o for o in objs if o["kind"] == "chamber"]; rings = sorted(o["pos"][0] for o in objs if o["kind"] == "ring")
    v = [o for o in objs if o["kind"] == "vessel"]
    meas = {"ch_in": [o["d_in"] for o in ch], "ch_out": [o["d_out"] for o in ch], "ch_len": [o["len"] for o in ch],
            "ring": [b - a for a, b in zip(rings, rings[1:])], "room": [o["d"] for o in objs if o["kind"] == "liner"],
            "floor": [o["w"] for o in objs if o["kind"] == "floor"], "vessel_d": [o["d"] for o in v],
            "growth": [o["len"] for o in v if o["name"].startswith("G")], "commons": [o["len"] for o in v if o["name"].startswith("C1")]}
    out["A2"] = {k: (bool(vals) and all(abs(x - P[k]) <= 0.02 for x in vals), [round(x, 3) for x in vals[:3]]) for k, vals in meas.items()}
    und = [o for o in objs if o["rec"] in ("T01", "T14") or (o["rec"] == "T04" and o["kind"] != "marker")]
    out["A3_solid_undecided"] = [o["name"] for o in und if o["kind"] not in NONSOLID]
    out["A3_checked"] = len(und)
    return out

async def run():
    R = {}; errs = {"earth": [], "mars": []}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=ARGS)
        for site in ("earth", "mars"):
            for w, h in ((1280, 800), (390, 844)):
                pg = await b.new_page(viewport={"width": w, "height": h})
                pg.on("console", lambda m, s=site: errs[s].append(m.text) if m.type == "error" else None); pg.on("pageerror", lambda e, s=site: errs[s].append(str(e)))
                await pg.goto(URL + f"?site={site}"); await pg.wait_for_function("window.__st && window.__st.ready", timeout=60000); await pg.wait_for_timeout(800)
                if site == "earth" and w == 1280:
                    R["site_seen"] = await pg.evaluate("__st.site")
                    objs = await pg.evaluate("__st.objects")
                    names = sorted({o["name"] for o in objs if o["kind"] not in ("rack", "floor", "ring")}); bad = []
                    for n in names:
                        t = await pg.evaluate("n => __st.show(n)", n); o = next(x for x in objs if x["name"] == n)
                        if "How sure:" not in t["text"] or o["status"] not in t["text"]: bad.append(("status", n))
                        if o["status"] in ILLUS and "illustrative" not in (n + t["text"]): bad.append(("illus", n))
                    R["A4"] = {"panels_checked": len(names), "bad": bad, "partner_objects": sum(1 for o in objs if o["status"].startswith("partner"))}
                    R["title"] = await pg.title()
                    for v in ("base", "inside", "site"):
                        await pg.evaluate(f"__st.go('{v}')") if v != "inside" else await pg.click("#vInside")
                        await pg.wait_for_timeout(400); await pg.screenshot(path=f"/home/claude/m2t_research/E326/shot_{v}.png")
                elif w == 390:
                    await pg.screenshot(path=f"/home/claude/m2t_research/E326/shot_phone_{site}.png")
                await pg.close()
        await b.close()
    R["A7_console_errors"] = errs
    return R

if __name__ == "__main__":
    if len(sys.argv) > 1:
        print(json.dumps(static_checks(json.load(open(sys.argv[1]))["objects"]), indent=1)); sys.exit()
    scene = json.load(open("/home/claude/m2t_site2/site/walkthrough/data/structures_earth.json"))
    R = static_checks(scene["objects"]); R.update(asyncio.run(run()))
    m = subprocess.run(["python3", "/home/claude/m2t_research/E324/accept_E324.py"], capture_output=True, text=True, cwd="/home/claude/m2t_research/E324")
    try:
        M = json.loads(m.stdout); R["A6_mars"] = dict(A1=not M["A1_unknown_rec"] and not M["A1_missing_rec"], A2=all(v[0] for v in M["A2"].values()), A3=all(v[0] for v in M["A3"].values()), A4=not M["A4"]["bad"] and M["A4"]["partner_children"] == 0, A7=not M["A7_console_errors"], E322='"all": true' in M["A6_tail"][-1])
    except Exception as e:
        R["A6_mars"] = f"could not read: {e}; {m.stdout[-300:]} {m.stderr[-300:]}"
    print(json.dumps(R, indent=1, default=str))
