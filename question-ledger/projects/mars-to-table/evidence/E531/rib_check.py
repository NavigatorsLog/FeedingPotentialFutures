"""Y5: does a shell rib stand in an escape opening? Rays through a 9 x 13 grid over each 0.76 x 1.22 m opening, from the door's inner face out through the wall.
python3 rib_check.py BUILD OUT.json '{"G1":[[1,6]],...}'   AI safety gate not yet passed; human review required (DR-25)."""
import asyncio, sys, json
from playwright.async_api import async_playwright
JS = r"""([nm, s, z]) => { const f = __fpf, R = f.R[nm], T = f.T; R.updateMatrixWorld(true); const hits = {}; let blocked = 0, n = 0; const rc = new T.Raycaster(); const ms = []; R.traverse(e => { if (e.isMesh) ms.push(e); });
  for (let i = 0; i < 9; i++) for (let j = 0; j < 13; j++) { const a = f.V(s * 3.10, .34 + .06 + j * (1.10 / 12), z - .33 + i * (.66 / 8)), b = f.V(s * 3.95, a.y, a.z); R.localToWorld(a); R.localToWorld(b); const d = b.clone().sub(a); rc.set(a, d.clone().normalize()); rc.far = d.length(); n++; const L = new Set(rc.intersectObjects(ms, false).filter(h => { let e = h.object; while (e) { if (!e.visible) return false; e = e.parent; } return true; }).map(h => (h.object.userData.part || h.object.name || "?") + (h.object.geometry.type === "TorusGeometry" ? " rib" : ""))); for (const p of L) hits[p] = (hits[p] || 0) + 1; }
  return { rays: n, hits }; }"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--allow-file-access-from-files"]); o = {}
        for nm, L in json.loads(sys.argv[3]).items():
            c = await b.new_page(viewport={"width": 400, "height": 300}); await c.goto(f"file://{sys.argv[1]}/base.html?place={'commons' if nm == 'C1' else 'growth'}&site=mars&shot=1&clean=1&room={nm if nm != 'C1' else 'G1'}"); await c.wait_for_function("window.__fpf&&__fpf.ready", timeout=240000); await c.evaluate("__fpf.ren.setAnimationLoop(null)")
            for s, z in L: o[f"{nm} {s} {z}"] = await c.evaluate(JS, [nm, s, z])
            await c.close()
        json.dump(o, open(sys.argv[2], "w"), indent=1); print(json.dumps(o)); await b.close()
asyncio.run(main())
