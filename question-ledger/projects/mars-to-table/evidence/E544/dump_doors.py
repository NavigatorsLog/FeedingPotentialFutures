"""E-544: the doorways in world coordinates, with the leaf shut and on its way (0 to 90 degrees). python3 dump_doors.py PAGE_DIR OUT_DIR. AI safety gate not yet passed; human review required (DR-25)."""
import asyncio, base64, json, os, sys
import numpy as np
from playwright.async_api import async_playwright
PAGE, OUT = os.path.abspath(sys.argv[1]), sys.argv[2]; os.makedirs(OUT, exist_ok=True)
JS = r"""(a)=>{const f=__fpf,T=f.T;const h=f.HL[a.i].h;h.userData.near(true);h.userData.pose(a.deg);const g=(f.HL[a.i].id||h.userData.id).startsWith('HT-SP')?h:h.parent;let r=g;while(r){r.visible=true;r=r.parent}g.updateMatrixWorld(true);const out=[];g.traverse(e=>{if(!e.isMesh)return;let p=e;while(p&&!p.userData.part)p=p.parent;const pt=e.geometry.attributes.position,ix=e.geometry.index,n=ix?ix.count:pt.count,o=new Float32Array(n*3),v=new T.Vector3();let k=0;for(let j=0;j<n;j++){v.fromBufferAttribute(pt,ix?ix.getX(j):j).applyMatrix4(e.matrixWorld);o[k++]=v.x;o[k++]=v.y;o[k++]=v.z}let s="";const b=new Uint8Array(o.buffer);for(let i=0;i<b.length;i+=32768)s+=String.fromCharCode.apply(null,b.subarray(i,i+32768));let q=e,leaf=false;while(q){if(q===h.userData.hinge)leaf=true;q=q.parent}out.push({part:p?.userData.part||'',leaf,b:btoa(s)})});return [h.userData.id,out]}"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--allow-file-access-from-files"])
        c = await b.new_page(viewport={"width": 300, "height": 200}); await c.goto(f"file://{PAGE}/base.html?place=spine&site=moon&shot=1&detail=high"); await c.wait_for_function("window.__fpf&&__fpf.ready", timeout=240000)
        n = await c.evaluate("()=>{__fpf.ren.setAnimationLoop(null);return __fpf.HL.length}")
        for i in range(n):
            meta = []; pts = []
            for deg in (0, 15, 30, 45, 60, 75, 90):
                hid, o = await c.evaluate(JS, dict(i=i, deg=deg))
                for e in o:
                    if deg and not e["leaf"]: continue
                    t = np.frombuffer(base64.b64decode(e["b"]), np.float32).reshape(-1, 3, 3); meta.append(dict(part=e["part"], leaf=e["leaf"], deg=deg, n=len(t))); pts.append(t)
            a = np.concatenate(pts); np.save(f"{OUT}/{hid}.npy", a); json.dump(meta, open(f"{OUT}/{hid}.json", "w")); print(hid, len(a), a.reshape(-1, 3).min(0).round(2), a.reshape(-1, 3).max(0).round(2))
        await b.close()
asyncio.run(main())
