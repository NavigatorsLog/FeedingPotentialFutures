"""E-553, E-554, E-555: put the coolers, the lock at the habitat door with its two legs, and the warm part of the root store into the walkthrough. Starts from src_before every time. AI safety gate not yet passed; human review required (DR-25)."""
import json, re, shutil, math
W = "/home/claude/e502_walk/"; B = "/home/claude/e553w/"; S = W + "src/"
for f in ("services.json", "spine.js", "services.js", "outside.js", "commons.js", "app.js", "bodies.js"): shutil.copy(B + "src_before/" + f, S + f)
shutil.copy(B + "build_base_before.py", W + "build_base.py"); mm = lambda p: [[int(round(c * 1000)) for c in q] for q in p]
A = json.load(open(B + "sp_5.json")); L = json.load(open(S + "services.json")); E9 = json.load(open("/home/claude/e550w/services_E549.json")); old = {json.dumps(x) for x in json.load(open(S + "services.json"))["sp"]}; base = [x for x in E9["sp"]]; L["sp"] = base      # every line of the corridor without coolers, then the new ones
for t in A["things"]:
    n = t["id"]
    if t["shape"] == "round":
        lp = t.get("loop"); part, col = ("SV-EM", "purple") if lp == "E" else ("SV-CW", "teal" if n.rstrip("h").endswith("R") else "blue") if lp == "H" else ("CD-SP", "orange"); L["sp"].append([n, "pipe", part, col, round((t["d"] / 2 + t["foam"]) * 1000, 1), mm(t["pts"])])
    elif n.startswith("HV"): L["sp"].append([n, "stub", "HV-SP", "steel", [int(round(c * 1000)) for c in t["s"]], mm([t["c"]])]); c = t["c"]; z = c[2] - (.034 if c[2] > 0 else -.034); L["sp"].append([n + "l", "stub", "HV-SP", "yellow", [14, 90, 12], mm([[c[0], c[1] + .02, z]])])
    elif t.get("kind") == "grille": L["sp"].append([n, "stub", "AO-SP", "alu", [int(round(c * 1000)) for c in t["s"]], mm([t["c"]])]); c = t["c"]; [L["sp"].append([f"{n}s{i}", "stub", "AO-SP", "dark", [220, 6, 10], mm([[c[0], c[1] - .016, c[2] - .032 + i * .021]])]) for i in range(4)]
# E-554: from the end wall into the lock and down the leg. Lock inside x -1.65 to -0.05, legs under it
J = -1.375
for e in L["sp"]:
    if e[0] == "WW-SP-01": e[5] = mm([[-1.60, -.005, -.83]]) + e[5][1:]
    if e[0] == "W-SP-01": e[5] = mm([[-1.60, .11, -.205]]) + e[5][1:]
    if e[0] == "CW-SP-01": e[5] = mm([[-.60, J, 1.10], [-.60, J, .75], [-.60, -.205, .75], [-.60, -.205, .40]]) + e[5][1:]
    if e[0] == "CW-SP-02": e[5] = mm([[-.98, J, 1.10], [-.98, J, .75], [-.98, -.205, .75], [-.98, -.205, -.40]]) + e[5][1:]
    if e[0] == "CO2-SP-01": e[5] = mm([[-1.10, J, 1.10], [-1.10, J, .80], [-1.10, .11, .80], [-1.10, .11, .205]]) + e[5][1:]
new = [["A-SP-01x", "duct", "A-SP", "duct", 143.5, mm([[-1.62, 2.719, -.165], [.02, 2.719, -.165]])], ["A-SP-02x", "duct", "A-SP", "duct", 143.5, mm([[-1.62, 2.719, .165], [.02, 2.719, .165]])],
       ["A-SP-03x", "duct", "A-SP", "duct", 50.0, mm([[.02, 2.505, .76], [-1.20, 2.505, .76], [-1.22, 2.36, .98], [-1.22, .02, .98], [-1.22, -.16, .75], [-1.22, J + .30, .75], [-1.22, J + .30, 1.10]])],
]
L["sp"] += new; json.dump(L, open(S + "services.json", "w"), separators=(",", ":"))
IMP = 'import { T, mats, mergeGeometries, Batch, box, cyl, tag, inst, person, shadow, textTex, triTex, plateTex, pipe } from "./kit.js";'
IMO = 'import { T, mats, Batch, box, cyl, tag, inst, shadow, noiseTex, rng, person, textTex } from "./kit.js";'
def edit(fn, *reps):
    s = open(fn).read()
    for a, b in reps: assert s.count(a) == 1, (fn, s.count(a), a[:80]); s = s.replace(a, b)
    open(fn, "w").write(s)
