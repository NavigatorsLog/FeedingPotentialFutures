import asyncio
from playwright.async_api import async_playwright
from PIL import Image
OUT="/home/claude/feedingpotentialfutures/site/walkthrough/views/"
S=[("outside_mars","__fpf.outside('mars');__fpf.go('outside',{cut:true})"),("outside_moon","__fpf.outside('moon');__fpf.go('outside',{cut:true})"),("cut_open_moon","__fpf.outside('moon');__fpf.stage(8,{cut:true})"),("under_floor","__fpf.outside('mars');__fpf.go('under',{cut:true})"),("build_halves","__fpf.outside('mars');__fpf.stage(3,{cut:true})")]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"])
        c=await b.new_page(viewport={"width":1500,"height":940}); await c.goto("file:///home/claude/e502_walk/out/base.html?place=outside&shot=1&detail=high&clean=1"); await c.wait_for_function("window.__fpf&&__fpf.ready",timeout=240000); await c.evaluate("()=>__fpf.ren.setAnimationLoop(null)")
        for n,js in S:
            await c.evaluate("()=>{"+js+";for(let i=0;i<2;i++)__fpf.frame1()}"); await c.wait_for_timeout(200); await c.screenshot(path=f"shots/still_{n}.png"); Image.open(f"shots/still_{n}.png").convert("RGB").resize((1200,752),Image.LANCZOS).save(OUT+n+".webp",quality=80,method=6)
        await b.close()
asyncio.run(main())
