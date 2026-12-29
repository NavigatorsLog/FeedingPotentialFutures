import asyncio, os, sys
from playwright.async_api import async_playwright
PAGE, OUT = sys.argv[1:3]; os.makedirs(OUT, exist_ok=True)
# hatch HT-G1-01: camera places in the hatch's own frame (x across, y up, z toward the corridor)
V = [("corridor_shut", 0, [-1.55, 1.55, 1.05], [-.80, 1.22, 0]), ("corridor_open", 2.0, [-1.55, 1.55, 1.05], [-.80, 1.22, 0]), ("room_shut", 0, [-1.75, 1.6, -1.0], [-.86, 1.2, 0]), ("room_open", 2.0, [-1.75, 1.6, -1.0], [-.86, 1.2, 0])]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--allow-file-access-from-files"])
        c = await b.new_page(viewport={"width": 720, "height": 720}); err = []; c.on("pageerror", lambda e: err.append(str(e)))
        await c.goto(f"file://{os.path.abspath(PAGE)}/base.html?place=hatch&site=mars&shot=1&clean=1&detail=high"); await c.wait_for_function("window.__fpf&&__fpf.ready", timeout=240000)
        for nm, t, cam, tgt in V:
            r = await c.evaluate("""([t,cam,tgt])=>{const f=__fpf;f.ren.setAnimationLoop(null);const e=f.HL.find(q=>q.id==='HT-G1-01'),h=e.h,V=f.cam.position.constructor;h.userData.near&&h.userData.near(true);h.userData.pose(t);h.updateWorldMatrix(true,true);f.cam.fov=58;f.cam.updateProjectionMatrix();const s=h.userData.s;const w=a=>h.localToWorld(new V(a[0]*s,a[1],a[2]));f.orb.target.copy(w(tgt));f.cam.position.copy(w(cam));f.cam.lookAt(f.orb.target);f.orb.minDistance=.1;f.orb.update();f.frame1();f.frame1();const n=w([0,1,1]).sub(w([0,1,0]));return [e.nx,e.nz,n.x,n.z,s,f.cam.position.toArray()]}""", [t, cam, tgt]); print(nm, r); await c.screenshot(path=f"{OUT}/{nm}.png")
        print("errors", err); await b.close()
asyncio.run(main())
