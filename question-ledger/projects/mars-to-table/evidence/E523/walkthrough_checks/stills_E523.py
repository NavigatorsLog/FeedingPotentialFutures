"""E-523: the still pictures that show racks or the harvest cell, taken again."""
import asyncio
from playwright.async_api import async_playwright
from PIL import Image
OUT="/home/claude/feedingpotentialfutures/site/walkthrough/views/"
S=[("growth_g3","growth","G3","mars",0),("aisle_g3","aisle","G3","mars",0),("robot_g1","cell","G1","moon",20.5),("wayout_g1","wayout","G1","moon",0),("hatch_g2","","G2","moon",0),("under_floor","under","G1","mars",0)]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"])
        for n,pl,room,site,t in S:
            if not pl: continue
            c=await b.new_page(viewport={"width":1500,"height":940}); await c.goto(f"file:///home/claude/e502_walk/out_e523/base.html?place={pl}&room={room}&site={site}&shot=1&detail=high&clean=1"); await c.wait_for_function("window.__fpf&&__fpf.ready",timeout=240000)
            await c.evaluate("t=>{const f=__fpf;f.ren.setAnimationLoop(null);if(t)f.robotAt(t);for(let i=0;i<2;i++)f.frame1()}",t); await c.wait_for_timeout(200); await c.screenshot(path=f"shots/s523v_{n}.png"); Image.open(f"shots/s523v_{n}.png").convert("RGB").resize((1200,752),Image.LANCZOS).save(OUT+n+".webp",quality=80,method=6); await c.close()
        await b.close()
asyncio.run(main())