# coolers of the makers' true size
s = open(S + "spine.js").read(); i = s.index("  for (const [x, z, em] of ["); j = s.index("\n", i)
co = [[t["c"][0], t["c"][1], t["c"][2], t["s"][0], 1 if t["hung"] == "standing" else 0, 1 if t["loop"] == "E" else 0] for t in A["things"] if t["id"].startswith("FC-SP") and t["shape"] == "box"]
cool = """  // E-553: twelve coolers of the makers' size, nine lying flat under the vault and three standing on edge (yellow lower edge). Each has a drip pan with a small lifting pump
  for (const [x, y, z, w, up, em] of """ + json.dumps(co).replace(" ", "") + """) { const s = Math.sign(z), h = up ? .43 : .22, d = up ? .22 : .43, f = z - s * d / 2, n = "FC-SP", lin = q => G.AXIS + Math.sqrt(S.LIN ** 2 - q * q), top = y + h / 2; b.box(w, h, d, "white", n, x, y, z).box(w - .10, h * .55, .010, "dark", n, x, y + h * .12, f - s * .005).box(w + .008, .022, d + .008, "steel", n, x, y - h / 2 + .012, z);
    for (const e of [-1, 1]) { const X = x + e * (w / 2 - .14); if (up) { const zb = z + s * d / 2, zw = s * Math.sqrt(S.LIN ** 2 - (y + .10 - G.AXIS) ** 2); b.box(.04, .04, Math.abs(zw - zb) + .012, "alu", n, X, y + .10, (zw + zb) / 2); } else b.box(.03, lin(z) - top + .006, .03, "alu", n, X, (lin(z) + top) / 2, z); }
    if (em) b.box(w - .10, .04, .006, "purple", n, x, y + h * .40, f - s * .003); if (up) b.box(w, .05, .008, "yellow", n, x, y - h / 2 + .025, f - s * .004); }
  habLock(b, fine); g.add(signs([["habitat", -1.617, F + 2.235, 0, Math.PI / 2, .40]]));"""
