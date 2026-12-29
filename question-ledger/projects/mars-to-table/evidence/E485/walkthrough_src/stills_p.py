import asyncio
from playwright.async_api import async_playwright
CAM={0:1.25,1:1.3,2:1.2,3:1.35,4:1.4,5:1.4,6:1.4,7:1.4}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"])
        c=await b.new_page(viewport={"width":1080,"height":980}); await c.goto("file:///home/claude/e484_walk/out/base.html?place=build&site=mars&shot=1&detail=high&clean=1"); await c.wait_for_function("window.__fpf&&__fpf.ready",timeout=240000)
        for s in range(8):
            await c.evaluate(f"()=>{{const f=__fpf;f.stage({s},{{cut:true}});f.ren.setAnimationLoop(null);f.cam.position.sub(f.orb.target).multiplyScalar({CAM[s]}).add(f.orb.target);f.cam.setViewOffset(1080,980,0,0,1080,980);for(let i=0;i<2;i++)f.frame1();}}"); await c.wait_for_timeout(200); await c.screenshot(path=f"shots/v{s}.png")
        await b.close()
asyncio.run(main())
