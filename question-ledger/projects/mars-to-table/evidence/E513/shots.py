import asyncio, os, sys
from playwright.async_api import async_playwright
PAGE, OUT = sys.argv[1:3]; os.makedirs(OUT, exist_ok=True)
V = [("aisle_a", "aisle", "G1", 23.3, [1.9, 1.75, 2.6], [.6, 1.2, -.4]), ("aisle_b", "aisle", "G1", 8.0, [.35, 1.7, 2.2], [-1.0, 1.1, .3]), ("aisle_c", "aisle", "G1", 1.0, [-.6, 1.7, .4], [1.0, 1.1, -1.1]), ("hatch_end", "growth", "G1", 0, [-1.2, 1.9, -4.4], [-1.9, .9, -7.4]), ("under", "under", "G1", 0, [.4, -.95, -2.6], [.9, -1.0, 2.5]), ("cut_G4", "aisle", "G4", 8.0, [1.3, 1.75, 1.2], [3.1, 1.1, -.6])]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--allow-file-access-from-files"])
        c = await b.new_page(viewport={"width": 720, "height": 900}); err = []; c.on("pageerror", lambda e: err.append(str(e)))
        await c.goto(f"file://{os.path.abspath(PAGE)}/base.html?place=growth&site={sys.argv[3] if len(sys.argv) > 3 else 'mars'}&shot=1&clean=1&detail=high"); await c.wait_for_function("window.__fpf&&__fpf.ready", timeout=240000)
        for nm, pl, rm, t, cam, tgt in V:
            await c.evaluate("""([pl,rm,t,cam,tgt])=>{const f=__fpf;if(rm==='G4')f.show&&0;f.ren.setAnimationLoop(null);f.st.room=rm;f.go(pl,{cut:true,cam,tgt,fov:62});f.robotAt(t);f.frame1();f.frame1()}""", [pl, rm, t, cam, tgt]); await c.screenshot(path=f"{OUT}/{nm}.png")
        for place in ("outside",):
            await c.evaluate("()=>{const f=__fpf;f.go('outside',{cut:true});f.frame1();f.frame1()}"); await c.screenshot(path=f"{OUT}/outside.png")
        print("errors", err); await b.close()
asyncio.run(main())
