import asyncio, os, sys
from playwright.async_api import async_playwright
PAGE, OUT = sys.argv[1:3]; os.makedirs(OUT, exist_ok=True)
V = [("def_a", "aisle", "G1", 13.0, [2.0, 1.75, 1.9], [-.5, 1.6, -.5]), ("def_b", "aisle", "G1", 23.3, [2.35, 1.7, -.6], [.4, 1.35, .9]), ("hatch", "growth", "G1", 0, [2.2, 1.6, -5.2], [-2.6, .8, -7.6]), ("duct", "aisle", "G4", 6, [2.1, 1.7, -5.6], [1.2, 3.0, 0])]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--allow-file-access-from-files"])
        c = await b.new_page(viewport={"width": 720, "height": 900}); err = []; c.on("pageerror", lambda e: err.append(str(e)))
        await c.goto(f"file://{os.path.abspath(PAGE)}/base.html?place=growth&site={sys.argv[3] if len(sys.argv) > 3 else 'mars'}&shot=1&clean=1&detail=high"); await c.wait_for_function("window.__fpf&&__fpf.ready", timeout=240000)
        for nm, pl, rm, t, cam, tgt in V:
            await c.evaluate("""([pl,rm,t,cam,tgt])=>{const f=__fpf;if(rm==='G4')f.show&&0;f.ren.setAnimationLoop(null);f.st.room=rm;f.go(pl,{cut:true,cam,tgt,fov:62});f.robotAt(t);f.frame1();f.frame1()}""", [pl, rm, t, cam, tgt]); await c.screenshot(path=f"{OUT}/{nm}.png")
        for place in ("outside",):
            await c.evaluate("()=>{const f=__fpf;f.go('outside',{cut:true});f.frame1();const V=f.cam.position.constructor;f.cam.position.set(33,9,16);f.orb.target.set(20,0,-6);f.orb.update();f.frame1();f.frame1()}"); await c.screenshot(path=f"{OUT}/outside.png"); await c.evaluate("()=>{const f=__fpf;f.cam.position.set(-4,14,-34);f.orb.target.set(12,0,-8);f.orb.update();f.frame1();f.frame1()}"); await c.screenshot(path=f"{OUT}/back.png")
        print("errors", err); await b.close()
asyncio.run(main())
