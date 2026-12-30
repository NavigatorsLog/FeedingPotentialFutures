import asyncio, sys, json
from playwright.async_api import async_playwright
D, O = sys.argv[1:3]; V = json.loads(sys.argv[3])   # name: [site, place|stage, cover, cam, tgt]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--allow-file-access-from-files"])
        x = await b.new_context(viewport={"width": 700, "height": 560}, is_mobile=True, has_touch=True, device_scale_factor=1.2)
        for n, (site, pl, cov, cam, tgt) in V.items():
            c = await x.new_page(); await c.goto(f"file://{D}/base.html?place=outside&site={site}&shot=1&clean=1"); await c.wait_for_function("window.__fpf&&__fpf.ready", timeout=240000)
            await c.evaluate("([pl,cov,cam,tgt])=>{const f=__fpf;f.st.cover=cov;f.st.labels=false;if(typeof pl==='number')f.stage(pl,{cut:true});else f.go(pl,{cut:true});f.cam.position.set(...cam);f.orb.target.set(...tgt);f.orb.update();f.frame1()}", [pl, cov, cam, tgt]); await c.wait_for_timeout(900); await c.screenshot(path=f"{O}/{n}.png"); await c.close()
        await b.close()
asyncio.run(main())
