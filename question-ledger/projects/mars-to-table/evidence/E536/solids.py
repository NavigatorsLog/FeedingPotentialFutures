"""Lists every solid box the walkthrough draws in the commons, in room coordinates (m). python3 solids.py BUILD OUT.json"""
import asyncio, json, sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox","--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"])
        c = await b.new_page(viewport={"width":300,"height":200}); await c.goto(f"file://{sys.argv[1]}/base.html?place=commons&site=moon&shot=1&detail=low")
        await c.wait_for_function("window.__fpf && __fpf.R && __fpf.R.C1", timeout=120000)
        s = await c.evaluate("()=>__fpf.R.C1.userData.solids"); await b.close(); json.dump(s, open(sys.argv[2],"w"), indent=0); print(len(s), json.dumps(s[:2]))
asyncio.run(main())
