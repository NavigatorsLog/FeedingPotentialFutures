"""E-523: the robot's whole new round (three trays, 156 s). Part 1: robot, carried tray and stages against everything standing still at each stage of the round (sound.py's test). Part 2: every lift platform, and the tray and plants on it, against the bridge, carriage, arm and carried tray at every 0.1 s.
Usage: python3 robot_round_E523.py PAGE_DIR OUT.json. AI safety gate not yet passed; human review required (DR-25)."""
import asyncio, base64, json, os, sys, types, re
import numpy as np
from playwright.async_api import async_playwright
PAGE, OUTF = os.path.abspath(sys.argv[1]), sys.argv[2]
src = open("/home/claude/e519w/sound.py").read(); src = src[:src.rindex("main()")]; src = src.replace("D, OUTF = sys.argv[1:3];", "D, OUTF = '', '';").replace("ONLY = sys.argv[3].split(',') if len(sys.argv) > 3 else None; SKIP = sys.argv[4:]", "ONLY = None; SKIP = []"); sd = types.ModuleType("sd"); exec(src, sd.__dict__)
d = open("/home/claude/e519w/dump_model.py").read(); JS = d.split("JS = r'''")[1].split("'''")[0]
POSE = "(ts)=>{const f=__fpf,o={};ts.forEach((t,i)=>{f.robotAt(t);const u=f.R[f.st.room].userData;o[i]=[u.gantry.bridge.position.toArray(),u.gantry.carriage.position.toArray(),u.gantry.arm.position.toArray(),u.carry.position.toArray(),u.gantry.stages.map(e=>e.position.toArray())]});f.robotAt(ts[0]);return o}"
TWO = r"""(w)=>{const f=__fpf,T=f.T;f.st.room=w;const u=f.R[w].userData,R=f.R[w];const bx=(o,skip)=>{const b=new T.Box3();o.updateMatrixWorld(true);const inv=R.matrixWorld.clone().invert();o.traverse(e=>{if(!e.isMesh||e.isInstancedMesh||skip&&skip(e))return;e.geometry.boundingBox||e.geometry.computeBoundingBox();b.union(e.geometry.boundingBox.clone().applyMatrix4(inv.clone().multiply(e.matrixWorld)))});return b};
const gap=(a,b)=>Math.max(...["x","y","z"].map(k=>Math.max(a.min[k]-b.max[k],b.min[k]-a.max[k])));const worst={},last=new Map();f.robotAt(155.9);R.updateMatrixWorld(true);u.lifts.forEach(e=>last.set(e,e.position.y));
for(let t=0;t<156;t+=.1){f.robotAt(t);R.updateMatrixWorld(true);const g=u.gantry,ch=e=>{let p=e;while(p){if(p===g.carriage)return true;p=p.parent}return false},ar=e=>{let p=e;while(p){if(p===g.arm||g.stages.includes(p))return true;p=p.parent}return false};const M=[["bridge",bx(g.bridge,ch)],["carriage",bx(g.carriage,ar)],["arm",bx(g.arm)],["low stage",bx(g.stages[2])]];if(u.carry.visible)M.push(["carried tray",bx(u.carry)]);
 u.lifts.forEach(e=>{const y=e.position.y,mv=Math.abs(y-last.get(e))>1e-5;last.set(e,y);if(!mv)return;const c=e.position,L=new T.Box3(new T.Vector3(c.x-.288,c.y-.045,c.z-.3155),new T.Vector3(c.x+.288,c.y+.055,c.z+.3155));for(const [k,b] of M){const q=gap(L,b);if(!(k in worst)||q<worst[k][0])worst[k]=[+q.toFixed(3),+t.toFixed(1),[+e.position.x.toFixed(2),+y.toFixed(2)]]}})}f.robotAt(0);return worst}"""
