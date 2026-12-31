// The spine: D-400 (size, hatches), D-206 (cabinet places to scale, floor 1.08 m below the axis). World frame: x along the spine, y = 0 is the room floor level.
import { T, mats, mergeGeometries, Batch, box, cyl, tag, inst, person, shadow, textTex, triTex, plateTex, pipe } from "./kit.js";
import { G } from "./room.js";
import { signs, hungSigns } from "./safety.js";
import { hatchUnit, tubeWithDoors, H } from "./hatch.js";
import { services, collars, SLOTS, LAMPS } from "./services.js";
export const S = { L: 26.1, R: 1.72, LIN: 1.62, FLOOR: G.AXIS - 1.08, BAY: 8.7 };
export const RAIL = { H: .91, R: .01905, GAP: .057, SPAN: .9 }, RAILS = [[1, .35, 2.75], [-1, 5.98, 7.55], [1, 7.5, 8.45], [-1, 8.95, 11.42], [1, 9.6, 11.42], [-1, 14.45, 17.15], [1, 14.45, 17.15], [-1, 17.65, 20.12], [1, 18.45, 22.9], [-1, 23.25, 25.7]];   // side, from, to along the corridor [CL]
export function buildSpine() {
  const M = mats(), g = new T.Group(), b = new Batch(), F = S.FLOOR, lin = new T.MeshStandardMaterial({ ...triTex(6, 18), bumpScale: 1.4, roughness: .62, side: T.BackSide });
  const doors = [[4.35, -1], [4.35, 1], [13.05, -1], [13.05, 1], [21.75, -1]], tube = (r, m) => tag(tubeWithDoors(S.L, r, doors, m, G.AXIS), "SHL-SP"); g.userData.shell = [tube(S.LIN, lin), tube(S.R, M.hullIn)]; g.add(...g.userData.shell);
  const cap = new T.Mesh(new T.SphereGeometry(S.LIN, 64, 16, 0, Math.PI * 2, Math.asin(1.28 / S.LIN), Math.PI / 2 - Math.asin(1.28 / S.LIN)), lin); cap.scale.set(1, .86 / S.LIN, 1); cap.rotation.z = -Math.PI / 2; cap.position.set(S.L, G.AXIS, 0); g.add(tag(cap, "SHL-SP"));
  { const mk = (x0, x1, z0, z1) => { const g1 = new T.BoxGeometry(x1 - x0, .05, z1 - z0), uv = g1.attributes.uv, p = g1.attributes.position; for (let i = 0; i < uv.count; i++) uv.setXY(i, (p.getX(i) + (x0 + x1) / 2) / .6, (p.getZ(i) + (z0 + z1) / 2) / .6); return g1.translate((x0 + x1) / 2, F - .025, (z0 + z1) / 2); }, G1 = [mk(.01, S.L + .5, -.85, .85)];   // E-545: slots beside the doors, where the pipes come up
    for (const e of [1, -1]) { let x = .01; for (const [a, c] of [...SLOTS.filter(q => q[2] === e), [S.L + .5, S.L + .5]]) { if (a - x > .02) G1.push(e > 0 ? mk(x, a, .85, 1.2) : mk(x, a, -1.2, -.85)); x = c; } }
    const fl = new T.Mesh(mergeGeometries(G1), M.floor); fl.receiveShadow = true; g.add(tag(fl, "SHL-SP")); for (const [a, c, e] of SLOTS) b.box(c - a, .06, .012, "yellow", "SHL-SP", (a + c) / 2, F + .012, e * .856); }
  // bulkheads and hatches at the bay lines and both ends
  const hs = []; for (const [x, n] of [[0, "HT-SP-01"], [S.BAY, "HT-SP-02"], [2 * S.BAY, "HT-SP-03"], [S.L + .53, "HT-SP-04"]]) { const k = hatchUnit({ id: n, s: 1, plate: x > S.L ? 1.28 : S.LIN - .004 }); k.rotation.y = -Math.PI / 2; k.position.set(x, F, 0); g.add(k); hs.push(k); }   // each opens towards the habitat
  g.userData.hatches = hs;
  // cabinets: length and side from the D-206 plan, distance from the wall from its section (top corner touches the 3.24 m room circle)
  const cab = (id, x0, x1, side, dep, n, m) => { const w = x1 - x0, h = 2.29, z = side * (1.075 - dep / 2), k = Math.round(w / .47); b.box(w, h, dep, "white", id, (x0 + x1) / 2, F + h / 2, z); for (let i = 0; i < k; i++) { const x = x0 + (i + .5) * w / k, zf = z - side * (dep / 2 + .008); b.box(w / k - .03, h - .12, .016, "cream", id, x, F + h / 2, zf).box(.14, .09, .02, "screen", id, x, F + 1.62, zf - side * .008).box(.03, .16, .03, "black", id, x + w / k * .33, F + 1.15, zf - side * .015).box(.02, .02, .02, "green_led", id, x - .05, F + 1.50, zf - side * .01).box(.02, .02, .02, "amber_led", id, x + .05, F + 1.50, zf - side * .01); for (let j = 0; j < 5; j++) b.box(w / k - .14, .012, .02, "dark", id, x, F + .22 + j * .045, zf - side * .006); } b.box(w, .06, .02, m, id, (x0 + x1) / 2, F + 2.14, z - side * (dep / 2 + .02)); b.solid(id, (x0 + x1) / 2, F + h / 2, z, w, h, dep, "spine"); };
  cab("MDP-01", 1.0, 3.35, -1, .97, 5, "blue"); cab("ESB-01", 5.72, 7.34, 1, 1.22, 3, "green"); cab("ESB-02", 23.10, 24.72, 1, 1.22, 3, "orange");
  // E-544, E-545 (sheet D-417): two air ducts overhead, pipes and trays under the deck, everything beside each door
  const fine = new Batch(); services("sp", b, fine); for (const w of ["C1", "G1", "G2", "G3", "G4"]) collars(w, fine);
  for (const x of LAMPS) b.box(.9, .03, .12, "lamp", "SHL-SP", x, F + 2.363, 0);
  // fan coils stand clear of every door and its swing (E-480 P3): x and side [CL]
  for (const [x, z] of [[.78, 1], [1.61, 1], [2.44, 1], [6.45, -1], [7.4, -1], [9.8, -1], [11.0, -1], [15.2, -1], [18.45, -1], [19.65, -1], [25.2, 1]]) b.box(.5, .04, .30, "alu", "FC-SP", x, F + 2.05, z > 0 ? 1.24 : -1.25).box(.7, .30, .24, "white", "FC-SP", x, F + 2.05, z > 0 ? .99 : -1.0).box(.6, .02, .02, "dark", "FC-SP", x, F + 1.95, z > 0 ? .86 : -.87);
  // ---- fire water (E-541, sheet D-621): header 1 under the deck from the set in G1, header 2 overhead from the set in G4. By each door both meet behind check valves; one hand valve then feeds the room
  { const w = "WM-SP", W = h => Math.sqrt((S.LIN - .048) ** 2 - (h - 1.08) ** 2), HN = [2.342, .10], o = fine, ck = (x, h, z) => o.cyl(.024, .085, "steel", w, x, F + h, z, "y", 8).cyl(.027, .012, "steel", w, x, F + h, z, "y", 8);
    for (const [d, s, A, B, xl] of [[4.35, 1, 2.86, 2.985, [1.45, 4.35, 7.55]], [4.35, -1, 5.86, 5.725, null], [13.05, -1, 11.55, 11.685, null], [13.05, 1, 11.55, 11.685, [10.15, 13.05, 15.95]], [21.75, -1, 20.25, 20.385, [18.85, 21.75, 24.95]]]) {
      ck(A, .62, s * W(.62)); ck(A, 1.62, s * W(1.62)); const q = s * W(1.10);   // two check valves, a flow limiter, a hand valve that stays open
      o.cyl(.022, .05, "steel", w, (A + B) / 2, F + 1.10, q, "x", 8).box(.05, .05, .05, "steel", w, B, F + 1.30, s * W(1.30)).cyl(.045, .012, "red", w, B, F + 1.30, s * (W(1.30) - .055), "z", 10).cyl(.008, .05, "steel", w, B, F + 1.30, s * (W(1.30) - .03), "z", 8);
      if (xl) for (const x of xl) o.cyl(.016, .030, "red", w, x, F + HN[0] - .025, HN[1], "y", 6).cyl(.005, .010, "red", w, x, F + HN[0] - .045, HN[1], "y", 5); } }   // pipes: services.json
  // cylinders and breathing kit in each segment (D-700)
  for (const x of [8.15, 9.34, 18.2]) for (let i = 0; i < 3; i++) b.cyl(.085, .95, "teal", "PBA", x - i * .2, F + .475, x > 8.6 ? 1.02 : -1.02, "y", 18).ball(.085, "teal", "PBA", x - i * .2, F + .95, x > 8.6 ? 1.02 : -1.02);
  // reserve tank under the deck, drawn long and low because that is the space there
  const u = new Batch(); u.cyl(.23, 4.2, "blue", "TK-W-RES", 12.6, F - .30, 0, "x", 28); for (const x of [10.7, 12.6, 14.5]) u.geo(new T.TorusGeometry(.236, .014, 6, 30), "steel", "TK-W-RES", x, F - .30, 0, Math.PI / 2); g.add(u.build());
  // handrail and floor line
  // E-527: 38 mm tube, 0.91 m up, 57 mm clear of the wall, a bracket at most every 0.9 m, on every free stretch of wall (OSHA and NASA figures; sheet D-206)
  const fr = new Batch(); for (const [s, a, c] of RAILS) { const b_ = s > 0 ? fr : b; const y = F + RAIL.H, wall = Math.sqrt(S.LIN ** 2 - (RAIL.H - 1.08) ** 2), z = s * (wall - RAIL.GAP - RAIL.R), n = Math.ceil((c - a - .24) / RAIL.SPAN); b_.cyl(RAIL.R, c - a, "yellow", "RAIL-SP", (a + c) / 2, y, z, "x", 16);
    for (let i = 0; i <= n; i++) { const x = a + .12 + (c - a - .24) * i / n, l = RAIL.GAP + RAIL.R; b_.cyl(.012, l, "yellow", "RAIL-SP", x, y - .016, s * (wall - l / 2), "z", 10).cyl(.036, .010, "yellow", "RAIL-SP", x, y - .016, s * (wall - .004), "z", 18); } }
  g.add(g.userData.frontRail = fr.build());   // on the wall that the cut view takes away
  // E-547: signs in the corridor
  { const W = [["habitat", .075, F + 2.172, .195, Math.PI / 2, .37], ["oxygen", .075, F + 2.172, -.195, Math.PI / 2, .37], ["surface", 26.555, F + 2.172, -.195, -Math.PI / 2, .37], ["vacuum", 26.555, F + 2.172, .195, -Math.PI / 2, .37]]; for (const [x0, x1, s, d] of [[1.0, 3.35, -1, .97], [5.72, 7.34, 1, 1.22], [23.10, 24.72, 1, 1.22]]) W.push(["volt", (x0 + x1) / 2 + .02, F + 1.98, s * (1.075 - d - .012), s > 0 ? Math.PI : 0, .40]); for (const x of [8.15, 9.34, 18.2]) W.push(["mask", x - .2, F + 1.34, (x > 8.6 ? 1 : -1) * 1.10, x > 8.6 ? Math.PI : 0, .40]); g.add(signs(W)); g.add(hungSigns([["habitat", 3.45, F + 2.105, -.385, Math.PI / 2, .30, 2.44], ["oxygen", 3.45, F + 2.105, -.075, Math.PI / 2, .30, 2.44], ["vacuum", 23.0, F + 2.115, .19, -Math.PI / 2, .37, [2.896, 2.861]], ["surface", 23.0, F + 2.115, -.20, -Math.PI / 2, .37, [2.859, 2.895]]])); for (const x of [8.15, 9.34, 18.2]) for (const k of [-1, 1]) b.cyl(.008, 1.30, "steel", "SIGN", x - .2 + k * .17, F + .65, (x > 8.6 ? 1 : -1) * 1.115, "y", 6); }
  const p1 = person("suit"), p2 = person("suit2", "work"); p1.position.set(10.6, F, .74); p1.rotation.y = Math.PI / 2; p2.position.set(2.75, F, .46); p2.rotation.y = Math.PI * 1.04; g.add(p1, p2); g.userData.people = [p1, p2];
  const main = b.build(), fi = fine.build(); g.add(main, fi); g.userData.fine = fi; g.userData.solids = b.solids; return g;
}
