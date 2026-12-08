import asyncio, sys
from playwright.async_api import async_playwright
PAGES=["moon","earth","index","base","food","days","safety","drawings","answers","library"]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        for name,vw in [("d",(1440,900)),("m",(390,844))]:
            ctx=await b.new_context(viewport={"width":vw[0],"height":vw[1]},device_scale_factor=1)
            for pg in PAGES:
                page=await ctx.new_page(); errs=[]
                page.on("console",lambda m: errs.append(m.text) if m.type=="error" else None)
                page.on("pageerror",lambda e: errs.append(str(e)))
                await page.goto(f"http://localhost:8765/{pg}.html",wait_until="networkidle")
                await page.wait_for_timeout(600)
                ov=await page.evaluate("""()=>{const W=document.documentElement.clientWidth;const bad=[];document.querySelectorAll('body *').forEach(e=>{const r=e.getBoundingClientRect();if(r.right>W+1&&r.width>0&&!e.closest('.tbl,.tabs,nav,dialog,.hero svg,.art')) bad.push(e.tagName+'.'+(e.className.baseVal??e.className)+' '+Math.round(r.right))});return [document.documentElement.scrollWidth,W,bad.slice(0,6)]}""")
                await page.screenshot(path=f"shots/{pg}_{name}.png",full_page=True)
                print(pg,name,"errs",errs[:3],"overflow",ov)
                await page.close()
        await b.close()
asyncio.run(main())
