"""E-564: pictures of the lamp water. python3 shot564.py BUILD TAG ROOM SITE WxH PLACE   AI safety gate not yet passed; human review required (DR-25)."""
import asyncio, sys
from playwright.async_api import async_playwright
P, tag, room, site, wh = sys.argv[1:6]; w, h = map(int, wh.split("x"))
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--allow-file-access-from-files"])
        for j in sys.argv[6:]:
            c = await b.new_page(viewport={"width": w, "height": h}); log = []; c.on("pageerror", lambda e: log.append(str(e)[:300])); await c.goto(f"file://{P}/base.html?place={j}&room={room}&site={site}&shot=1", timeout=240000)
            await c.wait_for_function("window.__fpf&&__fpf.ready", timeout=120000); await c.wait_for_timeout(2500); print(j, log[:3]); await c.screenshot(path=f"shots/{tag}_{room}_{j}.png"); await c.close()
asyncio.run(main())
