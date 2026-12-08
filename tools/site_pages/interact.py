import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg=await b.new_page(viewport={"width":1440,"height":900}); errs=[]
        pg.on("pageerror",lambda e: errs.append(str(e)))
        await pg.goto("http://localhost:8765/drawings.html#D-340",wait_until="networkidle"); await pg.wait_for_timeout(500)
        print("dialog open via hash:",await pg.evaluate("document.querySelector('dialog.viewer').open"), await pg.text_content("dialog .ttl"))
        await pg.screenshot(path="shots/viewer.png")
        await pg.goto("http://localhost:8765/food.html",wait_until="networkidle"); await pg.wait_for_timeout(400)
        print("meals sol1:",await pg.locator("#menu-app .meal").count())
        await pg.click("#menu-app .solpick button:nth-child(5)"); print("sol5:",await pg.text_content("#menu-app .count"))
        await pg.goto("http://localhost:8765/library.html?q=escape%20gas",wait_until="networkidle"); await pg.wait_for_timeout(500)
        print("lib:",await pg.text_content("#lib-app .count"))
        await pg.goto("http://localhost:8765/library.html?q=C-245",wait_until="networkidle"); await pg.wait_for_timeout(500)
        print("first:",(await pg.locator("#lib-app .rec").first.text_content())[:120])
        await pg.goto("http://localhost:8765/reports/E-083.html",wait_until="networkidle"); print("report title:",await pg.title())
        print("errors",errs); await b.close()
asyncio.run(main())
