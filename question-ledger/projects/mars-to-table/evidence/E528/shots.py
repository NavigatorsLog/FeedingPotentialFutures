import asyncio, sys
from playwright.async_api import async_playwright
D, O = sys.argv[1:3]; WHAT = sys.argv[3].split(',') if len(sys.argv) > 3 else None
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--allow-file-access-from-files"])
        x = await b.new_context(viewport={"width": 412, "height": 760}, has_touch=True, is_mobile=True, device_scale_factor=2)
        for site in ("mars", "moon"):
            c = await x.new_page(); await c.goto(f"file://{D}/base.html?place=outside&site={site}&shot=1"); await c.wait_for_function("window.__fpf&&__fpf.ready", timeout=240000)
            for k in ("cut", "off", "full"):
                if WHAT and k not in WHAT: continue
                for _ in range(3):
                    if await c.evaluate("()=>__fpf.st.cover") == k: break
                    await c.evaluate("()=>document.querySelector(\"#cover\").click()")
                await c.wait_for_timeout(1200); await c.screenshot(path=f"{O}/{site}_out_{k}.png")
            for i in range(20):
                if WHAT and f"s{i}" not in WHAT: continue
                n = await c.evaluate("()=>__fpf.stages.length")
                if i >= n: break
                await c.evaluate("(i)=>__fpf.stage(i,{cut:true})", i); await c.wait_for_timeout(1200); await c.screenshot(path=f"{O}/{site}_s{i}.png")
            await c.close()
        await b.close()
asyncio.run(main())