s = s[:i] + cool + s[j:]
s = s.replace("export function buildSpine() {", """// E-554: the lock at the habitat door, the same on the Moon and on Mars: as wide as the corridor, so that the door can open into it. Seen from inside; its shell and legs are in outside.js
export const HL0 = { X0: -1.65, X1: -.05 };
function habLock(b, f) { const n = "DL-M-01", F = S.FLOOR, A = G.AXIS, x0 = HL0.X0, L = -x0, xm = x0 / 2;
  b.geo(new T.CylinderGeometry(S.LIN, S.LIN, L - .02, PHONE.on ? 20 : 40, 1, true).rotateZ(Math.PI / 2).scale(-1, 1, 1), "cream", n, xm, A, 0);
  b.box(L - .02, .04, 2.36, "dark", n, xm, F - .02, 0).box(.8, .006, .9, "teal", n, -.72, F - .002, -.05).cyl(S.LIN, .03, "cream", n, x0 + .005, A, 0, "x", PHONE.on ? 20 : 40);
  b.box(.05, 2.03, 1.02, "white", n, x0 + .05, F + 1.046, 0).box(.012, 2.13, 1.12, "steel", n, x0 + .027, F + 1.046, 0).box(.012, .26, .26, "glass", n, x0 + .08, F + 1.55, 0).box(.04, .05, .40, "orange", n, x0 + .095, F + 1.02, .12).box(.30, .03, .10, "lamp", n, -.62, F + 2.28, 0);
  // a shut-off valve on each water line, under the floor, before it goes down into the leg
  b.cyl(.085, .13, "steel", "SV-CW", -.38, -.205, .40, "x", 12).cyl(.085, .13, "steel", "SV-CW", -.98, -.205, .10, "z", 12).box(.16, .012, .03, "yellow", "SV-CW", -.38, -.11, .40).box(.03, .012, .16, "yellow", "SV-CW", -.98, -.11, .10).cyl(.022, .05, "steel", "SV-W", -.70, .11, .205, "x", 8);
  // fan and filter for 10 m3 a minute, particle counter
  b.box(.62, .56, .26, "white", n, -1.05, F + 1.52, -1.20).box(.52, .42, .012, "dark", n, -1.05, F + 1.52, -1.066).box(.14, .10, .02, "screen", n, -1.05, F + 1.90, -1.10).box(.03, .03, .16, "alu", n, -1.05, F + 1.90, -1.18);
  // the main power cables: from the board's end, along the wall, through both walls on copper studs, down into the leg
  const e = "SV-E", c = (p, w, h, q) => b.box(w, h, q, "black", e, ...p); c([.90, .66, -1.115], .20, .43, .06); c([.80, .66, -1.18], .06, .43, .16); c([.05, .66, -1.25], 1.55, .43, .06); c([-.85, .43, -1.22], .43, .46, .06); c([-.85, .08, -1.14], .43, .26, .10); for (const x of [.02, -.03]) b.box(.02, .50, .16, "alu", e, x, .66, -1.25);
}
export function buildSpine() {"""); assert s.count(IMP) == 1; s = s.replace(IMP, IMP.replace("{", "{ PHONE,", 1)); open(S + "spine.js", "w").write(s)
edit(S + "app.js", ("SP: [[.1, -.05, 3.9, 1.12]", "SP: [[-1.58, -.92, -.10, .56], [-.5, -.52, .6, .52], [.1, -.05, 3.9, 1.12]"))
# outside: one lock on both worlds, two legs, converter station
s = open(S + "outside.js").read(); a = s.index("if (moon) { b.cyl(1.1, 1.6"); z = s.index('con(-20, -.1, "HAB");', a) + len('con(-20, -.1, "HAB");')
s = s[:a] + """{ const n = "DL-M-01", w = "white"; con(-1.65, -.05, n, w); for (const x of [-1.60, -.85, -.12]) b.geo(new T.TorusGeometry(1.74, .035, PHONE.on ? 4 : 6, 44), "orange", n, x, G.AXIS, 0, Math.PI / 2); con(-20, -1.69, "HAB");   // E-554: as wide as the corridor on both worlds
    const lg = "LEG", J = -1.375, under = z => G.AXIS - Math.sqrt(1.72 ** 2 - z * z); { const y1 = under(.50) + .10; b.box(.90, y1 - GY, .50, "white", lg, -.85, (y1 + GY) / 2, .75).box(1.0, .06, .60, "steel", lg, -.85, GY + .03, .75).box(.86, .62, .02, "alu", lg, -.85, J + .14, 1.005).box(.90, under(1.0) - y1 + .03, .16, "white", lg, -.85, (under(1.0) + .03 + y1) / 2, .92); }
    { const y1 = under(.775) + .06; b.box(.60, y1 - GY, .45, "white", lg, -.85, (y1 + GY) / 2, -1.0).box(.70, .06, .55, "steel", lg, -.85, GY + .03, -1.0).box(.20, .14, .012, "yellow", lg, -.85, GY + 1.3, -1.231).box(.60, under(1.225) - y1 + .02, .27, "white", lg, -.85, (under(1.225) + .02 + y1) / 2, -1.09); }
    b.cyl(.05, .26, "steel", "PSV-DL", -.52, G.AXIS + 1.82, 0, "y", 10).cyl(.11, .14, "orange", "PSV-DL", -.52, G.AXIS + 2.0, 0, "y", 12);   // its own relief (D-422, D-620)
    // valves and joints at the foot, 1.2 to 1.5 m above the ground; from there the lines go to the habitat (by others)
    for (const [x, y, r, m] of [[-.60, J, .051, "blue"], [-.98, J, .051, "teal"], [-1.22, J + .30, .05, "duct"]]) { b.cyl(r + .03, .10, "steel", lg, x, y, 1.09, "z", PHONE.on ? 10 : 18).box(.03, .20, .03, "yellow", lg, x + r + .03, y + .06, 1.09); const g1 = GY + r + .06, Z = 1.55 + (x + 1.22) * .55; b.pipe([[x, y, 1.13], [x, y, Z], [x, g1, Z], [-20, g1, Z]], r + .035, m === "duct" ? "duct" : m, "LINE-HAB", .22); }
    b.cyl(.022, .10, "steel", lg, -1.10, J, 1.07, "z", 8).box(.02, .10, .02, "yellow", lg, -1.10, J + .05, 1.09);
    // converter station: power from the reactors comes in at 3,000 V and leaves at 160 V
    const px = -4.4, pz = -4.4; b.box(.25, .24, 1.3, "dark", "PCS", px - .8, GY + .08, pz).box(.25, .24, 1.3, "dark", "PCS", px + .8, GY + .08, pz).box(2.2, 1.7, 1.4, "white", "PCS", px, GY + 1.0, pz).box(2.3, .06, 1.5, "alu", "PCS", px, GY + 1.88, pz); for (let i = 0; i < 4; i++) b.box(.44, 1.3, .02, "cream", "PCS", px - .81 + i * .54, GY + 1.0, pz + .71).box(.12, .06, .02, "amber_led", "PCS", px - .81 + i * .54, GY + 1.55, pz + .725);
    b.pipe([[px + .9, GY + .10, pz + .72], [px + .9, GY + .10, pz + 1.2], [-.85, GY + .10, -1.75], [-.85, GY + .10, -1.22]], .10, "dark", "SV-E", .3); }""" + s[z:]
