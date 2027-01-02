// E-563 (sheet D-426): how a person reaches the high things of a growth room. Lamp drivers at hand height, lift motors at the foot of their masts, rails to hold, steps that grip the rack, a pole for light heads, and the place "Reaching high things".
// Judged against this model by judge563.py. AI safety gate not yet passed; human review required (DR-25).
import { T, PHONE, Batch, mats, person, grp, tag } from "./kit.js";
import L from "./reach.json";
const ST = [{ H: [.3, .6], run: .20, top: .28, w: .40 }, { H: [.3, .6, .9, 1.2], run: .18, top: .28, w: .40 }, { H: [.35, .70, 1.05, 1.40, 1.75, 2.10, 2.45], run: .10, top: .30, w: .40, foot: .52 }];
const UP = new T.Vector3(0, 1, 0), rod = (b, a, c, r, m, p, n = 8) => { const A = new T.Vector3(...a), B = new T.Vector3(...c), d = B.clone().sub(A), l = d.length(); if (l < .004) return; const g = new T.CylinderGeometry(r, r, l, PHONE.on ? 6 : n); g.applyQuaternion(new T.Quaternion().setFromUnitVectors(UP, d.normalize())); A.add(B).multiplyScalar(.5); b.geo(g, m, p, A.x, A.y, A.z); };
export const UNITS = { G1: 4, G2: 4, G3: 8, G4: 8 };   // rows of nine plug-in units in the cabinet; G3 and G4 use 68 of their 72 places
export function reach(name, b) {
  const F = -7.4215, n = UNITS[name], y0 = n === 8 ? .45 : .795;   // the face of the right-hand cabinet
  b.box(1.50, n * .115 + .03, .006, "dark", "LED-DRV-Gn", 1.413, y0 + (n - 1) * .0575, F + .003);
  for (let j = 0; j < n; j++) for (let i = 0; i < 9; i++) { const x = 1.413 + (i - 4) * .16, y = y0 + j * .115; if (n === 8 && j === 7 && i > 4) continue; b.box(.146, .094, .016, "alu", "LED-DRV-Gn", x, y, F + .014).box(.07, .012, .014, "steel", "LED-DRV-Gn", x - .02, y - .022, F + .029).box(.010, .010, .004, "green_led", "LED-DRV-Gn", x + .055, y + .026, F + .024); }
  // five upright rails on the cabinets: here the step has no rack to grip
  for (const [x, z] of L.rails) { const s = z > -7.7 ? 1 : -1; b.cyl(.014, 1.37, "yellow", "RAIL-Gn", x, .785, z, "y", PHONE.on ? 6 : 10); for (const y of [.14, .785, 1.43]) b.box(.024, .024, .036, "yellow", "RAIL-Gn", x, y, z - s * .018); }
  // heads in twist bases that a pole takes down, and the detector over the drivers
  for (const [x, y, z] of L.heads) b.cyl(.046, .022, "dark", "AT-Gn", x, y + .016, z, "y", PHONE.on ? 8 : 16).cyl(.050, .030, "white", "AT-Gn", x, y - .010, z, "y", PHONE.on ? 8 : 16);
  b.box(.03, .225, .03, "alu", "AT-Gn", 1.75, 2.0125, -7.455).box(.03, .02, .125, "alu", "AT-Gn", 1.75, 2.114, -7.4075);   // its post on the cabinet
  for (const s of [-1, 1]) b.box(.116, .005, .04, "alu", "AT-Gn", s * 1.256, 1.5395, 7.06).box(.005, .05, .04, "alu", "AT-Gn", s * 1.2025, 1.517, 7.06);   // E-568: two heads for carbon monoxide hang on brackets at the sides of the cooler, 1.5 m up, where hands get to them: right AT-Gn-352, left AT-Gn-148 with its own battery
  for (const [x, y, z, t] of L.heads) if (t) rod(b, [x, y + .026, z], [x, t, z], .006, "steel", "AT-Gn", 6);   // the twist base hangs on a stiff rod, so that a pole can turn the head
  { const s = name === "G1" || name === "G3" ? -1 : 1, x = s * 1.14, y = 1.695, z = -8.42, w = "XV-WM-Gn"; b.cyl(.026, .085, "steel", w, x, y, z, "z", PHONE.on ? 8 : 14); for (const e of [-1, 1]) b.cyl(.033, .014, "steel", w, x, y, z + e * .046, "z", PHONE.on ? 8 : 14); b.box(.014, .05, .014, "steel", w, x, y + .045, z).box(.062, .070, .070, "red", w, x + s * .006, y + .095, z); rod(b, [x - s * .030, y, z], [s * .672, y, z], .008, "steel", w, 8); b.box(.022, .022, .14, "yellow", w, s * .664, y, z).cyl(.016, .02, "steel", w, s * .90, y, z, "x", 8).box(.012, .246, .012, "steel", w, s * .90, y + .131, z); }   // the mist valve: in its pipe beside the hatch, 1.7 m up; a spindle brings its handle to the side of the way in, over the cooling pipes of G2 and G4
  for (const x of [-.95, .10, 1.05]) rod(b, [x, 3.626, -7.670], [x, 3.800, -7.560], .004, "steel", "CBT-Gn", 6);   // the cable of the detector over the drivers ends in the other cabinet, so that a burnt cabinet does not take two of the three detectors (D-620, DR-70)
  // a bar on the end post of a wall rack carries each plug that came down
  for (const [x, z, y, l] of [[1, -1, 1.565, 2.95], [1, 1, 1.575, 2.84], [-1, 1, 1.575, 2.84]]) { b.box(3.28 - l, .03, .012, "steel", "CBT-Gn", x * (3.28 + l) / 2, y, z * 1.376).box(.034, .06, .046, "steel", "CBT-Gn", x * (l + .03), y, z * 1.352); } b.box(.043, .02, .02, "steel", "CBT-Gn", 3.350, 1.535, -1.40);
  // the motor of each pair of tray lifts stands at the foot of the mast
  for (const e of [-1, 1]) for (const s of [-1, 1]) { const x = e * 1.105, z = s * 1.165; b.box(.07, .17, .11, "dark", "TEL-Gn", x, .105, z).box(.074, .012, .114, "alu", "TEL-Gn", x, .125, z).cyl(.016, .036, "steel", "TEL-Gn", x, .206, z, "y", 8); rod(b, [x, .224, z], [x, .30, s * 1.235], .006, "dark", "TEL-Gn", 6); }
  // the top lamps lie in eight pieces a row on two runners, open at both ends of the row
  for (const e of [-1, 1]) for (const s of [-1, 1]) for (const x of [.7875, 1.4225]) { for (const k of [-1, 1]) b.box(.008, .030, 4.83, "alu", "LED-Gn", e * x + k * .256, 4.055, s * 3.80); if (!PHONE.on) for (let i = 1; i < 8; i++) b.box(.498, .003, .008, "dark", "LED-Gn", e * x, 4.0235, s * (1.3665 + 4.867 * i / 8)); }
  stored(b, name);
}
function stored(b, name) {   // both steps folded flat and the pole, against the end of a wall rack: on the left in G1 and G4, on the right in G2 and G3, never beside a second way out
  const p = "STEP-Gn", f = name === "G2" || name === "G3" ? 1 : -1, X = f * 3.02, one = (x, z, h, w, n, t = .04) => { for (const s of [-1, 1]) b.box(.025, h, t, "alu", p, x + s * (w / 2 - .0125), .03 + h / 2, z); for (let i = 0; i < n; i++) b.box(w - .05, .18, .022, "alu", p, x, .20 + i * (h - .30) / Math.max(1, n - 1), z).box(w - .05, .012, .026, "yellow", p, x, .285 + i * (h - .30) / Math.max(1, n - 1), z); };
  one(X, 6.307, 1.52, .40, 4); one(X, 6.367, .80, .40, 2);   // E-564: 22 mm further out, the water pipes of the lamps pass behind
  for (const y of [.55, 1.35]) b.box(.03, .03, .082, "steel", p, X - .16, y, 6.273).box(.03, .03, .082, "steel", p, X + .16, y, 6.273); for (const s of [-1, 1]) b.box(.03, .03, .05, "steel", p, X + s * .16, .55, 6.337);
  const Q = f * 2.755; b.cyl(.023, 1.26, "orange", p, Q, .73, 6.322, "y", PHONE.on ? 8 : 14).cyl(.055, .12, "white", p, Q, 1.42, 6.322, "y", PHONE.on ? 8 : 16); for (const y of [.30, 1.15]) b.box(.06, .03, .077, "steel", p, Q, y, 6.271);
  if (name === "G1") for (const k of [0, 1]) { const x = -2.765 - k * .075; for (const s of [-1, 1]) b.box(.05, 1.30, .025, "alu", p, x, .68, 7.265 + s * .1875); for (let i = 0; i < 4; i++) b.box(.022, .16, .35, "alu", p, x, .20 + i * .33, 7.265).box(.026, .012, .35, "yellow", p, x, .276 + i * .33, 7.265); for (const y of [.115, 1.24]) b.box(.075, .025, .025, "steel", p, x + .045, y, 7.200); }   // the one high step of the base, in two halves, beside the left end rack of G1
}
// ---- one step at work, with the person on it
function stepAt(b, e) {
  const q = ST[e.st], n = q.H.length, [dx, dz] = e.d, p = "STEP-Gn", at = (u, y, v) => [e.o[0] + u * dx + v * dz, y, e.o[1] + u * dz - v * dx], W = q.w / 2 - .0125, long = q.run * (n - 1) + q.top, H = q.H[n - 1], bx = (u0, u1, y0, y1, v0, v1, m) => { const a = at((u0 + u1) / 2, (y0 + y1) / 2, (v0 + v1) / 2), lu = Math.abs(u1 - u0), lv = Math.abs(v1 - v0); b.box(Math.abs(dx) * lu + Math.abs(dz) * lv, y1 - y0, Math.abs(dz) * lu + Math.abs(dx) * lv, m, p, ...a); };
  for (const s of [-1, 1]) { rod(b, at(.02, .02, s * W), at(q.run * (n - 1) + .03, H - .02, s * W), .016, "alu", p); for (const u of [q.run * (n - 1) + .03, long - .03]) bx(u - .014, u + .014, 0, H, s * W - .012, s * W + .012, "alu"); bx(0, long, .01, .035, s * (q.foot ? q.foot / 2 : q.w / 2) - .0125, s * (q.foot ? q.foot / 2 : q.w / 2) + .0125, "alu"); }
  if (q.foot) for (const u of [.03, long - .03]) bx(u - .0125, u + .0125, .01, .035, -q.foot / 2, q.foot / 2, "alu");
  q.H.forEach((h, i) => { const u0 = i < n - 1 ? q.run * i : q.run * (n - 1), u1 = i < n - 1 ? u0 + q.run : long; bx(u0 + .004, u1 - .004, h - .03, h, -q.w / 2 + .02, q.w / 2 - .02, "alu"); bx(u0 + .004, u0 + .022, h, h + .002, -q.w / 2 + .02, q.w / 2 - .02, "yellow"); });
  const J = e.jaw, sv = J ? Math.sign((J[1][0] - e.o[0]) * dz - (J[1][2] - e.o[1]) * dx) || 1 : 1, P = y => at(long - .03, y, sv * W); rod(b, P(H), P(H + .95), .017, "yellow", p); rod(b, P(H + .95), at(long - .03, H + .95, -sv * W * .1), .017, "yellow", p);
  if (J) for (const j of J) { rod(b, P(j[1]), j, .013, "steel", p); b.box(.05, .05, .05, "orange", p, ...j); }
}
export function demo(name) {   // the place "Reaching high things": one job after another
  const g = new T.Group(); let shown = null; g.userData.list = L.rooms[name];
  g.userData.show = i => {
    const e = L.rooms[name][i]; if (shown) { g.remove(shown); shown.traverse(o => o.geometry?.dispose?.()); } const b = new Batch(), k = new T.Group(); if (e.st >= 0) stepAt(b, e); if (e.hand) { rod(b, [e.hand[0], .30, e.hand[2]], [e.at[0], e.at[1] - .13, e.at[2]], .021, "orange", "STEP-Gn", 12); b.cyl(.055, .12, "white", "STEP-Gn", e.at[0], e.at[1] - .07, e.at[2], "y", 14); }
    const sc = .983 * (e.b ? 1.870 : 1.525) / 1.75, t = e.hand || e.at, ry = Math.atan2(t[0] - e.x[0], t[2] - e.x[1]), loc = v => { const w = new T.Vector3(v[0] - e.x[0], v[1] - e.h, v[2] - e.x[1]).applyAxisAngle(UP, -ry).divideScalar(sc); return [w.x, w.y, w.z]; };
    const f = person(e.b ? "suit2" in mats() ? "suit2" : "suit" : "suit", { to: e.hand ? [loc([t[0], 1.02, t[2]]), loc([t[0], 1.28, t[2]])] : [loc(t), loc(t)], wide: !e.hand }); f.scale.setScalar(sc); f.position.set(e.x[0], e.h, e.x[1]); f.rotation.y = ry; k.add(b.build(new T.Group()), f); shown = k; g.add(k); return e; };
  return g;
}
