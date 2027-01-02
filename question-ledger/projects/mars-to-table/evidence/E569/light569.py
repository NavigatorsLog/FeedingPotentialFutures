"""E-565 (light564.py with the corridor and the cellar at their true height): the escape light on the floor again, with the lamps where they hang now (eleven of them 75 mm further out) and the model as it is now. Rules and sums of E-547 D2. python3 light565b.py PAGE OUT.json SITE [POSES.json: where the robot of each growth room stands, (x, height, z, side)] [LAMPS=file] (from /home/claude/e547w)   AI safety gate not yet passed; human review required (DR-25)."""
import sys, json, re, asyncio, numpy as np
LF = ([a[6:] for a in sys.argv if a.startswith("LAMPS=")] or ["/home/claude/e502_walk/src/lampspots.js"])[0]; AV = [a for a in sys.argv if not a.startswith("LAMPS=") and a not in ("HIDDEN", "NOPLANTS")]; SITE = AV[3]; AT = json.load(open(AV[4])) if len(AV) > 4 else {g: [.52, 1.62, .78, 1] for g in ("G1", "G2", "G3", "G4")}   # A7: parked, as robotAt(0) leaves it
exec(next(l for l in open("/home/claude/e565w/ray565.py") if l.startswith("def gone")))
src = open("lampspots.py").read(); exec(src[:src.index("async def main")].replace("import asyncio, json, sys", "import asyncio, json, sys")); t = open(LF).read(); L = json.loads(re.search(r"LAMPS = (\[\[.*?\]\]);", t, re.S)[1]); O = dict(B1=(4.35, 10.58, 1), B2=(13.05, -10.58, -1), B3=(13.05, 10.58, 1), B4=(21.75, -10.58, -1), C1=(4.35, -10.08, -1), G1=(4.35, 10.58, 1), G2=(13.05, -10.58, -1), G3=(13.05, 10.58, 1), G4=(21.75, -10.58, -1), CEL=(4.35, -10.08, -1))
old = json.load(open("lamps.json"))["lamps"]; W = json.load(open("ways.json")); pg, out = AV[1:3]; K = []
SEE = SEE.replace("s==='CEL'?-2.25:", "s==='CEL'?-2.25:s[0]==='B'?-2.33:").replace("p[0]==='CEL'?'C1':p[0]", "p[0]==='CEL'?'C1':p[0][0]==='B'?'G'+p[0][1]:p[0]").replace("s==='CEL'?'C1':s", "s==='CEL'?'C1':s[0]==='B'?'G'+s[1]:s")
for g, (X, Z, sg) in {k: v for k, v in O.items() if k[0] == "B"}.items():   # E-569: the two lanes under each growth room
    for n, w in dict(a=-3.3, b=-.75, c=3.5, d=6.55).items(): W["N"][g + n] = dict(space=g, p=[X, Z + sg * w])
    W["E"] += [[g + "a", g + "b", None], [g + "c", g + "d", None]]
for s, a, h, z, how in L:
    base = -2.25 if s == "CEL" else -2.33 if s[0] == "B" else .195 if s[0] in "SL" else 0.   # E-565: lampspots.js gives the height in the frame of the base; SEE wants it from the floor of the space. light564.py added the floor twice, so its corridor and cellar are void
    if s in O: X, Z, sg = O[s]; K.append([s, X + sg * a, h - base, Z + sg * z, how])
    else: K.append([s, a, h - base, z, how])
d = [min([np.hypot(k[1] - q[1], k[3] - q[3]) for q in old if q[0] == k[0]] or [9]) for k in K]; print("lamps", len(K), "furthest from its old place", round(max(d), 3), "moved", sum(x > .03 for x in d))
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--allow-file-access-from-files"]); c = await b.new_page(viewport={"width": 500, "height": 400}); c.set_default_timeout(560000)
        await c.goto(f"file://{pg}/base.html?place=spine&site={SITE}&shot=1&lite=0"); await c.wait_for_function("window.__fpf&&__fpf.ready"); await c.evaluate("__fpf.ren.setAnimationLoop(null)"); await c.evaluate("()=>{const f=__fpf;f.go('spine',{cut:true});for(const n of ['C1','G1','G2','G3','G4'])if(!f.R[n])f.room(n)}"); await c.evaluate("([s,a])=>{const f=__fpf;for(const n of ['G1','G2','G3','G4']){f.forSite(f.R[n],s);if(a[n]&&f.R[n].userData.setArm)f.R[n].userData.setArm(a[n][0],a[n][1],a[n][2],a[n][3],1,0);f.R[n].updateMatrixWorld(true)}}", [SITE, AT]); S2 = SEE if "HIDDEN" in sys.argv else SEE.replace("root.traverse(o=>{if(!no.has(o)&&", "root.traverse(o=>{let up=o,on=true;while(up&&up!==root){on=on&&up.visible;up=up.parent}if(on&&!no.has(o)&&"); assert ("HIDDEN" in sys.argv) or S2 != SEE; S2 = S2 if "NOPLANTS" in sys.argv else S2.replace("!/^crop|HV|CREW|ESCL|SIGN/", "!/HV|CREW|ESCL|SIGN/"); m = await c.evaluate(S2, [W, K]); await b.close(); return m
m = asyncio.run(main()); json.dump(dict(P=m["P"], S=m["S"], K=K), open(out.replace(".json", "_see.json"), "w")); I = json.load(open("inputs_E547.json"))["light"]; V = lambda k: I[k]["v"]; R = {}
for s in sorted({p[0] for p in m["P"]}):
    pi = [i for i, p in enumerate(m["P"]) if p[0] == s]; ix = {i: k for k, i in enumerate(pi)}; lj = [j for j, l in enumerate(K) if l[0] == s]; jx = {j: k for k, j in enumerate(lj)}; A = np.zeros((len(lj), len(pi)))
    for j, i, g in m["S"]:
        if i in ix and j in jx: A[jx[j], ix[i]] = g * V("lamp_lm") / np.pi
    if not len(lj): continue
    def ver(A): E = A.sum(0); dead = min((E - a).min() for a in A); return dict(lamps=len(lj), points=A.shape[1], average=round(float(E.mean()), 1), least=round(float(E.min()), 2), most=round(float(E.max()), 1), one_dead=round(float(dead), 2), ok=bool(E.mean() >= V("average_lux") and E.min() >= V("least_lux") and E.max() / max(E.min(), 1e-9) <= V("ratio") and dead >= V("one_lamp_out_lux")))
    X, Z, sg = O.get(s, (0, 0, 1)); q = [(sg * (m["P"][i][1] - X), sg * (m["P"][i][2] - Z)) for i in pi]; k = np.array([not gone(s, *v) for v in q]); R[s] = ver(A[:, k]); R[s]["with every point"] = {a: b for a, b in ver(A).items() if a in ("points", "least", "one_dead", "ok")}; print(s, R[s])
json.dump(R, open(out, "w"), indent=1)
