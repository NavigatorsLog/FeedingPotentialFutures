// The outside of the base, made once and used by both views, "Outside" and "How it is built" (E-528), so that the two cannot drift apart.
// D-400 (sizes), D-801 (order), D-802 (beds, wrap, soil). AI safety gate not yet passed; human review required (DR-25).
import { T, mats, Batch, tag, shadow, PHONE } from "./kit.js";
import { mergeGeometries } from "three/addons/utils/BufferGeometryUtils.js";
import { G } from "./room.js";
import { beamZ } from "./floor.js";
import { GY, SR, bed, deck } from "./soil.js";
import { hatchUnit } from "./hatch.js";
const A = G.AXIS, R = G.R, HD = G.HEAD, ZL = 12.67 / 2 + 1.90;
export const PIECE = 8.7, STANDS = [[1.2, 7.5], [9.9, 16.2], [18.6, 24.9]];   // two stands under each corridor piece, clear of the doorways [CL]
export const lag = (n, moon) => moon ? .03 : n[0] === "G" ? .075 : .05;       // insulation: 75 mm on Mars growth rooms, 50 mm on the rest (D-802, DR-206); a foil blanket on the Moon
// half: +1 far half, -1 near half, 0 whole; centre line at y = AXIS. ribs: the ring frames every metre, as on the finished shell
export function shell(half, L, off, mt, open, ribs) {
  const g = new T.Group(), z0 = half === 0 ? -L / 2 : 0, len = half === 0 ? L : L / 2, r = R + off, n = PHONE.on ? 40 : 64, L1 = [new T.CylinderGeometry(r, r, len, n, 1, true).rotateX(Math.PI / 2).translate(0, A, half === -1 ? -len / 2 : z0 + len / 2)];
  for (const s of half === 0 ? [-1, 1] : [half]) L1.push(new T.SphereGeometry(r, n, PHONE.on ? 8 : 18, 0, Math.PI * 2, 0, Math.PI / 2).scale(1, (HD + off) / r, 1).rotateX(s * Math.PI / 2).translate(0, A, s * L / 2)); const c = mergeGeometries(L1); g.add(shadow(new T.Mesh(c, mt))); if (open) g.add(shadow(new T.Mesh(c.clone().translate(0, -A, 0).scale(.996, .996, 1).translate(0, A, 0), open)));
  if (ribs) { const b = new Batch(); for (const z of beamZ(L)) if (!half || z * half > 0) b.geo(new T.TorusGeometry(r + .01, .035, 6, 64), "alu", "SHL-Gn", 0, A, z); b.build(g); } return g;
}
export function wrapMat() { const M = mats(); if (M.wrap) return M.wrap; const c = document.createElement("canvas"); c.width = c.height = 128; const k = c.getContext("2d"); k.fillStyle = "#808080"; k.fillRect(0, 0, 128, 128); const gr = k.createRadialGradient(64, 64, 6, 64, 64, 78); gr.addColorStop(0, "#fff"); gr.addColorStop(1, "#3a3a3a"); k.fillStyle = gr; k.fillRect(0, 0, 128, 128); const t = new T.CanvasTexture(c); t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(24, 13); return M.wrap = new T.MeshStandardMaterial({ color: 0xeee9dc, metalness: .25, roughness: .42, bumpMap: t, bumpScale: 3 }); }
export const wrapRoom = (v, half, moon, w = wrapMat()) => { const e = shell(half, v[3], lag(v[0], moon), w); e.position.set(v[1], 0, v[2]); return tag(e, "INSUL"); };
const tube = (r, x0, x1, m) => { const e = new T.Mesh(new T.CylinderGeometry(r, r, x1 - x0, 56, 1, true).rotateZ(Math.PI / 2), m); e.position.set((x0 + x1) / 2, A, 0); return shadow(e); };
const head = (r, x, m) => { const e = new T.Mesh(new T.SphereGeometry(r, PHONE.on ? 32 : 56, PHONE.on ? 6 : 12, 0, Math.PI * 2, Math.asin(1.30 / r), Math.PI / 2 - Math.asin(1.30 / r)).scale(1, .859 / SR * r / r, 1).rotateZ(-Math.PI / 2), m); e.position.set(x, A, 0); return shadow(e); };   // the corridor's far end: a 2:1 head with a hatch in it (D-400 note 9)
export function wrapCorridor(n, moon, w = wrapMat()) { const g = new T.Group(), o = lag("SP", moon); g.add(tube(SR + o, .08, n * PIECE - .08, w)); if (n === 3) g.add(head(SR + o, n * PIECE, w)); return tag(g, "INSUL"); }
// the first n corridor pieces. doors: [x, side, hatch id] where a doorway has no room yet, so its shut hatch shows
export function corridor(n, doors = []) {
  const M = mats(), g = new T.Group(), b = new Batch(), x1 = n * PIECE; g.add(tag(tube(SR, 0, x1, M.hull), "SHL-SP"));
  for (let k = 0; k < n; k++) { const x0 = k * PIECE; for (const x of [2.2, 6.5]) b.geo(new T.TorusGeometry(SR + .01, .035, PHONE.on ? 4 : 6, PHONE.on ? 36 : 56), "alu", "SHL-SP", x0 + x, A, 0, Math.PI / 2); for (const s of [-1, 1]) if (!(k === 2 && s > 0)) b.geo(new T.CylinderGeometry(1.29, 1.29, .62, 44, 1, true).rotateX(Math.PI / 2), "alu", "HT-N", x0 + 4.35, A, s * 1.70).geo(new T.TorusGeometry(1.31, .035, 6, 44), "steel", "HT-N", x0 + 4.35, A, s * 1.985); }
  for (let k = 0; k <= n; k++) for (const s of k === 0 ? [.03] : k === n ? [-.03] : [-.04, .04]) b.geo(new T.CylinderGeometry(SR + .08, SR + .08, .06, 56, 1, true).rotateZ(Math.PI / 2), "steel", "GJ", k * PIECE + s, A, 0).geo(new T.TorusGeometry(SR + .045, .035, 6, 56), "steel", "GJ", k * PIECE + s, A, 0, Math.PI / 2);
  if (n === 3) g.add(tag(head(SR, x1, M.hull), "SHL-SP"));
  g.add(b.build(new T.Group(), M)); const F = A - 1.08;
  for (const [id, x] of [["HT-SP-01", 0], n === 3 ? ["HT-SP-04", x1 + .53] : ["HT-SP-0" + (n + 1), x1]]) { const h = hatchUnit({ id, s: 1, plate: n === 3 && x ? 1.28 : SR - .104 }); h.rotation.y = -Math.PI / 2; h.position.set(x, F, 0); h.userData.near(false); g.add(h); }
  g.userData.doors = doors.map(([x, s, id]) => { const h = hatchUnit({ id, s: s > 0 ? -1 : 1 }); h.position.set(x, F, s * 1.929); h.rotation.y = s > 0 ? Math.PI : 0; h.userData.near(false); h.userData.at = id; g.add(h); return h; }); return g;
}
export function stands(n) { const M = mats(), b = new Batch(); for (const x of STANDS.slice(0, n).flat()) { for (const s of [-1, 1]) b.cyl(.07, 2.75, "steel", "STAND", x, GY + 1.3, s * 1.25, "y", PHONE.on ? 6 : 12).box(.5, .06, .5, "steel", "STAND", x, GY + .03, s * 1.25); b.box(.14, .14, 2.7, "steel", "STAND", x, A - SR - .06, 0).cyl(.03, 2.9, "steel", "STAND", x, GY + 1.0, 0, "z", 8); } return b.build(new T.Group(), M); }
export function bedsOf(VS, moon, m) { const l = VS.map(v => { const e = bed(v[3], 0, moon, m); return e.geometry.clone().translate(e.position.x + v[1], e.position.y, e.position.z + v[2]); }); return tag(shadow(new T.Mesh(mergeGeometries(l), m)), "BED"); }   // several beds in one piece
export function bedOf(v, half, moon, m) { const f = new T.Group(); f.add(bed(v[3], half, moon, m)); f.position.set(v[1], 0, v[2]); return tag(f, "BED"); }
export function deckOf(v, half, far) { const e = deck(v[3], half, true, undefined, far); e.position.set(v[1], 0, v[2]); return e; }
export function deckCorridor(n, far) { const c = deck(n * PIECE + .1, 0, false, SR, far); c.rotation.y = Math.PI / 2; c.position.set(n * PIECE / 2, 0, 0); return c; }
// the Lookout from outside: an eight-sided room 3.0 m long past the end of the commons, one six-sided window (D-400, HOLD 76)
export function lookout(v) { const M = mats(), g = new T.Group(), s = Math.sign(v[2]), b = new Batch(), c = new T.CylinderGeometry(1.40, 1.40, 3.23, 8, 1, true).rotateY(Math.PI / 8).rotateX(Math.PI / 2); b.geo(c, "hull", "LK-C1-01", 0, 1.02, ZL + 1.335);
  const ring = new T.Shape(), hole = new T.Path(); for (let i = 0; i < 8; i++) { const a = Math.PI / 8 + i * Math.PI / 4; ring[i ? "lineTo" : "moveTo"](1.40 * Math.cos(a), 1.40 * Math.sin(a)); } for (let i = 0; i < 6; i++) { const a = i * Math.PI / 3 + Math.PI / 6; hole[i ? "lineTo" : "moveTo"](.78 * Math.cos(a), .10 + .78 * Math.sin(a)); } ring.holes.push(hole); b.geo(new T.ExtrudeGeometry(ring, { depth: .14, bevelEnabled: false }), "alu", "LK-C1-01", 0, 1.02, ZL + 2.95); for (let i = 0; i < 3; i++) b.geo(new T.BoxGeometry(1.56, .035, .05), "alu", "LK-C1-01", 0, 1.12, ZL + 3.03, 0, 0, i * Math.PI / 3); const w = new T.Mesh(new T.CircleGeometry(.80, 6, Math.PI / 6), new T.MeshStandardMaterial({ color: 0x1d3140, roughness: .12, metalness: .6 })); w.position.set(0, 1.12, ZL + 3.02); g.add(tag(w, "LK-C1-01")); b.build(g); g.position.set(v[1], 0, v[2]); g.rotation.y = s < 0 ? Math.PI : 0; return g; }
