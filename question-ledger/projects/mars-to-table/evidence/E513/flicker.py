"""E-513 F4: does the picture flicker when the camera moves 2 mm? Usage: python3 flicker.py PAGE_DIR OUT.json [PICTURE_PREFIX]
The two views Christopher recorded (over the open rooms), 12 pictures each, phone size. A point flickers if it jumps by more than 18 of 255 while its neighbours in time agree. AI safety gate not yet passed; human review required (DR-25)."""
import asyncio, base64, io, json, os, sys
import numpy as np
from scipy.ndimage import uniform_filter
from PIL import Image
from playwright.async_api import async_playwright
V = {"over both rooms": ([8.7, 7.0, 24.0], [8.7, .8, 11.0]), "along the racks": ([-1.5, 3.4, 17.5], [5.0, 1.4, 9.5]), "far": ([30., 26., 45.], [12., 0., 2.])}
async def main():
    out = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--allow-file-access-from-files"])
        c = await b.new_page(viewport={"width": 412, "height": 780}, device_scale_factor=1.5, is_mobile=True, has_touch=True, user_agent="Mozilla/5.0 (Linux; Android 14; SM-S918U) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Mobile Safari/537.36")
        await c.goto(f"file://{os.path.abspath(sys.argv[1])}/base.html?place=outside&shot=1&clean=1"); await c.wait_for_function("window.__fpf&&__fpf.ready", timeout=240000); await c.evaluate("()=>{const f=__fpf;f.ren.setAnimationLoop(null);f.frame1()}")
        for n, (cam, tgt) in V.items():
            F = []
            for i in range(12):
                d = await c.evaluate("""([a,t,i])=>{const f=__fpf;f.cam.position.set(a[0]+.002*i,a[1]+.002*(i%3),a[2]);f.orb.target.set(...t);f.orb.enableDamping=false;f.orb.update();f.ren.shadowMap.needsUpdate=false;if(f.nearCut)f.nearCut();const cp=f.comp();if(cp)cp.render();else f.ren.render(f.scene,f.cam);return f.ren.domElement.toDataURL('image/png')}""", [cam, tgt, i])
                F.append(np.asarray(Image.open(io.BytesIO(base64.b64decode(d.split(",")[1]))).convert("L")).astype(float))
                if i == 0 and len(sys.argv) > 3: open(f"{sys.argv[3]}_{n.replace(' ', '_')}.png", "wb").write(base64.b64decode(d.split(",")[1]))
            a = np.stack(F); f = np.abs(a[1:-1] - (a[:-2] + a[2:]) / 2); s = np.abs(a[2:] - a[:-2]); jump = np.abs(np.diff(a, axis=0)) > 18; h = ((f > 18) & (s < 8)).sum(0); len(sys.argv) > 3 and Image.fromarray(np.dstack([np.clip(a[0] * .5 + h * 60, 0, 255), a[0] * .5, a[0] * .5]).astype(np.uint8)).save(f"{sys.argv[3]}_{n.replace(' ', '_')}_where.png"); z = (f > 18) & (s < 8); near = np.stack([uniform_filter(q.astype(float), 5) * 25 for q in z]); out[n] = dict(patch_pct=round(float((z & (near >= 12.5)).mean() * 100), 4), flicker_pct=round(float(((f > 18) & (s < 8)).mean() * 100), 4), jump_pct=round(float(jump.mean() * 100), 4))
        await b.close()
    json.dump(out, open(sys.argv[2], "w"), indent=1); print(json.dumps(out))
asyncio.run(main())
