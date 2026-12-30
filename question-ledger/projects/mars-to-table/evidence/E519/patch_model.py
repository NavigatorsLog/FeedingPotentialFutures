import re
P='/home/claude/e502_walk/src/'; s=open(P+'room.js',encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(a[:90],s.count(a)); s=s.replace(a,b)
r('ROWS: [-2.9375, -1.3625, -.7875, .7875, 1.3625, 2.9375], RW: .575 };','ROWS: [-2.985, -1.4225, -.7875, .7875, 1.4225, 2.985], RW: .55, POST: .06, IN: 1.105, OUT: 3.30, LANE: 2.21 };   // E-519: posts at the back only; the inner pair shares its posts (IN), the outer rows stand by the wall (OUT)')
i=s.index('  // one stretch of two-level racking; turned'); j=s.index('  add(posts, M.steel, "RK-Gn");')
new='''  // E-519: one stretch of two-level racking. Trays stand on arms from posts at the back, so nothing is in front of them. back = which side the posts are on
  const PH = G.POST / 2, TOP = G.H - .012, zs = (len, n) => [...Array(n + 1).keys()].map(i => (i / n - .5) * (len - G.POST));
  const rackRun = (nm, c, zc, len, n, turned, back, post = true) => { const w = G.RW, pb = back * (w / 2 + .010 + PH), Q = (dx, y, dz, a, h, d, l) => turned ? P(c + dz, y, zc + dx, d, h, a, l) : P(c + dx, y, zc + dz, a, h, d, l), dep = w + .010 + G.POST, sh = back * (dep - w) / 2;
    turned ? b.solid(nm, c, G.H / 2, zc + sh, len, G.H, dep) : b.solid(nm, c + sh, G.H / 2, zc, dep, G.H, len);
    for (const dz of zs(len, n)) { if (post) Q(pb, G.H / 2 - .005, dz, G.POST, G.H - .01, G.POST, posts); for (const y of [TRAY_Y[0] - .1625, TRAY_Y[1] - .1625]) Q(back * .02, y, dz, w - .04 + .02, .04, .04, posts); Q(back * .02, TOP - .013, dz, w - .04 + .02, .026, .04, posts); for (const o of [-.14, .14]) Q(o, 1.1485, dz, .02, .073, .02, posts); }
    for (const k of [0, 1]) { Q(0, TRAY_Y[k] - .125, 0, w - .014, .035, len, shelf); k ? Q(0, LED_Y[k] + .015, 0, w - .05, .010, len - .06, ledFix) : Q(0, LED_Y[k] + .035, 0, w - .05, .05, len - .06, ledFix); for (const o of [-.17, 0, .17]) Q(o, LED_Y[k] + .006, 0, .07, .012, len - .14, leds); Q(0, (TRAY_Y[k] + LED_Y[k]) / 2 + .03, 0, w - .04, LED_Y[k] - TRAY_Y[k] - .02, len - .08, glow); }
    Q(0, TOP + .006, 0, w - .014, .012, len, shelf); };
  const bk = x => Math.abs(x) > 2 || Math.abs(x) < 1 ? Math.sign(x) : -Math.sign(x);   // posts toward the wall, or toward the middle of the inner pair
  for (const x of G.ROWS) for (const s of [-1, 1]) runs(name, x, s).forEach(([a, c], w) => rackRun("RK " + x + (s > 0 ? "far" : "near") + (w || ""), x, s * (HW + BAY * (a + c) / 2), BAY * (c - a), Math.max(1, Math.round((c - a) / 2)), false, bk(x), Math.abs(x) > 2));
  for (const e of [-1, 1]) rackRun("RKF " + e, e * (1.4 + BAY), FAR.z, 2 * BAY, 2, true, 1);   // E-482: four bays at the far end
  // the inner pair's posts run up through the upper tier; ties go over the side lanes, above 2.2 m, to the wall, and up to the frames
  for (const s of [-1, 1]) P(0, TOP - .013, s * (HW + G.POST / 2), 1.07, .022, .03, posts);   // across the middle lane at each side of the work area: carries the light curtain\n  const crown = G.AXIS + Math.sqrt(G.LINER ** 2 - (G.IN + .02) ** 2), wall = Math.sqrt(G.LINER ** 2 - (TOP - .013 - G.AXIS) ** 2);
  for (const e of [-1, 1]) for (const s of [-1, 1]) { const zc = s * (HW + G.RUN / 2); for (const dz of zs(G.RUN, 4)) { P(e * G.IN, G.TT / 2, zc + dz, G.POST, G.TT - .01, G.POST, posts); P(e * G.IN, (G.TT + crown) / 2 - .003, zc + dz, .03, crown - G.TT + .02, .03, posts); P(e * (1.68 + 2.735) / 2, TOP - .013, zc + dz, 2.735 - 1.68, .022, .03, posts);
    const i = Math.round((zc + dz - s * HW) / BAY * s), out = !gone(name, e * 2.985, s, Math.min(7, Math.max(0, i))) || !gone(name, e * 2.985, s, Math.max(0, i - 1)); out ? P(e * (3.32 + wall) / 2, TOP - .013, zc + dz, wall - 3.32, .022, .03, posts) : P(e * (2.70 + wall) / 2, TOP - .013, zc + dz, wall - 2.70, .022, .03, posts); } }
  for (const x of G.ROWS.slice(1, 5)) for (const s of [-1, 1]) {
    const zc = s * (HW + G.RUN / 2), h = G.TT - G.TB, k = bk(x); b.solid("RKU " + x + (s > 0 ? "far" : "near"), x, G.TB + h / 2, zc, G.RW, h, G.RUN);
    for (const dz of zs(G.RUN, 4)) { P(x + k * .02, G.TB - .06, zc + dz, G.RW - .02, .04, .04, posts); P(x + k * .02, TIER_LED + .08, zc + dz, G.RW - .02, .04, .04, posts); }
    P(x, G.TB - .02, zc, G.RW - .014, .04, G.RUN, shelfT); P(x, TIER_LED + .035, zc, G.RW - .05, .05, G.RUN - .06, ledFix); for (const o of [-.17, 0, .17]) P(x + o, TIER_LED + .006, zc, .07, .012, G.RUN - .14, leds); P(x, (TIER_Y + TIER_LED) / 2 + .03, zc, G.RW - .04, TIER_LED - TIER_Y - .02, G.RUN - .08, glow);
  }
'''
h=[l for l in s[i:j].split('\n') if ' add = (l, m, id' in l]; assert len(h)==1; s=s[:i]+new+h[0]+'\n'+s[j:]
# lifts: a mast between each two, a platform as long as the tray; only the one in use is down, the rest wait above the robot
i=s.index('  // ---- tray lifts and handoff shelves'); j=s.index('  // ---- stations of the harvest cell')
s=s[:i]+'''  // ---- tray lifts and handoff shelves (E-519): one mast between two lifts, platforms as long as the tray. The one in use is down; the others wait above the robot
  const LZ = HW - .010 - .305, DOWN = .7875, PARK = 2.835;
  for (const e of [-1, 1]) for (const s of [-1, 1]) { const zm = s * (HW - .075); b.box(.04, 2.99, .12, "alu", "TEL-Gn", e * G.IN, 1.505, zm).box(.10, .02, .18, "dark", "TEL-Gn", e * G.IN, .010, zm).box(.05, .08, .13, "dark", "TEL-Gn", e * G.IN, 3.04, zm);
    for (const x of [.7875, 1.4225]) { const down = e > 0 && s < 0 && x === DOWN, y = down ? .90 : PARK, t = Math.sign(G.IN - x), xc = e * x; b.box(.55, .03, .61, "steel", "TEL-Gn", xc, y, s * LZ).box(.022, .20, .10, "dark", "TEL-Gn", e * (G.IN - t * .031), y - .125, zm).box(.50, .014, .01, "yellow", "TEL-Gn", xc, y - .005, s * (LZ - .3101)); for (const q of [-.15, .15]) b.box(.52, .03, .03, "dark", "TEL-Gn", xc + e * t * .005, y - .030, s * LZ + q); b.solid("TEL " + xc + s, xc, y - .02, s * LZ, .55, .08, .61); }
    b.solid("TEL mast " + e + s, e * G.IN, 1.5, zm, .04, 3.0, .12); }
  for (const e of [-1, 1]) { const x = e * 2.985, z = LZ; b.box(.55, .03, .61, "steel", "HS-Gn", x, .885, z); for (const i of [-1, 1]) for (const j of [-1, 1]) b.box(.03, .87, .03, "steel", "HS-Gn", x + i * .25, .435, z + j * .28); b.solid("HS " + e, x, .45, z, .55, .92, .61); }
'''+s[j:]
# stations: same sizes, new places (fit_E519_A1.py); the drum lies across the room, the seeding bar stands at the side so the arm can pass
r('st("WSH-Gn", -1.475, -1.0, -.775, -.3, .95)','st("WSH-Gn", -1.455, -.712, -.755, -.012, .95)')
i=s.index('  { const [x, z, w, d] = st("RSD-Gn"'); j=s.index('  { const [x, z, w, d] = st("TSD-Gn"'); k=s.index('  { const [x, z, w, d] = st("PCK-Gn"')
s=s[:i]+'''  { const [x, z, w, d] = st("RSD-Gn", -1.455, .012, -.755, .712, 1.35), bx = x + w / 2 - .024; b.box(w, .8, d, "white", "RSD-Gn", x, .4, z).box(w - .06, .02, d - .06, "steel", "RSD-Gn", x, .81, z).box(.035, .52, .035, "alu", "RSD-Gn", bx, 1.07, z - d / 2 + .03).box(.035, .52, .035, "alu", "RSD-Gn", bx, 1.07, z + d / 2 - .03).box(.046, .07, d, "green", "RSD-Gn", bx, 1.31, z); for (let i = 0; i < 6; i++) b.cyl(.008, .14, "steel", "RSD-Gn", bx - .021, 1.21, z - .22 + i * .088, "y", 8, .014); }
  { const [x, z, w, d] = st("TSD-Gn", .505, -.712, 1.705, .088, 1.25); b.box(w, .5, d, "white", "TSD-Gn", x, .25, z).box(w - .3, .72, .05, "alu", "TSD-Gn", x, .86, z - d / 2 + .03).box(w - .3, .72, .05, "alu", "TSD-Gn", x, .86, z + d / 2 - .03).box(.22, .22, .10, "dark", "TSD-Gn", x - .42, .85, z + d / 2 - .06); const dr = R.userData.drum = drum(M), turn = new T.Group(); turn.rotation.y = Math.PI / 2; turn.position.set(x, .87, z); turn.add(dr); R.add(tag(turn, "TSD-Gn")); for (const e of [-1, 1]) b.box(.03, .05, d - .06, "alu", "TSD-Gn", x + e * .42, .87, z); }
'''+s[k:]
r('st("PCK-Gn", .775, .35, 1.375, .95, 1.75)','st("PCK-Gn", .805, .112, 1.405, .712, 1.75)')
r('st("CUT-Gn", -3.35, -1.0, -2.75, 0, .93)','st("CUT-Gn", -3.34, -1.3, -2.74, -.3, .93)'); r('st("BIN-Gn", -3.35, .35, -2.75, 1.0, .9)','st("BIN-Gn", -3.34, 0, -2.74, .65, .9)')
r('st("BIN-R-Gn", 2.8, .4, 3.3, .95, .85)','st("BIN-R-Gn", 2.79, .05, 3.29, .60, .85)'); r('st("BNC-Gn", 2.75, -1.0, 3.35, .15, .95)','st("BNC-Gn", 2.74, -1.3, 3.34, -.15, .95)')
i=s.index('  for (const s of [-1, 1]) for (const x of [-2.15, 0, 2.15])'); j=s.index('\n',i)
s=s[:i]+'''  for (const s of [-1, 1]) for (const x of [-G.LANE, 0, G.LANE]) b.box(.98, .05, .05, "yellow", "LC-HV-Gn", x, 2.191, s * (HW + .03)).box(.92, .012, .012, "amber_led", "LC-HV-Gn", x, 2.162, s * (HW + .03)).box(.96, .006, .05, "yellow", "LC-HV-Gn", x, .0035, s * (HW + .03));   // E-519: looks down from above the lane, so no post stands in it'''+s[j:]
r('export const G = {','export const G = {'); open(P+'room.js','w',encoding='utf-8').write(s)
f=open(P+'floor.js',encoding='utf-8').read(); a='for (const x of G.ROWS) for (const s of [-1, 1]) b.box(.03, .02, 2 * G.RUN + G.WA, "alu", "FLR", x + s * G.RW / 2, FB.TOP - .010, 0);'; assert f.count(a)==1
f=f.replace(a,'for (const x of [-G.OUT, -G.IN, G.IN, G.OUT]) b.box(.05, .02, 2 * G.RUN + G.WA, "alu", "FLR", x, FB.TOP - .010, 0);'); open(P+'floor.js','w',encoding='utf-8').write(f)
p=open(P+'app.js',encoding='utf-8').read(); a='const STN = { G1: [-1.075, .65, .75], G2: [-1.075, -.4, 1.42], G3: [-1.075, -.4, 1.42], G4: [3.02, -.5, 1.14] };'; assert p.count(a)==1
p=p.replace(a,'const STN = { G1: [-1.105, .412, .75], G2: [-1.105, -.312, 1.42], G3: [-1.105, -.312, 1.42], G4: [3.04, -.80, 1.14] };')
a='A = [.7875, -1.054, .99], W = [1.125, -.65, .97], S2 = [1.125, .65, .895]'; assert p.count(a)==1; p=p.replace(a,'A = [.7875, -1.0515, .99], W = [1.105, -.362, .97], S2 = [1.105, .362, .895]')
p=p.replace('Math.abs(w[1] + .4) < .01','Math.abs(w[1] + .312) < .01'); open(P+'app.js','w',encoding='utf-8').write(p)