s = s.replace("P.push(new T.Vector3(-3.2 - i * .5, GY + (moon ? .06 : -.05), -9.5), new T.Vector3(-1.4 - i * .5, GY + (moon ? .06 : -.05), -4.6), new T.Vector3(1.55 - i * .42, GY + (moon ? .06 : -.05), -1.75));", "P.push(new T.Vector3(-3.9 - i * .45, GY + (moon ? .06 : -.05), -9.5), new T.Vector3(-3.65 - i * .5, GY + (moon ? .06 : -.05), -6.2), new T.Vector3(-3.65 - i * .5, GY + (moon ? .06 : .10), -5.02));"); assert "* .5, GY + (moon ? .06 : .10), -5.02)" in s; assert s.count(IMO) == 1; s = s.replace(IMO, IMO.replace("{", "{ PHONE,", 1)); open(S + "outside.js", "w").write(s)
edit(S + "bodies.js", ("hole = near ? (moon ? 1.09 : 1.71) : 1.26", "hole = near ? 1.71 : 1.26"))
# root store: a warm part at the top for new sweet potatoes (E-555)
s = open(S + "commons.js").read(); i = s.index('    { const z = -2.775') if '    { const z = -2.775' in s else s.index('  { const z = -2.775'); j = s.index("\n", i)
s = s[:i] + """  { const z = -2.775, x = 3.015, f = 2.59, n = "RS-C1"; b.box(.85, 1.88, .75, "steel", n, x, .95, z);   // E-555: cool part below, warm part on top, each with its own door
    b.box(.02, 1.17, .68, "white", n, f - .006, .70, z).box(.02, .50, .68, "white", n, f - .006, 1.57, z).box(.03, .36, .03, "dark", n, f - .035, .98, z - .28).box(.03, .24, .03, "dark", n, f - .035, 1.56, z - .28).box(.012, .08, .16, "screen", n, f - .018, 1.18, z + .08).box(.012, .08, .16, "screen", n, f - .018, 1.74, z + .08).box(.012, .03, .03, "green_led", n, f - .018, 1.18, z + .22).box(.012, .03, .03, "amber_led", n, f - .018, 1.74, z + .22); for (const o of [-.17, .17]) b.box(.012, .22, .28, "orange", n, f - .018, .42, z + o); b.box(.012, .16, .40, "orange", n, f - .018, 1.50, z + .05); b.solid(n, x, .95, z, .85, 1.9, .75, "zone"); }""" + s[j:]; open(S + "commons.js", "w").write(s)
