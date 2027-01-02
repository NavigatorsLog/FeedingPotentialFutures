"""E-568: a picture of growth room G1 from any point (frame of the room). python3 shot.py BUILD TAG WxH x,y,z tx,ty,tz [cut]   AI safety gate not yet passed; human review required (DR-25)."""
import asyncio, sys
from playwright.async_api import async_playwright
P, tag, wh, a, t = sys.argv[1:6]; w, h = map(int, wh.split("x")); a=[float(v) for v in a.split(",")]; t=[float(v) for v in t.split(",")]
JS = r"""([a,t,hide])=>{const f=__fpf,T=f.T,g=f.R.G1||f.room("G1");f.ren.setAnimationLoop(null);g.updateMatrixWorld(true);if(hide){g.traverse(e=>{if(/^(SHL-Gn|SHL-C1)$/.test(e.userData.part||'')&&hide.includes(e.userData.part))e.visible=false})}const A=g.localToWorld(new T.Vector3(...a)),B=g.localToWorld(new T.Vector3(...t));f.cam.position.copy(A);f.cam.up.set(0,1,0);f.cam.near=.05;f.cam.fov=70;f.cam.updateProjectionMatrix();f.cam.lookAt(B);f.cam.updateMatrixWorld(true);f.ren.render(f.scene,f.cam);return f.ren.domElement.toDataURL('image/png')}"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--allow-file-access-from-files"])
        c = await b.new_page(viewport={"width": w, "height": h}); await c.goto(f"file://{P}/base.html?place=growth&site=mars&shot=1", timeout=240000); await c.wait_for_function("window.__fpf&&__fpf.ready", timeout=120000); await c.wait_for_timeout(1500)
        import base64; s = await c.evaluate(JS, [a, t, sys.argv[6].split("+") if len(sys.argv) > 6 else None]); open(f"/home/claude/e569w/shots/{tag}.png", "wb").write(base64.b64decode(s.split(",")[1])); await b.close()
asyncio.run(main())
