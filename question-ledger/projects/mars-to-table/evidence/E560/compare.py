"""E-560: the same page with and without joining: are the pictures and the taps the same? python3 compare.py PAGE OUT.json [control|hide]  AI safety gate not yet passed; human review required (DR-25)."""
import asyncio, sys, json, base64, io, numpy as np
from PIL import Image
from playwright.async_api import async_playwright
P, out = sys.argv[1:3]; mode = sys.argv[3] if len(sys.argv) > 3 else ""
SET = """async([p,room,cover,hide])=>{const f=__fpf;f.ren.setAnimationLoop(null);f.st.cover=cover||f.st.cover;if(room)f.st.room=room;f.go(p,{cut:true});f.ren.setAnimationLoop(null);f.robotAt(3);f.wind.value=1;if(hide){let n=0;f.scene.traverseVisible(e=>{if(e.userData.part===hide&&e.isMesh){e.visible=false;n++}})}f.frame1();f.frame1();document.querySelectorAll('.spot,.dots,#dots').forEach(e=>e.style.display='none');return f.ren.domElement.toDataURL('image/png')}"""
TAP = """(n)=>{const f=__fpf,T=f.T,r=new T.Raycaster(),o=[];r.far=400;f.cam.updateMatrixWorld(true);const vis=o=>{while(o){if(!o.visible)return false;o=o.parent}return true};for(let i=0;i<n;i++)for(let j=0;j<n;j++){r.setFromCamera(new T.Vector2((i+.5)/n*2-1,1-(j+.5)/n*2),f.cam);const h=r.intersectObject(f.scene,true).find(x=>{let q=x.object;if(!vis(q))return false;if(q.material?.side===T.BackSide&&x.face&&!(x.face.normal.clone().transformDirection(q.matrixWorld).dot(r.ray.direction)>0))return false;while(q&&!q.userData.part)q=q.parent;x.part=q?.userData.part;return !!x.part});o.push(h?h.part+' '+h.distance.toFixed(3):'-')}return o}"""
V = [("outside", "", "cut"), ("outside", "", "off"), ("outside", "", "full"), ("growth", "G1", ""), ("growth", "G3", ""), ("aisle", "G4", ""), ("under", "G2", ""), ("commons", "", ""), ("cellar", "", ""), ("spine", "", ""), ("lock", "", ""), ("surface", "", ""), ("cell", "G1", ""), ("upper", "G2", "")]
async def main():
    R = []; bad = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--allow-file-access-from-files"])
        S = sys.argv[4] if len(sys.argv) > 4 else ""
        for scr, kw in (("phone", dict(viewport={"width": 412, "height": 760}, is_mobile=True, has_touch=True)), ("desk", dict(viewport={"width": 1000, "height": 640}))):
            for site in ("mars", "moon"):
                if S and S != scr + "-" + site: continue
                pg = []
                for l in ("0", "0" if mode == "control" else "1"): x = await b.new_context(**kw); c = await x.new_page(); await c.goto(f"file://{P}/base.html?place=spine&site={site}&shot=1&lite={l}", timeout=240000); await c.wait_for_function("window.__fpf&&__fpf.ready", timeout=240000); pg.append(c)
                names = await pg[0].evaluate("()=>Object.keys(__fpf.PL)"); R.append(names) if not R else None
                for v, room, cov in V:
                    if v not in names: continue
                    im = []; tp = []
                    for k, c in enumerate(pg): u = await c.evaluate(SET, [v, room, cov, "MDP-01" if mode == "hide" and k == 0 else ""]); im.append(np.asarray(Image.open(io.BytesIO(base64.b64decode(u.split(",")[1]))).convert("RGB"), int)); tp.append(await c.evaluate(TAP, 20))
                    d = (abs(im[0] - im[1]).max(2) > 12).mean(); t = sum(a != q for a, q in zip(*tp)); r = [scr, site, v, room or cov, round(100 * float(d), 4), t]; R.append(r); print(r, flush=True)
                    if d > .005 or t: bad.append(r)
                for c in pg: await c.context.close()
        await b.close()
    json.dump(dict(mode=mode, views=R, bad=bad), open(out, "w"), indent=0); print("PASS" if not bad else "DIFFERS", len(bad), "worst share of pixels %", max(r[4] for r in R[1:]))
asyncio.run(main())
