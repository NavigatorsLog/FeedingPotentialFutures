// E-528: everything here that is also in the Outside view comes from the same place, bodies.js, or is the very same object.
// How phase 1 goes together, stage by stage: E-484, D-801 (days from its middle guess, eight diggers, plus 14 days for the 6 m beds, E-501). Purple see-through shapes are machines nobody has chosen yet.
// Shells, joint places and the 0.5 m cover are to size. Bags are drawn bigger and fewer than real ones. AI safety gate not yet passed; human review required (DR-25).
import { T, mats, Batch, tag, shadow, noiseTex } from "./kit.js";
import { G } from "./room.js";
import { GY, VES, SR, bagList, bagField } from "./soil.js";
import { shell, wrapRoom, wrapCorridor, corridor, stands, bedOf, deckOf, deckCorridor, lag } from "./bodies.js";
export const V1 = VES.filter(v => ["C1", "G1", "G2"].includes(v[0]));
const A = G.AXIS, R = G.R, HD = G.HEAD, COL = 0xb39ff5;
export const STAGES = [
  [20, "The ground is marked and the site kit is out", "This is the first phase: three of the five rooms. Posts mark where each will sit. The machines are see-through because nobody has chosen them yet (HOLD 175)."],
  [80, "Beds packed, power on", "Diggers pack a bed for each room, 6 m wide and shaped to the round shell. Cables come in from two reactors 3 km away, tested before anything depends on them."],
  [92, "The corridor is down", "Two of its three pieces, joined between the doorways, with every hatch shut. They stand on steel frames, 2.1 m off the ground (HOLD 179)."],
  [112, "Room halves arrive", "Each room flies as two halves, racks or cupboards inside. The second half of the commons is on its way. The first growth room comes last."],
  [150, "Every joint is bolted", "Each 24 m seal gets its own leak check. No robot has been shown doing this yet (HOLD 177)."],
  [165, "Wrapped", "Insulation goes on before any soil. Inside, pipes, cables and ducts are being joined across each doorway.", "A foil blanket goes on, then a light deck on short posts. The blanket only works if nothing presses on it, so the deck will carry the soil. How robots set it is not worked out (HOLD 185)."],
  [243, "Soil going up, lights going on", "Bags of local soil are two thirds up, both sides together so no room can roll. Inside, the rooms were warmed, leak tested, then given air, water and light."],
  [283, "Covered", "Half a metre of soil on everything but the Lookout, which looks out through it, and 14 days of running empty behind it. Ready to be planted by robots, long before a crew arrives."],
  [283, "Cut open", "Half of one room is taken away. Trays are in, lights are on, nothing is planted yet. From inside to outside: shell, 75 mm of insulation, then soil. With its soil on, a room with no power stays warm for about 15 hours, not 9.", "Half of one room is taken away. Trays are in, lights are on, nothing is planted yet. From inside to outside: shell, foil blanket, an empty gap, the deck on its posts, then soil. With the power off, the room stays warm for 150 hours or more."],
  ["Later", "Two more rooms, and the third corridor piece", "G3 and G4 go on in a second phase. Those steps have not been worked out, so there are no days for them. This is the finished base of the Outside view. The crew's own habitat, by others, joins at the near end and is not drawn here."]];
