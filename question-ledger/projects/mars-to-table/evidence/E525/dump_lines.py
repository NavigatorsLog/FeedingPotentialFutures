"""E-525: triangles (as dump_model.py) and every pipe and rod with where it runs, room by room. Usage: python3 dump_lines.py PAGE_DIR OUT_DIR. AI safety gate not yet passed; human review required (DR-25)."""
import asyncio, base64, json, os, sys
import numpy as np
from playwright.async_api import async_playwright
s = open('/home/claude/e519w/dump_model.py').read(); JS = s.split("JS = r'''")[1].split("'''")[0]
PAGE, OUT = os.path.abspath(sys.argv[1]), sys.argv[2]; os.makedirs(OUT, exist_ok=True)
LINES = r"""(what)=>{const f=__fpf,T=f.T,g=what==="SP"?f.spine():what==="OUT"?f.out():f.R[what];g.updateMatrixWorld(true);const inv=g.matrixWorld.clone().invert(),o=[];g.traverse(e=>{for(const [part,mat,r,k,p] of e.userData.lines||[]){const m=inv.clone().multiply(e.matrixWorld);o.push({part,mat,r,pipe:k,pts:p.map(q=>new T.Vector3(...q).applyMatrix4(m).toArray())})}});return o}"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--allow-file-access-from-files"])
        c = await b.new_page(viewport={"width": 500, "height": 400}); await c.goto(f"file://{PAGE}/base.html?place=growth&site=moon&shot=1&detail=high"); await c.wait_for_function("window.__fpf&&__fpf.ready", timeout=240000)
        await c.evaluate("()=>{for(const n of ['G1','G2','G3','G4','C1']){__fpf.room(n);if(n!=='C1')__fpf.forSite(__fpf.R[n],'moon')}__fpf.ren.setAnimationLoop(null)}")
        for w in ("G1", "G2", "G3", "G4", "C1", "SP", "OUT"):
            if w == "OUT": await c.evaluate("()=>{__fpf.go('outside',{cut:true});__fpf.ren.setAnimationLoop(null)}")
            if w[0] == "G": await c.evaluate("(w)=>{const f=__fpf;f.st.room=w;f.R[w].visible=true;f.robotAt(0)}", w)
            d = await c.evaluate(JS, w); L = await c.evaluate(LINES, w); meta = []; pts = []
            for e in d: a = np.frombuffer(base64.b64decode(e["b"]), np.float32).reshape(-1, 3, 3); meta.append(dict(part=e["part"], move=e["move"], stage=e["stage"], mat=e["mat"], inst=e["inst"], n=len(a))); pts.append(a)
            np.save(f"{OUT}/{w}.npy", np.concatenate(pts)); json.dump(dict(meshes=meta, poses={}, lines=L), open(f"{OUT}/{w}.json", "w")); print(w, sum(m["n"] for m in meta), "triangles", len(L), "lines", sum(l["pipe"] for l in L), "pipes")
        await b.close()
asyncio.run(main())
