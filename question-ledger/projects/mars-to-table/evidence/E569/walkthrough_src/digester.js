// E-566, sheet D-428: what the sheets put in the commons and the model did not have: the digester's box and gas pipes, press, tanks, vents, the mill's cleaner, pumps, valves. Drawn from one list (mk_parts.py). AI safety gate not yet passed; human review required (DR-25).
import { T, PHONE, Batch, tag } from "./kit.js";
import D from "./digester.json";
export function digester(b, f, R) {   // b: what shows from afar; f: small things
  const sg = PHONE.on ? 10 : 24;
  for (const e of D.parts) { const o = e[3] ? f : b; if (e[0] === "b") o.box(e[7], e[8], e[9], e[2], e[1], e[4], e[5], e[6]); else { const [, p, m, , x, y, z, r, l, ax, r2] = e; if (Math.abs(r - r2) < 1e-6) o.cyl(r, l, m, p, x, y, z, ax, r < .04 ? Math.min(sg, 12) : sg); else o.geo(new T.CylinderGeometry(r, r2, l, sg), m, p, x, y, z); } }
  for (const [, p, m, r, pts, bend] of D.lines) (r > 20 ? b : f).pipe(pts.map(q => q.map(k => k / 1000)), r / 1000, m, p, bend);
  for (const [n, x, y, z, w, h, d, k] of D.solids) b.solid(n, x, y, z, w, h, d, k);
  // the door of the box round the digester: hinged on the closed half, opens by 100 degrees
  const q = D.door, g = new Batch(), w = q.x1 - q.x0, h = q.y1 - q.y0; g.box(w, h, q.t * .5, "glass", q.part, w / 2, h / 2, 0); for (const s of [0, 1]) g.box(w, .05, q.t, "alu", q.part, w / 2, s ? h - .025 : .025, 0).box(.05, h - .10, q.t, "alu", q.part, s ? w - .025 : .025, h / 2, 0); g.box(.025, .22, .03, "dark", q.part, w - .03, 1.0 - q.y0, -.022);
  const a = g.build(), t = new T.Group(); t.add(a); t.position.set(q.x0, q.y0, q.z); R.add(tag(t, q.part)); R.userData.enDoor = t;
}
