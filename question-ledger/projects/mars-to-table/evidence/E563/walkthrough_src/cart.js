// The tray cart (E-532): how a tray is harvested on Mars in a room with no robot. AI safety gate not yet passed; human review required (DR-25).
import { T, mats, grp, tag, person, inst, Batch } from "./kit.js";
import { trayGeo, G } from "./room.js";
import { cropGeo } from "./plants.js";
export const CART = { W: .62, L: 1.28, LOW: .10, TOP: .955, WHEEL: .045, HANDLE: 1.09 };   // the top deck is level with the tray when the lift is at its low stop
export const CARTSTEPS = ["The lift comes level with the top shelf", "Its hook draws all the trays one place forward", "The lift brings the front tray down to 0.9 m", "No robot in this room on Mars: a crew member slides the tray onto a cart", "The cart takes four trays to the one robot, in G1", "They come back washed and replanted, and wait on a lift"];
const LZ = -1.0515, DX = .7875, OFF = .29, DZ = LZ + .305 + .02 + CART.W / 2;   // the lift's place, the tray's place on the deck, the middle of the parked cart
export function cartGeo(b, part = "TC-Gn") {   // long side along x, middle at 0, 0
  const { W, L, LOW, TOP, WHEEL, HANDLE } = CART;
  for (const y of [LOW, TOP]) { b.box(L, .012, W, "alu", part, 0, y - .006, 0); for (const s of [-1, 1]) b.box(L, .028, .02, "alu", part, 0, y - .026, s * (W / 2 - .01)); for (const s of [-1, 1]) b.box(.012, .03, W, "steel", part, s * (L / 2 - .006), y + .015, 0); }
  for (const i of [-1, 1]) for (const j of [-1, 1]) { b.box(.025, TOP - .05, .025, "alu", part, i * (L / 2 - .0125), .05 + (TOP - .05) / 2, j * (W / 2 - .0125)); b.cyl(WHEEL, .028, "black", part, i * (L / 2 - .10), WHEEL, j * (W / 2 - .06), "z", 18).box(.05, .02, .05, "steel", part, i * (L / 2 - .10), .080, j * (W / 2 - .06)); }
  for (const i of [-1, 1]) { for (const j of [-1, 1]) b.box(.02, HANDLE - TOP + .02, .02, "alu", part, i * (L / 2 + .01), (HANDLE + TOP) / 2, j * (W / 2 - .05)); b.box(.026, .026, W - .08, "yellow", part, i * (L / 2 + .01), HANDLE, 0); }
  return b; }
export function addCart(R, q) {
  const M = mats(), crop = R.userData.row.crop, C = grp(cartGeo(new Batch()).build(new T.Group(), M)), spots = [[-OFF, CART.LOW], [OFF, CART.LOW], [-OFF, CART.TOP], [OFF, CART.TOP]], pm = new T.MeshStandardMaterial({ vertexColors: true, roughness: .8, side: T.DoubleSide }), col = new T.Color(crop === "wheat" ? "#e2c06a" : "#ffffff"), at = spots.map(([x, y]) => [x, y + .055, 0]);
  const tr = inst(trayGeo(), M.tray, at), me = inst(new T.BoxGeometry(.52, .012, .57), M.media, at.map(a => [a[0], a[1] + .043, 0])), cr = inst(cropGeo(crop, q), pm, at.map(a => [a[0], a[1] + .055, 0, 0, .9, .9, .9]), at.map(() => col)); for (const e of [tr, me, cr]) { e.userData.part = "TRY-Gn"; e.frustumCulled = false; C.add(e); }
  const crew = person("suit", "push"); const g = new T.Group(); g.add(C, crew); g.visible = false; R.add(g); R.userData.cart = { g, C, crew, tr, me, cr, spots, t: 0 }; return g; }
