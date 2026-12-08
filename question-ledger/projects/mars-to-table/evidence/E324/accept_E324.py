"""E-324 checks A1 to A7 (prereg_E324.md). Usage: python3 accept_E324.py [scene.json for A5 decoy run]
A1 to A4 and A7 in headless Chrome from disk; A5 runs the same static validator on a planted scene; A6 reruns accept_E322.py."""
import json, asyncio, math, sys, subprocess
from playwright.async_api import async_playwright
SITE = "/home/claude/m2t_site2/site/walkthrough"
URL = f"file://{SITE}/structures.html"
ARGS = ["--allow-file-access-from-files", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"]
REC = json.load(open("/home/claude/m2t_research/E323/structures_mars.json"))
RECIDS = {r["id"] for r in REC["records"]}
PRINTED = {"vessel_d": 7.70, "growth_overall": 17.52, "commons_overall": 16.52, "spine_d": 3.44, "spine_len": 26.1, "pitch": 8.70, "gap": 1.0, "floor_w": 6.94}
ILLUS = {"distance only, direction illustrative", "value printed, position not given"}

def static_checks(objs):
    """A1 both ways and A2 from the scene's own measures; returns dict of results."""
    out = {}
    recs = [o["rec"] for o in objs]
    out["A1_unknown_rec"] = sorted({r for r in recs if r not in RECIDS})
    out["A1_missing_rec"] = sorted(RECIDS - set(recs))
    v = [o for o in objs if o["kind"] == "vessel"]
    g = [o for o in v if o["name"].startswith("G")]; c = [o for o in v if o["name"] == "C1"]
    sp = [o for o in objs if o["rec"] == "S01" and o["kind"] == "cyl"]
    xs = sorted(o["pos"][0] for o in v if o["name"] in ("C1", "G2", "G4"))
    fl = [o for o in objs if o["kind"] == "floor"]
    meas = {"vessel_d": [o["measure"]["d"] for o in v], "growth_overall": [o["measure"]["len"] for o in g], "commons_overall": [o["measure"]["len"] for o in c],
            "spine_d": [o["measure"]["d"] for o in sp], "spine_len": [o["measure"]["len"] for o in sp], "pitch": [b - a for a, b in zip(xs, xs[1:])],
            "gap": [b - a - 7.70 for a, b in zip(xs, xs[1:])], "floor_w": [o["measure"]["w"] for o in fl]}
    out["A2"] = {k: (all(abs(x - PRINTED[k]) <= 0.02 for x in vals) and bool(vals), [round(x, 3) for x in vals[:3]]) for k, vals in meas.items()}
    return out

async def main():
    R = {}; errs = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=ARGS)
        for w, h in ((1280, 800), (390, 844)):
            pg = await b.new_page(viewport={"width": w, "height": h})
            pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None); pg.on("pageerror", lambda e: errs.append(str(e)))
            await pg.goto(URL); await pg.wait_for_function("window.__st && window.__st.ready", timeout=60000); await pg.wait_for_timeout(800)
            if w == 1280:
                objs = await pg.evaluate("__st.objects"); C = await pg.evaluate("__st.base_centre")
                R.update(static_checks(objs))
                # A3 distances from the base centre
                d = {}
                for o in objs:
                    if o["kind"] in ("reactor", "pad"):
                        dist = math.hypot(o["pos"][0] - C[0], o["pos"][2] - C[2]) / 1000
                        want = 3.06 if o["kind"] == "reactor" else 2.0
                        d[o["name"][:9]] = (abs(dist - want) / want <= 0.01, round(dist, 3))
                R["A3"] = d
                # A4 status shown, partner objects empty, illustrative labels present
                names = sorted({o["name"] for o in objs if o["kind"] not in ("rack", "floor", "placement", "psv")})
                bad = []
                for n in names:
                    t = await pg.evaluate("n => __st.show(n)", n)
                    o = next(x for x in objs if x["name"] == n)
                    if "How sure:" not in t["text"] or o["status"] not in t["text"]: bad.append(("status", n))
                    if o["status"] in ILLUS and "illustrative" not in (n + t["text"]): bad.append(("illus", n))
                partners = [o for o in objs if o["status"].startswith("partner")]
                R["A4"] = {"panels_checked": len(names), "bad": bad, "partner_objects": len(partners), "partner_children": sum(o["children"] for o in partners)}
                await pg.screenshot(path="/home/claude/m2t_research/E324/shot_base.png")
                await pg.evaluate("__st.go('site')"); await pg.wait_for_timeout(500); await pg.screenshot(path="/home/claude/m2t_research/E324/shot_site.png")
                await pg.click("#vInside"); await pg.wait_for_timeout(500); await pg.screenshot(path="/home/claude/m2t_research/E324/shot_inside.png")
            else:
                await pg.screenshot(path="/home/claude/m2t_research/E324/shot_phone.png")
            await pg.close()
        await b.close()
    R["A7_console_errors"] = errs
    return R

if __name__ == "__main__":
    if len(sys.argv) > 1:   # A5: same static checks on a planted scene file
        objs = json.load(open(sys.argv[1]))["objects"]; print(json.dumps(static_checks(objs), indent=1)); sys.exit()
    R = asyncio.run(main())
    a6 = subprocess.run(["python3", "/home/claude/m2t_research/E322/accept_E322.py"], capture_output=True, text=True, cwd="/home/claude/m2t_research/E322")
    R["A6_tail"] = a6.stdout.strip().splitlines()[-3:] if a6.stdout else a6.stderr[-400:]
    print(json.dumps(R, indent=1, default=str))
