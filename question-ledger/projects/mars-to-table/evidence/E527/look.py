import asyncio, sys
from playwright.async_api import async_playwright
D=sys.argv[1]; O="/home/claude/e527w/shots/"; W=sys.argv[2].split(",") if len(sys.argv)>2 else None
V={"under":("under","G2",None),"undermars":("under","G1",None),"gap":("growth","G2",[(1.9,.9,3.6),(1.1,.35,4.4)]),"gapup":("growth","G2",[(0,2.2,.9),(1.1,2.6,2.6)]),"far":("growth","G2",[(2.9,1.4,6.35),(1.9,.6,7.7)]),"wall":("growth","G3",[(2.3,1.3,3.0),(3.4,.5,4.0)]),"corr":("spine",None,[(10.2,1.75,.0),(16.5,1.0,-.9)]),"hatch":("spine",None,[(4.35,1.6,.9),(4.6,1.1,-1.9)])}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]); errs=[]
        for k,(pl,rm,cam) in V.items():
            if W and k not in W: continue
            c=await b.new_page(viewport={"width":1300,"height":850}); c.on("pageerror",lambda e:errs.append(str(e)[:300]))
            await c.goto(f"file://{D}/base.html?place={pl}&site=moon&shot=1&detail=high"+("" if k=="undermars" else "&clean=1")+""+(f"&room={rm}" if rm else "")); await c.wait_for_function("window.__fpf&&__fpf.ready",timeout=240000); await c.wait_for_timeout(800)
            if cam: await c.evaluate("([a,t,r])=>{const f=__fpf,g=r?f.R[r]:f.R.SP||f.R.spine;const v=f.V(...a),w=f.V(...t);if(g){g.localToWorld(v);g.localToWorld(w)}f.ren.setAnimationLoop(null);if(f.ctl)f.ctl.enabled=false;f.cam.position.copy(v);f.cam.lookAt(w);f.cam.near=.02;f.cam.updateProjectionMatrix();f.ren.render(f.scene,f.cam)}",[*cam,rm])
            await c.screenshot(path=O+k+".png"); await c.close()
        print(errs); await b.close()
asyncio.run(main())
