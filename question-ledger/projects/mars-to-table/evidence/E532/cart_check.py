"""T6: does the cart, or the person pushing it, touch anything on its round? python3 cart_check.py BUILD OUT.json"""
import asyncio, sys, json
from playwright.async_api import async_playwright
JS = r"""([nm, extra]) => { const f = __fpf, R = f.R[nm], u = R.userData, c = u.cart, hits = {}, lift = u.lifts; let n = 0; const M = f.CARTSIZE, hx = M.L / 2 + .035, hz = M.W / 2 + extra;
  const corners = (x, z, h, a, b) => [[a, b], [a, -b], [-a, -b], [-a, b]].map(([p, q]) => [x + Math.sin(h) * p + Math.cos(h) * q, z + Math.cos(h) * p - Math.sin(h) * q]);
  const over = (P, Q) => { for (const S of [P, Q]) for (let i = 0; i < 4; i++) { const e = [S[(i + 1) % 4][0] - S[i][0], S[(i + 1) % 4][1] - S[i][1]], ax = [-e[1], e[0]], pr = L => { const v = L.map(p => p[0] * ax[0] + p[1] * ax[1]); return [Math.min(...v), Math.max(...v)]; }, a = pr(P), b = pr(Q), l = Math.hypot(...ax); if (Math.min(a[1], b[1]) - Math.max(a[0], b[0]) < .002 * l) return false; } return true; };
  const gone = new Set(["WSH-Gn", "RSD-Gn", "TSD-Gn", "PCK-Gn", "CUT-Gn", "BIN-Gn", "BIN-R-Gn", "BNC-Gn"]), base = R.userData.solids.filter(s => !gone.has(s.name.split(" ")[0]) && !s.name.startsWith("TEL ") || s.name.startsWith("TEL mast")).filter(s => s.y - s.h / 2 < 1.75 && s.y + s.h / 2 > .06);
  for (let t = 0; t < 69; t += .1) { c.t = t; f.carts(0); if (!c.C.visible) continue; n++; const h = c.C.rotation.y + Math.PI / 2, C = corners(c.C.position.x, c.C.position.z, h, hx, hz), P = corners(c.crew.position.x, c.crew.position.z, c.crew.rotation.y, .15, .23), L = [...base, ...lift.filter(e => e.position.y < 1.8 && t > 19.5 && t < 57).map(e => ({ name: "lift", x: e.position.x, z: e.position.z, w: .55, d: .61, y: 1, h: .1 }))];
    for (const s of L) { const B = [[s.x - s.w / 2, s.z - s.d / 2], [s.x + s.w / 2, s.z - s.d / 2], [s.x + s.w / 2, s.z + s.d / 2], [s.x - s.w / 2, s.z + s.d / 2]]; if (over(C, B)) (hits["cart: " + s.name] ||= []).push(+t.toFixed(1)); if (over(P, B)) (hits["person: " + s.name] ||= []).push(+t.toFixed(1)); }
    if (over(C, P)) (hits["cart and person"] ||= []).push(+t.toFixed(1)); const q = u.people[1].position; if (u.people[1].visible && over(C, corners(q.x, q.z, 0, .2, .25))) (hits["cart: other person"] ||= []).push(+t.toFixed(1)); }
  return { frames: n, solids: base.length, hits: Object.fromEntries(Object.entries(hits).map(([k, v]) => [k, [v[0], v[v.length - 1], v.length]])) }; }"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--allow-file-access-from-files"]); o = {}
        for r in ("G2", "G3", "G4"):
            c = await b.new_page(viewport={"width": 400, "height": 300}); await c.goto(f"file://{sys.argv[1]}/base.html?place=cell&site=mars&shot=1&clean=1&room={r}"); await c.wait_for_function("window.__fpf&&__fpf.ready", timeout=240000); await c.evaluate("__fpf.ren.setAnimationLoop(null)")
            o[r] = await c.evaluate(JS, [r, 0]); o[r + " control, 0.40 m wider"] = await c.evaluate(JS, [r, .2]); await c.close()
        json.dump(o, open(sys.argv[2], "w"), indent=1); print(json.dumps(o)); await b.close()
asyncio.run(main())
