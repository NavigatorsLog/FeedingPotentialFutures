import * as T from "three";
// what holds the floor up (E-503, D-803): a beam at every ring frame, each on two posts; tracks under the racks' feet
export const FB = { H: .12, B: .05, TF: .003, TW: .0015, TOP: -.03, PX: 1.075, PS: .06, RC: 3.70, GW: .6, GL: 6.7, SX: 3.36, SW: .15, SR: 3.57, SD: 1.5 };   // G: grating in the walkway; S: slots along the walls and their skirts (E-507)
// where the ribs of a shell stand, and a floor beam at each: every metre, clear of the middle joint. The commons has one more, so that its ribs line up with G2's beside tunnel XO-01 (E-531)
export const beamZ = L => { const o = []; for (let z = .5; z < L / 2; z += 1) o.push(z, -z); return Math.abs(L - 12.67) < .02 ? [...o.filter(z => z < 4), 4.25, 5, 6] : o; };
export function floorFrame(b, L, G, tracks = true, strong = [], ends = ["near", "far"]) {   // b: the room's batch, one material, one draw
  const zs = beamZ(L), w = 2 * Math.sqrt(FB.RC ** 2 - (G.AXIS - FB.TOP + FB.H) ** 2), y1 = G.AXIS - Math.sqrt(FB.RC ** 2 - FB.PX ** 2);
  for (const z of zs) {
    const e = tracks && (Math.abs(z) === 1.5 || Math.abs(z) === 6.5) ? { TF: .005 } : FB, y0 = FB.TOP - FB.H, h = y0 - y1; if (strong.includes(z)) { const h2 = FB.TOP - .10 - y1, w2 = 2 * Math.sqrt(FB.RC ** 2 - (G.AXIS - FB.TOP + .10) ** 2); b.box(w2, .005, .10, "alu", "FLR", 0, FB.TOP - .0025, z).box(w2, .005, .10, "alu", "FLR", 0, FB.TOP - .0975, z).box(w2, .09, .0015, "alu", "FLR", 0, FB.TOP - .05, z); b.solid("FLR beam", 0, FB.TOP - .05, z, w2, .10, .10, "floor"); for (const x of [-2.58, -1.80, -FB.PX, FB.PX]) { const f = G.AXIS - Math.sqrt(FB.RC ** 2 - x * x), t = FB.TOP - .10; b.box(FB.PS, t - f, FB.PS, "alu", "FLR", x, (t + f) / 2, z).box(.16, .012, .16, "alu", "FLR", x, f + .03, z); b.solid("FLR post", x, (t + f) / 2 + .04, z, FB.PS, t - f - .08, FB.PS, "floor"); } continue; }   // E-537, E-566: a third and a fourth post and a stronger beam under the digester, the nitrifier and the burner
      // heavier under the ends of the rack runs, where the racks lean at launch (E-503 A3)
    b.box(w, e.TF, FB.B, "alu", "FLR", 0, FB.TOP - e.TF / 2, z).box(w, e.TF, FB.B, "alu", "FLR", 0, y0 + e.TF / 2, z).box(w, FB.H - 2 * e.TF, FB.TW, "alu", "FLR", 0, FB.TOP - FB.H / 2, z); b.solid("FLR beam", 0, FB.TOP - FB.H / 2, z, w, FB.H, FB.B, "floor");
    for (const s of [-1, 1]) { b.box(FB.PS, h, FB.PS, "alu", "FLR", s * FB.PX, y0 - h / 2, z).box(.16, .012, .16, "alu", "FLR", s * FB.PX, y1 + .03, z); b.solid("FLR post", s * FB.PX, y0 - h / 2 + .04, z, FB.PS, h - .08, FB.PS, "floor"); }
  }
  for (const q of [.667, 1.567]) for (const e of [-1, 1]) {   // E-562: the floor runs 1.8 m on into the rounded ends, and nothing held it there. The same beam at 1.0 and 1.9 m past the last frame, each on two posts; its ends and posts stand on welded pads
    const z = e * (L / 2 + q), r = FB.RC * Math.sqrt(1 - (q / 1.85) ** 2), w = 2 * Math.sqrt(r * r - (G.AXIS - FB.TOP + FB.H) ** 2), y1 = G.AXIS - Math.sqrt(r * r - FB.PX ** 2), y0 = FB.TOP - FB.H, h = y0 - y1; if (ends.includes(z < 0 ? "near" : "far")) {
      b.box(w, FB.TF, FB.B, "alu", "FLR", 0, FB.TOP - FB.TF / 2, z).box(w, FB.TF, FB.B, "alu", "FLR", 0, y0 + FB.TF / 2, z).box(w, FB.H - 2 * FB.TF, FB.TW, "alu", "FLR", 0, FB.TOP - FB.H / 2, z); b.solid("FLR beam", 0, FB.TOP - FB.H / 2, z, w, FB.H, FB.B, "floor");
      for (const s of [-1, 1]) { b.box(FB.PS, h, FB.PS, "alu", "FLR", s * FB.PX, y0 - h / 2, z).box(.10, .012, .10, "alu", "FLR", s * FB.PX, y1 + .02, z); b.solid("FLR post", s * FB.PX, y0 - h / 2 + .04, z, FB.PS, Math.max(h - .08, .05), FB.PS, "floor"); } } }
  if (tracks) {   // openings that let warm gas rise and cold gas sink with no power (E-507, D-803)
    for (let i = 0; i < 12; i++) b.box(.005, .03, FB.GL, "dark", "FLR", (i - 5.5) * .05, -.015, 0); for (let i = 0; i <= 13; i++) b.box(FB.GW, .03, .005, "dark", "FLR", 0, -.015, (i / 13 - .5) * (FB.GL - .01));
    for (const s of [-1, 1]) { for (const d of [-.05, 0, .05]) b.box(.005, .03, L, "dark", "FLR", s * FB.SX + d, -.015, 0);
      const n = 5, th = y => Math.acos((G.AXIS - y) / FB.SR), t0 = th(-.17), t1 = th(-FB.SD); for (let i = 0; i < n; i++) { const t = t0 + (t1 - t0) * (i + .5) / n; for (const [z0, z1] of s > 0 ? [[-L / 2, -.12], [.12, 1.6], [1.6, 2.2], [2.2, L / 2]] : [[-L / 2, -.12], [.12, L / 2]]) if (z0 !== 1.6 || i < 2) b.geo(new T.BoxGeometry(FB.SR * Math.abs(t1 - t0) / n + .004, .003, z1 - z0), "alu", "FLR", s * FB.SR * Math.sin(t), G.AXIS - FB.SR * Math.cos(t), (z0 + z1) / 2, 0, 0, s * t); } }   // open at the middle joint, notched over the stock tanks
  }
  if (tracks) for (const x of [-G.OUT, -G.IN, G.IN, G.OUT]) b.box(.05, .02, 2 * G.RUN + G.WA, "alu", "FLR", x, FB.TOP - .010, 0);
}
