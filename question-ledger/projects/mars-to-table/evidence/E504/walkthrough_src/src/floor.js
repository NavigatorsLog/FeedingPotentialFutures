// what holds the floor up (E-503, D-803): a beam at every ring frame, each on two posts; tracks under the racks' feet
export const FB = { H: .12, B: .05, TF: .003, TW: .0015, TOP: -.03, PX: 1.075, PS: .06, RC: 3.70 };
export const beamZ = L => { const o = []; for (let z = .5; z < L / 2; z += 1) o.push(z, -z); return o; };   // at the ring frames, clear of the middle joint
export function floorFrame(b, L, G, tracks = true) {   // b: the room's batch, one material, one draw
  const zs = beamZ(L), w = 2 * Math.sqrt(FB.RC ** 2 - (G.AXIS - FB.TOP + FB.H) ** 2), y1 = G.AXIS - Math.sqrt(FB.RC ** 2 - FB.PX ** 2);
  for (const z of zs) {
    const e = tracks && (Math.abs(z) === 1.5 || Math.abs(z) === 6.5) ? { TF: .005 } : FB, y0 = FB.TOP - FB.H, h = y0 - y1;   // heavier under the ends of the rack runs, where the racks lean at launch (E-503 A3)
    b.box(w, e.TF, FB.B, "alu", "FLR", 0, FB.TOP - e.TF / 2, z).box(w, e.TF, FB.B, "alu", "FLR", 0, y0 + e.TF / 2, z).box(w, FB.H - 2 * e.TF, FB.TW, "alu", "FLR", 0, FB.TOP - FB.H / 2, z); b.solid("FLR beam", 0, FB.TOP - FB.H / 2, z, w, FB.H, FB.B, "floor");
    for (const s of [-1, 1]) { b.box(FB.PS, h, FB.PS, "alu", "FLR", s * FB.PX, y0 - h / 2, z).box(.16, .012, .16, "alu", "FLR", s * FB.PX, y1 + .03, z); b.solid("FLR post", s * FB.PX, y0 - h / 2 + .04, z, FB.PS, h - .08, FB.PS, "floor"); }
  }
  if (tracks) for (const x of G.ROWS) for (const s of [-1, 1]) b.box(.03, .03, 2 * G.RUN + G.WA, "alu", "FLR", x + s * G.RW / 2, FB.TOP - .015, 0);
}
