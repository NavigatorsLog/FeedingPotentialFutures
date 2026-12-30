// The spine: D-400 (size, hatches), D-206 (cabinet places to scale, floor 1.08 m below the axis). World frame: x along the spine, y = 0 is the room floor level.
import { T, mats, Batch, box, cyl, tag, inst, person, shadow, textTex, triTex, plateTex, pipe } from "./kit.js";
import { G } from "./room.js";
import { hatchUnit, tubeWithDoors, H } from "./hatch.js";
export const S = { L: 26.1, R: 1.72, LIN: 1.62, FLOOR: G.AXIS - 1.08, BAY: 8.7 };
export const RAIL = { H: .91, R: .01905, GAP: .057, SPAN: .9 }, RAILS = [[1, .35, 2.95], [-1, 5.75, 7.55], [1, 7.5, 8.45], [-1, 8.95, 11.65], [1, 9.6, 11.65], [-1, 14.45, 17.15], [1, 14.45, 17.15], [-1, 17.65, 20.35], [1, 18.45, 22.9], [-1, 23.15, 25.7]];   // side, from, to along the corridor [CL]
export function buildSpine() {
  const M = mats(), g = new T.Group(), b = new Batch(), F = S.FLOOR, lin = new T.MeshStandardMaterial({ ...triTex(6, 18), bumpScale: 1.4, roughness: .62, side: T.BackSide });
  const doors = [[4.35, -1], [4.35, 1], [13.05, -1], [13.05, 1], [21.75, -1]], tube = (r, m) => tag(tubeWithDoors(S.L, r, doors, m, G.AXIS), "SHL-SP"); g.userData.shell = [tube(S.LIN, lin), tube(S.R, M.hullIn)]; g.add(...g.userData.shell);
  const cap = new T.Mesh(new T.SphereGeometry(S.LIN, 64, 16, 0, Math.PI * 2, Math.asin(1.28 / S.LIN), Math.PI / 2 - Math.asin(1.28 / S.LIN)), lin); cap.scale.set(1, .86 / S.LIN, 1); cap.rotation.z = -Math.PI / 2; cap.position.set(S.L, G.AXIS, 0); g.add(tag(cap, "SHL-SP"));
  const fg = new T.BoxGeometry(S.L + .49, .05, 2.40), uv = fg.attributes.uv, p = fg.attributes.position; for (let i = 0; i < uv.count; i++) uv.setXY(i, p.getX(i) / .6, p.getZ(i) / .6); const fl = new T.Mesh(fg, M.floor); fl.position.set(S.L / 2 + .255, F - .025, 0); fl.receiveShadow = true; g.add(tag(fl, "SHL-SP"));
  // bulkheads and hatches at the bay lines and both ends
  const hs = []; for (const [x, n] of [[0, "HT-SP-01"], [S.BAY, "HT-SP-02"], [2 * S.BAY, "HT-SP-03"], [S.L + .53, "HT-SP-04"]]) { const k = hatchUnit({ id: n, s: 1, plate: x > S.L ? 1.28 : S.LIN - .004 }); k.rotation.y = -Math.PI / 2; k.position.set(x, F, 0); g.add(k); hs.push(k); }   // each opens towards the habitat
  g.userData.hatches = hs;
  // cabinets: length and side from the D-206 plan, distance from the wall from its section (top corner touches the 3.24 m room circle)
  const cab = (id, x0, x1, side, dep, n, m) => { const w = x1 - x0, h = 2.29, z = side * (1.075 - dep / 2), k = Math.round(w / .47); b.box(w, h, dep, "white", id, (x0 + x1) / 2, F + h / 2, z); for (let i = 0; i < k; i++) { const x = x0 + (i + .5) * w / k, zf = z - side * (dep / 2 + .008); b.box(w / k - .03, h - .12, .016, "cream", id, x, F + h / 2, zf).box(.14, .09, .02, "screen", id, x, F + 1.62, zf - side * .008).box(.03, .16, .03, "black", id, x + w / k * .33, F + 1.15, zf - side * .015).box(.02, .02, .02, "green_led", id, x - .05, F + 1.50, zf - side * .01).box(.02, .02, .02, "amber_led", id, x + .05, F + 1.50, zf - side * .01); for (let j = 0; j < 5; j++) b.box(w / k - .14, .012, .02, "dark", id, x, F + .22 + j * .045, zf - side * .006); } b.box(w, .06, .02, m, id, (x0 + x1) / 2, F + 2.14, z - side * (dep / 2 + .02)); b.solid(id, (x0 + x1) / 2, F + h / 2, z, w, h, dep, "spine"); };
  cab("MDP-01", 1.0, 3.35, -1, .97, 5, "blue"); cab("ESB-01", 5.72, 7.34, 1, 1.22, 3, "green"); cab("ESB-02", 23.10, 24.72, 1, 1.22, 3, "orange");
  // overhead: air duct, lamps, pipes and trays
  b.cyl(.1475, S.L - .3, "duct", "A-SP", S.L / 2, F + 2.52, .30, "x", 28); for (let x = 1; x < S.L; x += 1.45) b.geo(new T.TorusGeometry(.152, .012, 6, 28), "alu", "A-SP", x, F + 2.52, .30, Math.PI / 2);
  for (const [z, y, r, m] of [[-.42, 2.55, .020, "blue"], [-.50, 2.50, .020, "purple"], [-.58, 2.45, .028, "teal"], [-.67, 2.39, .028, "orange"], [-.76, 2.32, .014, "yellow"]]) { const x1 = S.L + .86 * Math.sqrt(1 - ((F + y - G.AXIS) ** 2 + z * z) / S.LIN ** 2) + .01; b.cyl(r, x1 + .01, m, "A-SP", (x1 - .01) / 2, F + y, z, "x", 12); }   // E-525: from end wall to end wall
  b.box(S.L - .3, .03, .26, "alu", "A-SP", S.L / 2, F + 2.33, .74); for (let i = 0; i < 6; i++) b.cyl(.014, S.L - .3, ["black", "red", "black", "blue", "black", "yellow"][i], "A-SP", S.L / 2, F + 2.36, .64 + i * .04, "x", 8);
  for (let x = 1.4; x < S.L; x += 1.45) { b.box(.9, .03, .12, "lamp", "SHL-SP", x, F + 2.60, -.08); for (const o of [-.35, .35]) { const y0 = F + 2.61, y1 = G.AXIS + Math.sqrt(S.LIN ** 2 - .08 ** 2) + .004; b.cyl(.008, y1 - y0, "lamp", "SHL-SP", x + o, (y0 + y1) / 2, -.08, "y", 8); } }   // E-524: each lamp hangs from the wall on two rods
  // fan coils stand clear of every door and its swing (E-480 P3): x and side [CL]
  for (const [x, z] of [[.9, 1], [1.9, 1], [2.75, 1], [6.3, -1], [7.4, -1], [9.8, -1], [11.3, -1], [15.2, -1], [18.6, -1], [20.0, -1], [25.2, 1]]) b.box(.5, .04, .30, "alu", "FC-SP", x, F + 2.05, z > 0 ? 1.24 : -1.25).box(.7, .30, .24, "white", "FC-SP", x, F + 2.05, z > 0 ? .99 : -1.0).box(.6, .02, .02, "dark", "FC-SP", x, F + 1.95, z > 0 ? .86 : -.87);
  // cylinders and breathing kit in each segment (D-700)
  for (const x of [8.15, 9.34, 18.2]) for (let i = 0; i < 3; i++) b.cyl(.085, .95, "teal", "PBA", x - i * .2, F + .475, x > 8.6 ? 1.02 : -1.02, "y", 18).ball(.085, "teal", "PBA", x - i * .2, F + .95, x > 8.6 ? 1.02 : -1.02);
  // reserve tank under the deck, drawn long and low because that is the space there
  const u = new Batch(); u.cyl(.23, 4.2, "blue", "TK-W-RES", 12.6, F - .30, 0, "x", 28); for (const x of [10.7, 12.6, 14.5]) u.geo(new T.TorusGeometry(.236, .014, 6, 30), "steel", "TK-W-RES", x, F - .30, 0, Math.PI / 2); g.add(u.build());
  // handrail and floor line
  // E-527: 38 mm tube, 0.91 m up, 57 mm clear of the wall, a bracket at most every 0.9 m, on every free stretch of wall (OSHA and NASA figures; sheet D-206)
  for (const [s, a, c] of RAILS) { const y = F + RAIL.H, wall = Math.sqrt(S.LIN ** 2 - (RAIL.H - 1.08) ** 2), z = s * (wall - RAIL.GAP - RAIL.R), n = Math.ceil((c - a - .24) / RAIL.SPAN); b.cyl(RAIL.R, c - a, "yellow", "RAIL-SP", (a + c) / 2, y, z, "x", 16);
    for (let i = 0; i <= n; i++) { const x = a + .12 + (c - a - .24) * i / n, l = RAIL.GAP + RAIL.R; b.cyl(.012, l, "yellow", "RAIL-SP", x, y - .016, s * (wall - l / 2), "z", 10).cyl(.036, .010, "yellow", "RAIL-SP", x, y - .016, s * (wall - .004), "z", 18); } }
  const p1 = person("suit"), p2 = person("suit2", "work"); p1.position.set(10.6, F, .74); p1.rotation.y = Math.PI / 2; p2.position.set(2.75, F, .46); p2.rotation.y = Math.PI * 1.04; g.add(p1, p2); g.userData.people = [p1, p2];
  g.add(b.build()); g.userData.solids = b.solids; return g;
}
