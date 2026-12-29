import asyncio,sys,json
from playwright.async_api import async_playwright
SZ=[(390,694),(360,600),(412,732),(844,390)]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"])
        for w,h in SZ:
            c=await b.new_page(viewport={"width":w,"height":h},device_scale_factor=1.5,has_touch=True,is_mobile=True); errs=[]; c.on("pageerror",lambda e:errs.append(str(e)[:300]))
            await c.goto("file:///home/claude/e484_walk/art_test/index.html?place=build&stage=2&shot=1"); await c.wait_for_function("window.__fpf&&__fpf.ready",timeout=240000); await c.evaluate("()=>__fpf.ren.setAnimationLoop(null)")
            for s in (range(8) if w==390 else (2,4)):
                r=await c.evaluate(r'''(s)=>{const f=__fpf;f.stage(s,{cut:true});f.frame1();f.frame1();const T=f.T,g=f.stage3();g.updateMatrixWorld(true);const pid=e=>{while(e&&!e.userData.part)e=e.parent;return e?.userData.part};const main=["SHL-SP","SHL-C1","SHL-Gn","COVER","BED"];let n=0,ok=0;const v=new T.Vector3(),W=innerWidth,H=innerHeight,P=document.querySelector('#stg').getBoundingClientRect(),F=document.querySelector('footer').getBoundingClientRect();
                g.traverse(e=>{if(!e.isMesh||!main.includes(pid(e)))return;let q=e;while(q){if(!q.visible)return;q=q.parent}const a=e.geometry.attributes.position,k=Math.max(1,Math.floor(a.count/400));if(e.isInstancedMesh){const m=new T.Matrix4();for(let i=0;i<e.count;i+=40){e.getMatrixAt(i,m);v.setFromMatrixPosition(m).applyMatrix4(e.matrixWorld).project(f.cam);t()}}else for(let i=0;i<a.count;i+=k){v.fromBufferAttribute(a,i).applyMatrix4(e.matrixWorld).project(f.cam);t()}});
                function t(){n++;const x=(v.x+1)/2*W,y=(1-v.y)/2*H;const inP=x>P.left&&x<P.right&&y>P.top&&y<P.bottom;if(x>0&&x<W&&y>56&&y<F.top+30&&!inP)ok++}
                return {s,share:n?+(ok/n).toFixed(3):null,panel:[Math.round(P.top),Math.round(P.height)],footer:Math.round(F.top)}}''',s); print(w,h,json.dumps(r))
                await c.screenshot(path=f"shots/q{w}_{s}.png")
            if errs: print("ERR",errs[:3])
            await c.close()
        await b.close()
asyncio.run(main())
