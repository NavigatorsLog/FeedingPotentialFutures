import asyncio
from playwright.async_api import async_playwright
JS='''()=>{const f=__fpf,T=f.T,o={};for(const n of ["G1","G2","G3","G4"]){f.room(n);const R=f.R[n];R.updateMatrixWorld(true);const inv=R.matrixWorld.clone().invert(),v=new T.Vector3(),q=new T.Matrix4();R.traverse(m=>{if(!m.isMesh)return;let e=m;while(e&&!e.userData.part)e=e.parent;const id=e?.userData.part;if(!id||id==="FLR"||id.startsWith("SHL"))return;const P=m.geometry.attributes.position,N=m.isInstancedMesh?m.count:1;for(let k=0;k<N;k++){const W=m.matrixWorld.clone();if(m.isInstancedMesh){m.getMatrixAt(k,q);W.multiply(q)}W.premultiply(inv);for(let i=0;i<P.count;i++){v.fromBufferAttribute(P,i).applyMatrix4(W);if(Math.abs(v.z)>6.83)continue;const r=Math.hypot(v.x,v.y-1.275);if(v.y<-.17&&v.y>-1.5&&r>3.555)o[id+" by skirt"]=(o[id+" by skirt"]||0)+1;if(v.y<.0&&v.y>-.06&&Math.abs(Math.abs(v.x)-3.36)<.075)o[id+" in slot"]=(o[id+" in slot"]||0)+1;if(v.y<.001&&v.y>-.06&&Math.abs(v.x)<.3&&Math.abs(v.z)<3.35)o[id+" in grating"]=(o[id+" in grating"]||0)+1}}})}return o}'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"])
        c=await b.new_page(viewport={"width":1400,"height":880}); er=[]; c.on("pageerror",lambda e:er.append(str(e)[:200])); await c.goto("file:///home/claude/e502_walk/out/base.html?place=growth&shot=1&detail=high&clean=1"); await c.wait_for_function("window.__fpf&&__fpf.ready",timeout=240000)
        print(await c.evaluate(JS)); await c.evaluate("()=>__fpf.ren.setAnimationLoop(null)")
        for n,js in (("u507","__fpf.go('under',{cut:true})"),("a507","__fpf.go('aisle',{cut:true})"),("g507","__fpf.go('growth',{cut:true})")):
            await c.evaluate("()=>{"+js+";for(let i=0;i<2;i++)__fpf.frame1()}"); await c.wait_for_timeout(200); await c.screenshot(path=f"shots/{n}.png")
        print(er); await b.close()
asyncio.run(main())
