"""E-565: the plants of each growth room as triangles. python3 crops_dump.py PAGE OUT_DIR   AI safety gate not yet passed; human review required (DR-25)."""
import asyncio, base64, sys, numpy as np
from playwright.async_api import async_playwright
CNT=r"""(w)=>{const g=__fpf.R[w],O=[];g.traverse(e=>{const p=e.userData.part||e.parent?.userData.part||'';if((e.isMesh)&&/^crop/.test(p)){let v=true,q=e;while(q&&q!==g){v=v&&q.visible;q=q.parent}O.push([p,e.isInstancedMesh?e.count:1,(e.geometry.index?e.geometry.index.count:e.geometry.attributes.position.count)/3,v,!!e.material.transparent,e.material.side])}});return O}"""
GET=r"""(w)=>{const f=__fpf,T=f.T,g=f.R[w];g.updateMatrixWorld(true);const inv=g.matrixWorld.clone().invert(),O=[];g.traverse(e=>{const p=e.userData.part||e.parent?.userData.part||'';if(!e.isInstancedMesh||!/^crop/.test(p))return;const q=e.geometry.index?e.geometry.toNonIndexed():e.geometry,a=new Float32Array(q.attributes.position.array),M=new Float32Array(e.count*16),m=new T.Matrix4(),b=inv.clone().multiply(e.matrixWorld);for(let i=0;i<e.count;i++){e.getMatrixAt(i,m);m.premultiply(b);M.set(m.elements,i*16)}const s=x=>{const B=new Uint8Array(x.buffer);let t='';for(let k=0;k<B.length;k+=32768)t+=String.fromCharCode(...B.subarray(k,k+32768));return btoa(t)};O.push([p,s(a),s(M)])});return O}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]); c=await b.new_page(viewport={"width":500,"height":400}); await c.goto(f"file://{sys.argv[1]}/base.html?place=growth&site=moon&shot=1&lite=0"); await c.wait_for_function("window.__fpf&&__fpf.ready",timeout=240000); await c.evaluate("()=>{const f=__fpf;f.ren.setAnimationLoop(null);for(const n of ['G1','G2','G3','G4'])f.room(n)}")
        for w in ("G1","G2","G3","G4"):
            n=await c.evaluate(CNT,w); print(w,len(n),'meshes',sum(x[1]*x[2] for x in n)/1e6,'M triangles',n[:5]); D={}
            for i,(p_,a,m) in enumerate(await c.evaluate(GET,w)): D[f"{i}|{p_}|g"]=np.frombuffer(base64.b64decode(a),np.float32).reshape(-1,3); D[f"{i}|{p_}|m"]=np.frombuffer(base64.b64decode(m),np.float32).reshape(-1,4,4).transpose(0,2,1)
            np.savez_compressed(f"{sys.argv[2]}/crops_{w}.npz",**D)
        await b.close()
asyncio.run(main())