export const CAMS = [[[34, 9, 30], [7, 0, 1]], [[36, 12, 32], [6, -1, 0]], [[27, 7, 20], [8, 0, 0]], [[30, 7.5, -37], [8.0, .6, -11]], [[33, 9, 31], [8.5, .8, 0]], [[33, 10, 31], [8.5, .8, 0]], [[33, 9.5, 30], [8.5, .6, 0]], [[36, 13, 33], [8.5, .3, 0]], [[9.5, 3.2, 25.5], [4.7, .55, 10.58]], [[42, 15, 36], [12, .3, 0]]];
const ghostM = new T.MeshStandardMaterial({ color: COL, transparent: true, opacity: .30, depthWrite: false, roughness: .6 }), edgeM = new T.LineBasicMaterial({ color: 0xcfc2ff, transparent: true, opacity: .85 });
function ghost(list, id) { const g = new T.Group(); for (const [geo, x, y, z, ry = 0, rz = 0] of list) { const m = new T.Mesh(geo, ghostM); m.position.set(x, y, z); m.rotation.set(0, ry, rz); const e = new T.LineSegments(new T.EdgesGeometry(geo, 25), edgeM); e.raycast = () => { }; m.add(e); g.add(m); } return tag(g, id); }
const Bx = (a, b, c) => new T.BoxGeometry(a, b, c), Cy = (r, h, ax = "z", n = 24) => { const g = new T.CylinderGeometry(r, r, h, n); if (ax === "z") g.rotateX(Math.PI / 2); if (ax === "x") g.rotateZ(Math.PI / 2); return g; };
function carrier() { const L = [[Bx(7.2, .5, 9.6), 0, 1.45, 0]]; for (const x of [-3, 3]) for (const z of [-3.6, 0, 3.6]) L.push([Cy(.62, .5, "x"), x, .62, z]); return ghost(L, "CARRIER"); }
function crane() { const L = [[Bx(3.4, .8, 3.4), 0, .8, 0], [Bx(.5, 9.5, .5), 0, 5.9, 0]], b = Bx(11, .45, .45); L.push([b, 5.0, 10.9, 0, 0, .06], [Bx(3, .45, .45), -1.8, 10.5, 0, 0, .06], [Bx(1.1, 1.1, 1.1), -3, 10, 0]); for (const [x, z] of [[-2.4, -2.4], [2.4, -2.4], [-2.4, 2.4], [2.4, 2.4]]) L.push([Cy(.35, .3, "y"), x, .15, z]); return ghost(L, "CRANE"); }
function digger() { return ghost([[Bx(.9, .32, .7), 0, .52, 0], [Cy(.24, .74), .95, .34, 0], [Cy(.24, .74), -.95, .34, 0], [Cy(.2, .14), .34, .2, .44], [Cy(.2, .14), -.34, .2, .44], [Cy(.2, .14), .34, .2, -.44], [Cy(.2, .14), -.34, .2, -.44]], "DIGGER"); }
export function buildStages(site, q) {
  const M = mats(), g = new T.Group(), moon = site === "moon", S = {}, on = (k, o) => { (S[k] ||= []).push(o); g.add(o); return o; }, sc = moon ? ["#707174", "#a6a7a9"] : ["#87512f", "#bb8459"];
  // 0 marks, 1 beds and stands
  { const b = new Batch(); for (const [, x, z, L] of V1) for (const s of [-1, 1]) for (const e of [-1, 1]) b.cyl(.03, 1.3, "orange", "MARK", x + s * 3.85, GY + .65, z + e * (L / 2 + HD), "y", 10).box(.3, .2, .02, "orange", "MARK", x + s * 3.85 + .17, GY + 1.2, z + e * (L / 2 + HD)); on("mark", b.build(new T.Group(), M)); }
  const bedM = new T.MeshStandardMaterial({ map: noiseTex(3, 6, sc[0], sc[1], 8), roughness: 1, color: moon ? 0xf2f2f4 : 0xe6dcd2 }); for (const v of V1) for (const h of [-1, 1]) on(v[0] === "G1" && h > 0 ? "bedOut" : "bed", bedOf(v, h, moon, bedM));
  on("cor", stands(2)); { const c = corridor(2, [[4.35, -1, "HT-C1-01"], [4.35, 1, "HT-G1-01"], [13.05, -1, "HT-G2-01"], [13.05, 1, "HT-G3-01"]]); on("cor", c); g.userData.doors = c.userData.doors; }
  // rooms on their way in: bare halves with their frames. Once a room is whole, the page shows the same shell as the Outside view, and inside it the real room (app.js)
  const at = (o, v) => { o.position.set(v[1], 0, v[2]); return o; }, inM = M.hullIn; for (const v of V1) { const s = Math.sign(v[2]);
    for (const [k, h] of [["near", -s], ["far", s]]) { const o = tag(shell(h, v[3], 0, M.hull, inM, true), v[0] === "C1" ? "SHL-C1" : "SHL-Gn"); on(k + v[0], at(o, v)); }
    const rg = shadow(new T.Mesh(new T.CylinderGeometry(R + .08, R + .08, .085, 72, 1, true), M.steel)), nj = new T.Group(); rg.rotation.x = Math.PI / 2; rg.position.y = A; nj.add(rg); on("ring" + v[0], at(nj, v)); }
  { const f = new T.Group(); for (const v of V1) for (const h of [-1, 1]) v[0] === "G1" && h > 0 ? on("wrapOut", wrapRoom(v, h, moon)) : f.add(wrapRoom(v, h, moon)); f.add(wrapCorridor(2, moon)); on("wrap", tag(f, "INSUL")); }
  // the cut face of the open room: shell and wrap as thick as they are
  { const f = new T.Group(), v = V1.find(e => e[0] === "G1"), w = lag("G1", moon), rgs = [[R - .03, R, M.steel, "SHL-Gn"], [R, R + w, M.cream, "INSUL"]]; for (const [a, b, m, id] of rgs) { const e = new T.Mesh(new T.RingGeometry(a, b, 96), m); e.position.set(0, A, .004); f.add(tag(e, id)); } on("face", at(f, v)); }
  // the Moon's deck, then the soil bags
  if (moon) { for (const v of V1) for (const h of [-1, 1]) on(v[0] === "G1" && h > 0 ? "deckOut" : "deck", deckOf(v, h)); on("deck", deckCorridor(2)); }
  const L = bagList(q, moon, V1, 17.4), F = bagField(L, sc, e => e[8] === "G1" && e[2] > 10.58 ? "out" : "in"), BG = []; for (const k in F) { const f = new T.Group(); for (const [m, y] of F[k]) { f.add(m); BG.push([m, y]); } on(k === "out" ? "bagsOut" : "bags", tag(f, "COVER")); } const yCut = L[Math.floor(L.length * .66)][1];
  { const f = new T.Group(); for (const [x, y, z, p] of [[4.35, 3.6, 9.6, 26], [4.35, -.7, 10.2, 7], [2.5, 2.2, 13.5, 16], [7.5, -.6, 14, 14]]) { const l = new T.PointLight(0xfff1dc, p, 16, 1.6); l.position.set(x, y, z); f.add(l); } on("cutLight", f); }   // so the cut can be seen into
  // site machines
  const car = carrier(); car.position.set(24, GY, -13); on("kit", car); const cr = crane(); cr.position.set(24, GY, 6); cr.rotation.y = 2.6; on("kit", cr); const digs = new T.Group(); [[-5, 6], [-6, -4], [20, 1.5], [22, -4], [21, 13], [-4, 15], [15, 9], [18, 17]].forEach(([x, z], i) => { const d = digger(); d.position.set(x, GY, z); d.rotation.y = i * 1.3; digs.add(d); }); on("dig", digs);
  // what is there at each step. The page adds the whole shells, the crossover and the rooms' insides (E-528)
  g.userData.bagCount = L.length; g.userData.set = i => { const s = (k, v) => (S[k] || []).forEach(o => { o.visible = v; }), cut = i === 8, last = i === 9; s("mark", i < 4); s("bed", i >= 1 && !last); s("bedOut", i >= 1 && i < 8); s("cor", i >= 2 && !last); for (const n of ["C1", "G2", "G1"]) { s("near" + n, n !== "G1" && i === 3 || n === "G1" && cut); s("far" + n, n === "C1" && i === 3); s("ring" + n, i === 3 && n !== "G1"); } const f = S.farC1[0], v = V1.find(e => e[0] === "C1"); f.position.set(v[1], i === 3 ? 1.72 : 0, v[2] - (i === 3 ? 7.5 : 0));
    for (const h of g.userData.doors) h.visible = i === 2 || i >= 3 && h.userData.at === "HT-G3-01" || i === 3 && h.userData.at === "HT-G1-01";
    s("face", cut); s("wrap", i >= 5 && !last); s("wrapOut", i >= 5 && i < 8); s("deck", i >= 5 && !last); s("cutLight", cut); s("deckOut", i >= 5 && i < 8); s("bags", i >= 6 && !last); s("bagsOut", i >= 6 && i < 8); s("kit", i < 6); s("dig", i < 2 || i === 6); for (const [e, y] of BG) e.count = i === 6 ? y.filter(v => v <= yCut).length : y.length; car.position.set(i === 3 ? 4.35 : i >= 4 ? 30 : 24, GY, i === 3 ? v[2] - 7.5 - v[3] / 4 : i >= 4 ? -20 : -13); cr.position.set(i === 3 ? -5 : i === 2 ? -4 : i >= 4 ? 23 : 24, GY, i === 3 ? -21 : i === 2 ? -9 : i >= 4 ? -15 : 6); cr.rotation.y = i === 3 ? .1 : i === 2 ? -.9 : 2.6; };
  return g;
}