# words
s = open(W + "build_base.py").read()
def line(start, new):
    global s
    i = s.index(start); j = s.index("\n", i); s = s[:i] + new + s[j:]
line('part("FC-SP"', '''part("FC-SP", "Corridor coolers", "Twelve small fans with a cold coil. Eight run on the habitat's cooling water. The four with a purple stripe run on the emergency loop and take over if that water stops. Water from the air drips off the cold coil into a pan, and a small pump lifts it into a drain.", CH, ["D-420", "D-206", "E-553"], [wo("On the habitat loop, by piece of the corridor", "4, 2, 2", "", "E-553"), wo("On the emergency loop", "2, 1, 1", "", "E-553"), wo("Water that comes in through the doors", 2.9, "L a day", "E-553"), wo("Lower edge above the floor, lying and standing", "2.03 and 1.71", "m", "E-553")], "HOLD 137")
part("CD-SP", "Drains of the coolers", "They take the drip water to the waste water pipe, and from there the habitat makes it clean again. One line under the floor serves all twelve.", CH, ["D-420", "E-553"], [wo("Pipe", 12.7, "mm", "E-553")])
part("AO-SP", "Air openings", "One slot in the duct lets fresh air into each piece of the corridor, another takes it back. Until now no sheet gave the corridor any air of its own.", CH, ["D-420", "E-553"], [wo("Air for two people at work, each piece", 48, "m3/h", "E-553")])''')
line('part("DL-M-01"', '''part("DL-M-01", "Lock at the habitat door", "The same on the Moon and on Mars. Its air is cleaned of dust before the inner door opens. It is as wide as the corridor, because the door opens into it.", CH, ["D-406", "D-421", "E-554"], [wo("Length and width inside", "1.6 and 3.24", "m", "E-554"), wo("Room the open door needs, from the middle", 1.26, "m", "E-554"), wo("Air through the filter", 10, "m3 a minute", "E-554")], "HOLD 113")
part("PSV-DL", "Relief valve of the lock", "Lets air out if the pressure in the lock rises too far. Every vessel of the base has its own.", CH, ["D-422", "D-620"], [wo("Opens at", 73.0, "kPa", "D-620")])
part("LEG", "Service legs", "What cannot go through the docking joint goes down here: cooling water, carbon dioxide and used air on one side, power on the other. Valves and joints are at the foot, where someone in a suit can reach them.", CH, ["D-421", "E-554"], [wo("Joints above the ground", "1.2 to 1.5", "m", "E-554"), wo("Insulation on the water pipes, Mars and Moon", "50 and 125", "mm", "E-554")], "HOLD 203")
part("LINE-HAB", "Lines to the habitat", "Cooling water there and back, and used air from the commons. The habitat's builders choose the way.", BY, ["D-421", "D-100"], [wo("Heat they carry away, at most", 345, "kW", "E-539")], "HOLD 203")
part("PCS", "Converter station", "Turns the reactors' 3,000 volts into the 160 volts the base uses. The box is a stand-in; its place is new.", CH, ["D-204", "E-554"], [wo("Heat it gives off at full load", 17.1, "kW", "D-204"), si("Box drawn", "2.2 by 1.7 by 1.4", "m", "")], "HOLD 109")''')
line('part("RS-C1"', '''part("RS-C1", "Root store", "Cool below, warm on top. New sweet potatoes heal in the warm part for a week, then join the potatoes in the dark, damp cool part. Thermometers call out if either part gets too cold or too warm.", ON, ["D-513", "D-515", "E-523", "E-555"], [ch("Box", "0.75 by 0.85 by 1.9", "m"), wo("Cool part", 14, "C", "E-523"), wo("Warm part", "27 to 29.4", "C", "E-555"), wo("Holds", 14, "days of roots", "E-523")], "HOLD 189")''')
open(W + "build_base.py", "w").write(s); print("coolers", len(co), "lines in the corridor", len(L["sp"]))
