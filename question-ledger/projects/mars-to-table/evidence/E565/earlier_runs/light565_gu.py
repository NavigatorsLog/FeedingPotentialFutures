"""E-565 (light564.py with the corridor and the cellar at their true height): the escape light on the floor again, with the lamps where they hang now (eleven of them 75 mm further out) and the model as it is now. Rules and sums of E-547 D2. python3 light564.py PAGE OUT.json (from /home/claude/e547w)   AI safety gate not yet passed; human review required (DR-25)."""
import sys, json, re, asyncio, numpy as np
src = open("lampspots.py").read(); exec(src[:src.index("async def main")].replace("import asyncio, json, sys", "import asyncio, json, sys")); t = open("/home/claude/e502_walk/src_before_E564_y/lampspots.js").read(); L = json.loads(re.search(r"LAMPS = (\[\[.*?\]\]);", t, re.S)[1]); O = dict(C1=(4.35, -10.08, -1), G1=(4.35, 10.58, 1), G2=(13.05, -10.58, -1), G3=(13.05, 10.58, 1), G4=(21.75, -10.58, -1), CEL=(4.35, -10.08, -1))
old = json.load(open("lamps.json"))["lamps"]; W = json.load(open("ways.json")); pg, out = sys.argv[1:3]; K = []
for s, a, h, z, how in L:
    base = -2.25 if s == "CEL" else .195 if s[0] in "SL" else 0.   # E-565: lampspots.js gives the height in the frame of the base; SEE wants it from the floor of the space. light564.py added the floor twice, so its corridor and cellar are void
    if s in O: X, Z, sg = O[s]; K.append([s, X + sg * a, h - base, Z + sg * z, how])
    else: K.append([s, a, h - base, z, how])
d = [min([np.hypot(k[1] - q[1], k[3] - q[3]) for q in old if q[0] == k[0]] or [9]) for k in K]; print("lamps", len(K), "furthest from its old place", round(max(d), 3), "moved", sum(x > .03 for x in d))
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--allow-file-access-from-files"]); c = await b.new_page(viewport={"width": 500, "height": 400}); c.set_default_timeout(560000)
        await c.goto(f"file://{pg}/base.html?place=spine&site=mars&shot=1&lite=0"); await c.wait_for_function("window.__fpf&&__fpf.ready"); await c.evaluate("__fpf.ren.setAnimationLoop(null)"); await c.evaluate("()=>{const f=__fpf;f.go('spine',{cut:true});for(const n of ['C1','G1','G2','G3','G4'])if(!f.R[n])f.room(n)}"); m = await c.evaluate(SEE, [W, K]); await b.close(); return m
m = asyncio.run(main()); I = json.load(open("inputs_E547.json"))["light"]; V = lambda k: I[k]["v"]; R = {}
for s in sorted({p[0] for p in m["P"]}):
    pi = [i for i, p in enumerate(m["P"]) if p[0] == s]; ix = {i: k for k, i in enumerate(pi)}; lj = [j for j, l in enumerate(K) if l[0] == s]; jx = {j: k for k, j in enumerate(lj)}; A = np.zeros((len(lj), len(pi)))
    for j, i, g in m["S"]:
        if i in ix and j in jx: A[jx[j], ix[i]] = g * V("lamp_lm") / np.pi
    if not len(lj): continue
    E = A.sum(0); dead = min((E - a).min() for a in A); R[s] = dict(lamps=len(lj), points=len(pi), average=round(float(E.mean()), 1), least=round(float(E.min()), 2), most=round(float(E.max()), 1), one_dead=round(float(dead), 2), ok=bool(E.mean() >= V("average_lux") and E.min() >= V("least_lux") and E.max() / max(E.min(), 1e-9) <= V("ratio") and dead >= V("one_lamp_out_lux"))); print(s, R[s])
json.dump(R, open(out, "w"), indent=1)
