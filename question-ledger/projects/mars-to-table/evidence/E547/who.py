import asyncio, json, sys
from playwright.async_api import async_playwright
JS=r"""async()=>{const f=__fpf,T=f.T;for(const n of ['C1','G1','G3'])f.R[n]||f.room(n);f.go('spine',{cut:true});f.scene.updateMatrixWorld(true);const R=new T.Raycaster(),o=[];const t=(root,a)=>{R.set(new T.Vector3(...a),new T.Vector3(0,1,0));R.far=3;const L=[];root.traverse(m=>{if((m.isMesh||m.isInstancedMesh)&&!m.material?.transparent){const q=R.intersectObject(m,false)[0];if(q)L.push([m.userData.part||m.parent?.userData.part,+q.point.y.toFixed(3),+q.point.x.toFixed(2),+q.point.z.toFixed(2)])}});L.sort((p,q)=>p[1]-q[1]);o.push([a,L[0]])};
for(const x of [3.45,22.9])for(const z of [-.49,-.22,-.18,.09,.06,.34,.37])t(f.spine(),[x,.195+2.18,z]);const c=(u,w)=>{const p=f.R.C1.localToWorld(new T.Vector3(u,2.35,w));t(f.R.C1,[p.x,p.y,p.z])};for(const [u,w] of [[-.93,5.55],[-.57,5.55],[-.55,2.36],[-.11,2.36],[-.55,3.7],[-.11,3.7]])c(u,w);return o}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"])
        c=await b.new_page(viewport={"width":500,"height":400}); await c.goto("file:///home/claude/e502_walk/out_e547/base.html?place=spine&site=mars&shot=1"); await c.wait_for_function("window.__fpf&&__fpf.ready")
        for r in await c.evaluate(JS): print(r)
        await b.close()
asyncio.run(main())
