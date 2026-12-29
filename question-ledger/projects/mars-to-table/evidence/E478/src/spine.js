// The spine: D-400 (size, hatches), D-206 (cabinet places to scale, floor 1.08 m below the axis). World frame: x along the spine, y = 0 is the room floor level.
import { T, mats, Batch, box, cyl, tag, inst, person, shadow, textTex, triTex, plateTex, pipe } from "./kit.js";
import { hatch, G } from "./room.js";
export const S = { L: 26.1, R: 1.72, LIN: 1.62, FLOOR: G.AXIS - 1.08, BAY: 8.7 };
export function buildSpine() {
  const M = mats(), g = new T.Group(), b = new Batch(), F = S.FLOOR, lin = new T.MeshStandardMaterial({ ...triTex(30, 4), bumpScale: 1.4, roughness: .62, side: T.BackSide });
  const tube = (r, m) => { const e = new T.Mesh(new T.CylinderGeometry(r, r, S.L, 56, 1, true), m); e.rotation.z = Math.PI / 2; e.position.set(S.L / 2, G.AXIS, 0); e.receiveShadow = true; return tag(e, "SHL-SP"); }; g.userData.shell = [tube(S.LIN, lin), tube(S.R, M.hullIn)]; g.add(...g.userData.shell);
  const cap = new T.Mesh(new T.SphereGeometry(S.LIN, 40, 16, 0, Math.PI * 2, 0, Math.PI / 2), lin); cap.scale.set(1, .86 / S.LIN, 1); cap.rotation.z = -Math.PI / 2; cap.position.set(S.L, G.AXIS, 0); g.add(tag(cap, "SHL-SP"));
  const fg = new T.BoxGeometry(S.L + .5, .05, 2.40), uv = fg.attributes.uv, p = fg.attributes.position; for (let i = 0; i < uv.count; i++) uv.setXY(i, p.getX(i) / .6, p.getZ(i) / .6); const fl = new T.Mesh(fg, M.floor); fl.position.set(S.L / 2 + .25, F - .025, 0); fl.receiveShadow = true; g.add(tag(fl, "SHL-SP"));
  // bulkheads and hatches at the bay lines and both ends
  const hs = []; for (const [x, n] of [[0, "HT-SP-01"], [S.BAY, "HT-SP-02"], [2 * S.BAY, "HT-SP-03"], [S.L + .6, "HT-SP-04"]]) {
    const sh = new T.Shape(); sh.absarc(0, 1.08, x > S.L ? 1.28 : S.LIN, 0, Math.PI * 2); const o = new T.Path(); const w = .5, h = 1.9, r = .22; o.moveTo(-w + r, .02); o.lineTo(w - r, .02); o.absarc(w - r, r + .02, r, -Math.PI / 2, 0); o.lineTo(w, h - r); o.absarc(w - r, h - r, r, 0, Math.PI / 2); o.lineTo(-w + r, h); o.absarc(-w + r, h - r, r, Math.PI / 2, Math.PI); o.lineTo(-w, r); o.absarc(-w + r, r + .02, r, Math.PI, Math.PI * 1.5); sh.holes.push(o);
    const e = shadow(new T.Mesh(new T.ExtrudeGeometry(sh, { depth: .08, bevelEnabled: false, curveSegments: 40 }), M.cream)); e.rotation.y = Math.PI / 2; e.position.set(x - .04, F, 0); g.add(tag(e, "HT")); g.userData["bulk" + n] = e;
    const k = hatch(); k.rotation.y = Math.PI / 2; k.position.set(x, F, 0); g.add(k); hs.push(k); const s = new T.Mesh(new T.PlaneGeometry(.5, .125), new T.MeshStandardMaterial({ map: textTex([n], { bg: "#12202b", fg: "#f3c98f" }) })); s.rotation.y = -Math.PI / 2; s.position.set(x - .09, F + 2.17, 0); g.add(s); const s2 = s.clone(); s2.rotation.y = Math.PI / 2; s2.position.x = x + .09; g.add(s2); }
  g.userData.hatches = hs;
  // cabinets: length and side from the D-206 plan, distance from the wall from its section (top corner touches the 3.24 m room circle)
  const cab = (id, x0, x1, side, dep, n, m) => { const w = x1 - x0, h = 2.29, z = side * (1.075 - dep / 2), k = Math.round(w / .47); b.box(w, h, dep, "white", id, (x0 + x1) / 2, F + h / 2, z); for (let i = 0; i < k; i++) { const x = x0 + (i + .5) * w / k, zf = z - side * (dep / 2 + .008); b.box(w / k - .03, h - .12, .016, "cream", id, x, F + h / 2, zf).box(.14, .09, .02, "screen", id, x, F + 1.62, zf - side * .008).box(.03, .16, .03, "black", id, x + w / k * .33, F + 1.15, zf - side * .015).box(.02, .02, .02, "green_led", id, x - .05, F + 1.50, zf - side * .01).box(.02, .02, .02, "amber_led", id, x + .05, F + 1.50, zf - side * .01); for (let j = 0; j < 5; j++) b.box(w / k - .14, .012, .02, "dark", id, x, F + .22 + j * .045, zf - side * .006); } b.box(w, .06, .02, m, id, (x0 + x1) / 2, F + 2.14, z - side * (dep / 2 + .02)); b.solid(id, (x0 + x1) / 2, F + h / 2, z, w, h, dep, "spine"); };
  cab("MDP-01", 1.0, 3.35, -1, .97, 5, "blue"); cab("ESB-01", 5.72, 7.34, 1, 1.22, 3, "green"); cab("ESB-02", 23.10, 24.72, 1, 1.22, 3, "orange");
  // overhead: air duct, lamps, pipes and trays
  b.cyl(.1475, S.L - .3, "duct", "A-SP", S.L / 2, F + 2.52, .30, "x", 28); for (let x = 1; x < S.L; x += 1.45) b.geo(new T.TorusGeometry(.152, .012, 6, 28), "alu", "A-SP", x, F + 2.52, .30, Math.PI / 2);
  for (const [z, y, r, m] of [[-.42, 2.55, .020, "blue"], [-.50, 2.50, .020, "purple"], [-.58, 2.45, .028, "teal"], [-.67, 2.39, .028, "orange"], [-.76, 2.32, .014, "yellow"]]) b.cyl(r, S.L - .2, m, "A-SP", S.L / 2, F + y, z, "x", 12);
  b.box(S.L - .3, .03, .26, "alu", "A-SP", S.L / 2, F + 2.33, .74); for (let i = 0; i < 6; i++) b.cyl(.014, S.L - .3, ["black", "red", "black", "blue", "black", "yellow"][i], "A-SP", S.L / 2, F + 2.36, .64 + i * .04, "x", 8);
  for (let x = 1.4; x < S.L; x += 1.45) b.box(.9, .03, .12, "lamp", "SHL-SP", x, F + 2.60, -.08);
  const fc = [1.9, 3.9, 4.9, 7.8, 8.2, 9.8, 13.0, 16.4, 18.4, 21.8, 25.2]; for (const x of fc.slice(0, 11)) b.box(.7, .30, .24, "white", "FC-SP", x, F + 2.05, x < 3.6 || x > 24 ? .99 : -1.0).box(.6, .02, .02, "dark", "FC-SP", x, F + 1.95, x < 3.6 || x > 24 ? .86 : -.87);
  // cylinders and breathing kit in each segment (D-700)
  for (const x of [8.15, 12.4, 18.2]) for (let i = 0; i < 3; i++) b.cyl(.085, .95, "teal", "PBA", x - i * .2, F + .5, x > 8.6 ? 1.02 : -1.02, "y", 18).ball(.085, "teal", "PBA", x - i * .2, F + .975, x > 8.6 ? 1.02 : -1.02);
  // reserve tank under the deck, drawn long and low because that is the space there
  const u = new Batch(); u.cyl(.23, 4.2, "blue", "TK-W-RES", 12.6, F - .30, 0, "x", 28); for (const x of [10.7, 12.6, 14.5]) u.geo(new T.TorusGeometry(.236, .014, 6, 30), "steel", "TK-W-RES", x, F - .30, 0, Math.PI / 2); g.add(u.build());
  // handrail and floor line
  for (const z of [-1.13, 1.13]) for (const [a, c] of [[9.3, 11.6], [14.6, 16.8], [18.9, 20.3]]) b.cyl(.018, c - a, "yellow", "SHL-SP", (a + c) / 2, F + 1.02, z, "x", 10);
  const p1 = person("suit"), p2 = person("suit2", "work"); p1.position.set(10.4, F, .2); p1.rotation.y = Math.PI / 2; p2.position.set(2.75, F, .46); p2.rotation.y = Math.PI * 1.04; g.add(p1, p2); g.userData.people = [p1, p2];
  g.add(b.build()); g.userData.solids = b.solids; return g;
}
export function collar(dir) {   // short neck between the spine and a room's end cap, with a small ramp: the two floors differ by 0.195 m
  const M = mats(), g = new T.Group(), n = new T.Mesh(new T.CylinderGeometry(1.22, 1.22, .62, 40, 1, true), new T.MeshStandardMaterial({ color: 0xb8bfc4, metalness: .4, roughness: .5, side: T.BackSide })); n.rotation.x = Math.PI / 2; n.position.set(0, .98, dir * 1.62); g.add(tag(n, "HT")); const w = new T.BufferGeometry(), a = S.FLOOR; const z0 = 1.12, z1 = 1.98; w.setAttribute("position", new T.Float32BufferAttribute([-.5, a, dir * z0, .5, a, dir * z0, .5, .012, dir * z1, -.5, .012, dir * z1], 3)); w.setIndex([0, 1, 2, 0, 2, 3, 2, 1, 0, 3, 2, 0]); w.setAttribute("uv", new T.Float32BufferAttribute([0, 0, 1.6, 0, 1.6, 1.4, 0, 1.4], 2)); w.computeVertexNormals(); const m = new T.Mesh(w, M.floor); m.receiveShadow = true; g.add(tag(m, "HT")); return g;
}