const mix = T.MathUtils.lerp, sm = T.MathUtils.smootherstep, cl = T.MathUtils.clamp;
// the way the cart is pushed: a line with corners; the cart's two ends follow it, so it turns as a real one does
export function route(pts) { const d = [0]; for (let i = 1; i < pts.length; i++) d.push(d[i - 1] + Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1])); return { len: d[d.length - 1], at(s) { s = cl(s, 0, this.len); let i = 1; while (i < pts.length - 1 && s > d[i]) i++; const k = (s - d[i - 1]) / (d[i] - d[i - 1]); return [mix(pts[i - 1][0], pts[i][0], k), mix(pts[i - 1][1], pts[i][1], k)]; }, d }; }
export const WB = .45, BEHIND = CART.L / 2 + .43;
export function cartPose(w, s) { const a = w.at(s - WB), b = w.at(s + WB); return { x: (a[0] + b[0]) / 2, z: (a[1] + b[1]) / 2, h: Math.atan2(b[0] - a[0], b[1] - a[1]), a, b }; }   // h: heading, 0 = +z
export const waysFor = vz => ({ out: route([[1.7, DZ], [0, DZ], [0, -vz], [3.4, -vz]]), home: route([[3.4, -vz], [0, -vz], [0, DZ], [-1.7, DZ]]) });
// one round: draw, lower, slide across, push away through the hatch, come back, slide one on to a lift that waits
const T0 = { walk: 16, push: 20, gone: 37, home: 40, dock: 57, side: 60, put: 63, up: 64, end: 69 };
export function runCart(R, dt, on, vz, floorY, door) {
  const u = R.userData, c = u.cart; if (!c) return -1; c.g.visible = on; if (!on) { c.t = 0; return -1; } c.t = (c.t + dt) % T0.end; const t = c.t, E = (a, b) => sm(t, a, b), LA = u.lifts.find(e => Math.abs(e.position.x - DX) < .01 && e.position.z < 0), LB = u.lifts.find(e => Math.abs(e.position.x + DX) < .01 && e.position.z < 0);
  u.lifts.forEach(e => { e.position.y = 2.835; }); LA.position.y = t < 1.5 ? mix(2.835, 2.685, E(0, 1.5)) : t < 15 ? mix(2.685, .90, E(6.5, 11)) : mix(.90, 2.835, E(15, 19.5)); LB.position.y = t < T0.put ? mix(2.835, .90, E(T0.dock, T0.side)) : mix(.90, 2.835, E(T0.up, T0.end - .5)); u.syncLifts(); for (const e of u.waiting) e.visible = false; for (const e of u.roomOnly) e.visible = true;
  const m = new T.Matrix4(), tm = new T.Matrix4(), hid = new T.Matrix4().makeScale(0, 0, 0).setPosition(0, -9, 0), step = u.row.step, edge = -(G.WA / 2) - step * .5;
  for (const S of u.row.sets) { for (let k = 0; k < 8; k++) for (let i = 0; i < S.w; i++) { if (!k && t >= 11.6) m.copy(hid); else m.copy(tm.makeTranslation(0, !k && t > 6.5 ? LA.position.y - 2.685 : 0, step * E(2, 6) + (k ? 0 : (LZ - edge - step) * E(2, 6)))).multiply(S.m[k * S.w + i]); S.e.setMatrixAt(S.i + k * S.w + i, m); } S.e.instanceMatrix.needsUpdate = true; S.e.boundingSphere = null; }
  // where the cart is
  const W = c.ways ||= waysFor(vz), back = t >= T0.gone, w = back ? W.home : W.out, s0 = 1.7 - (DX - OFF), run = back ? cl((t - T0.home) / (T0.dock - T0.home), 0, 1) : cl((t - T0.push) / (T0.gone - T0.push), 0, 1), s = back ? mix(BEHIND, w.len - s0, run) : mix(s0, w.len - WB, run), p = cartPose(w, s), away = t > T0.gone - .4 && t < T0.home;
  c.C.visible = c.crew.visible = !away; const ya = floorY(...p.a), yb = floorY(...p.b); c.C.position.set(p.x, (ya + yb) / 2, p.z); c.C.rotation.order = "YXZ"; c.C.rotation.y = p.h - Math.PI / 2; c.C.rotation.z = Math.atan2(yb - ya, 2 * WB);
  // the trays: three were already on it; the fourth slides across from the lift, and later one slides back on to a lift. The cart's own +x points the way it goes
  const sd = 2, gap = Math.abs(LZ - DZ), dz = back ? gap * E(T0.side + .4, T0.put) : gap * (1 - E(12, 14.6)), late = !back && t < 11.6, dir = back ? 1 : -1, tall = back ? .2 : 1;
  c.spots.forEach(([X, Y], i) => { const it = i === (back ? 3 : 2), D = it ? dz * -dir * (back ? -1 : 1) : 0, up = it && back && t > T0.put ? LB.position.y - .90 : 0; for (const [e, h, k, ky] of [[c.tr, 0, 1, 1], [c.me, .043, 1, 1], [c.cr, .055, .9, .9 * tall]]) { if (it && late) m.copy(hid); else m.makeScale(k, ky, k).setPosition(X, Y + .055 + h + up, D); e.setMatrixAt(i, m); } }); for (const e of [c.tr, c.me, c.cr]) e.instanceMatrix.needsUpdate = true;
  // the crew member: beside the cart to slide the tray, behind it to push
  const sx = back ? -1 : 1, side = [sx * DX, DZ + CART.W / 2 + .36], hind = [p.x - Math.sin(p.h) * BEHIND, p.z - Math.cos(p.h) * BEHIND], hh = p.h, lim = .23 + Math.max(0, hind[1] + 1.08) * 5; if (back && hind[1] > -3) hind[0] = Math.min(hind[0], lim); const k = back ? E(T0.dock, T0.side) : 1 - E(T0.walk, T0.push), R2 = route(back ? [hind, [.52, -1.0], [.52, .30], side] : [hind, [1.62, .28], side]), pp = R2.at(k * R2.len), [px, pz] = pp, pq = R2.at(k * R2.len + (back ? .2 : -.2)), turn = k > .02 && k < .93, going = run > 0 && run < 1 || k > 0 && k < 1; let a0 = hh, a1 = Math.PI; if (a0 < 0) a0 += 2 * Math.PI;
  c.crew.position.set(px, floorY(px, pz), pz); c.crew.rotation.y = turn ? Math.atan2(pq[0] - px, pq[1] - pz) : k >= .93 ? a1 : a0; c.crew.userData.legs.forEach((l, i) => { l.rotation.x = going ? Math.sin(t * 5.6) * .42 * (i ? -1 : 1) : 0; });
  door(t > T0.push + 3 && t < T0.gone - 2 || t > T0.home - 1 && t < T0.home + 7); for (const e of u.fans) e.rotation.z += dt * 5;
  return t < 2 ? 0 : t < 6.5 ? 1 : t < 11.6 ? 2 : t < T0.push ? 3 : t < T0.home ? 4 : 5; }