REACH = r"""([w,i,phase])=>{const f=__fpf,u=f.R[w].userData;f.robotAt(3);u.lifts.forEach(e=>e.position.y=2.835);u.waiting.forEach(g=>g.visible=false);let x,z,y;if(i<8){const e=u.lifts[i];e.position.y=.90;x=e.position.x;z=e.position.z;y=.99}else{x=i===8?2.985:-2.985;z=-(1.3665-.010-.305);y=.935;const h=f.R[w].userData.solids.find(s=>s.name.startsWith("HS")&&Math.sign(s.x)===Math.sign(x));z=h.z}
const inner=Math.abs(x)<1,side=i>=8?Math.sign(x):inner?Math.sign(x):-Math.sign(x);u.carry.visible=phase===1;u.carry.userData.crop.visible=false;if(phase===0){const g=u.waiting[0];g.visible=true;g.position.set(x,y+.02,z)}u.syncLifts();const o={};let k=0;const P=()=>[u.gantry.bridge.position.toArray(),u.gantry.carriage.position.toArray(),u.gantry.arm.position.toArray(),u.carry.position.toArray(),u.gantry.stages.map(e=>e.position.toArray())];
u.setArm(x,y,z,side,phase);o[k++]=P();for(let q=y;q<=1.62;q+=.02){u.setArm(x,q+(phase?.002:0),z,side,phase);o[k++]=P()}u.setArm(x,y,z,side,phase);return [o,[+x.toFixed(3),+z.toFixed(3),side]]}"""
async def main():
    out = dict(still={}, moving={})
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--allow-file-access-from-files"])
        c = await b.new_page(viewport={"width": 500, "height": 400}); await c.goto(f"file://{PAGE}/base.html?place=growth&site=moon&shot=1&detail=high"); await c.wait_for_function("window.__fpf&&__fpf.ready", timeout=240000)
        await c.evaluate("()=>{for(const n of ['G1','G2','G3','G4']){__fpf.room(n);__fpf.forSite(__fpf.R[n],'moon')}__fpf.ren.setAnimationLoop(null)}")
        for w, cyc in (("G1", (0, 1, 2)), ("G2", (0, 1, 2)), ("G3", (0,)), ("G4", (0,))):
            await c.evaluate("w=>{__fpf.st.room=w;__fpf.R[w].visible=true}", w)
            def judge(poses, e, tag, ts):
                meta, pts = [], []
                for m in e: q = np.frombuffer(base64.b64decode(m["b"]), np.float32).reshape(-1, 3, 3); meta.append(dict(part=m["part"], move=m["move"], stage=m["stage"], mat=m["mat"], inst=m["inst"], n=len(q))); pts.append(q)
                T = np.concatenate(pts).astype(float); own = np.repeat(np.arange(len(meta)), [m["n"] for m in meta])
                for h in sd.robot(meta, poses, T, own):
                    if tag == "round" and h["mover"] == "arm" and h["mover_mat"] == "dark" and h["hits"] == "TRY-Gn" and h["deep_m"] < .013: continue      # the hooks sit 10 mm inside the wall slots
                    k = " ".join((w, tag, h["mover"], h["mover_mat"], "x", h["hits"], h["mat"])); out["still"][k] = max(out["still"].get(k, [0]), [h["deep_m"], round(ts[min(int(round(h["at_s"] * 10)), len(ts) - 1)], 1) if ts else 0, h["where"]])
            for n in cyc:
                for at, a, z in ((12.8, 10.7, 15.5), (22, 15.5, 33.5), (36.5, 33.5, 39), (43.3, 41.1, 43.35), (44.5, 43.75, 46.2), (3, 0, 8.4), (39.4, 0, 0), (39.8, 0, 0), (40.2, 0, 0), (40.6, 0, 0), (46.8, 0, 0), (47.3, 0, 0), (47.8, 0, 0)):
                    ts = [n * 52 + at] + ([n * 52 + a + .1 * i for i in range(int((z - a) / .1) + 1)] if z else []); poses = await c.evaluate(POSE, ts); judge(poses, await c.evaluate(JS, w), "round", ts)
            if w in ("G1", "G2"):
                out["moving"][w] = await c.evaluate(TWO, w)
                for i in range(10):
                    for ph in (1, 0): poses, at = await c.evaluate(REACH, [w, i, ph]); out.setdefault("reached", {})[f"{w} {i}"] = at; judge(poses, await c.evaluate(JS, w), f"reach {i} {'with tray' if ph else 'hooks back'}", [])
                await c.evaluate("()=>__fpf.robotAt(0)")
            json.dump(out, open(OUTF, "w"), indent=1); print(w, "done", flush=True)
        await b.close()
    print("still:", json.dumps(out["still"], indent=0)[:3000]); print("moving:", json.dumps(out["moving"])[:1800])
asyncio.run(main())
