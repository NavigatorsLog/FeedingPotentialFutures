# ---------------- D-418 (E-547): safe openings, signs, the robot's area, lights that lead out ----------------
from matplotlib.patches import Circle, Rectangle, Polygon, FancyArrowPatch
_i47 = json.load(open("../E547/inputs_E547.json")); _r47 = json.load(open("../E547/results_E547.json")); _g47 = json.load(open("../E547/results_guide.json")); _s47 = json.load(open("../E547/results_signs.json")); _L47 = json.load(open("../E565/lamps_E565.json")); _w47 = json.load(open("../E547/ways.json")); _m47 = json.load(open("../E547/mass_E547.json")); _e47 = ["E-547"]
sh = S("D-418"); sh.scale = "As noted"; head(sh, "Lights that lead to good air when the power fails, the cellar opening, the robot's area and every safety sign (E-547). Dimensions in m.")
_GRN, _AMB, _YEL = "#1e8449", "#d68910", "#f4d03f"; _A = sh.ax
# 1 the ways and the lamps
_k = 1 / 5.0; _PX = lambda x: 0.95 + (x + 1.2) * _k; _PY = lambda z: 5.36 - z * _k; _N = _w47["N"]
sh.t(0.45, 9.90, "1  Ways, lamps and breathing sets, seen from above (1 in = 5 m)", size=8, weight="bold", role="ref")
for _n, _x, _z, _l in (("C1", 4.35, -10.08, 6.335), ("G1", 4.35, 10.58, 6.833), ("G2", 13.05, -10.58, 6.833), ("G3", 13.05, 10.58, 6.833), ("G4", 21.75, -10.58, 6.833)):
    _th = [i * math.pi / 24 for i in range(25)]; _sg = [(_x + 3.85 * math.cos(t), _z + _l + 1.925 * math.sin(t)) for t in _th] + [(_x - 3.85 * math.cos(t), _z - _l - 1.925 * math.sin(t)) for t in _th]
    _A.add_patch(Polygon([(_PX(a), _PY(b)) for a, b in _sg], closed=True, fc="#fbfcfc", ec="k", lw=1.1, zorder=1)); sh.t(_PX(_x) + (.33 if _n != "G4" else .33), _PY(_z + (3.4 if _z < 0 else -3.4)), _n, size=8, weight="bold", ha="center", role="ref")
_A.add_patch(Rectangle((_PX(0), _PY(1.72)), 26.1 * _k, 3.44 * _k, fc="#fbfcfc", ec="k", lw=1.1, zorder=1)); _A.add_patch(Rectangle((_PX(26.6), _PY(1.36)), 2.7 * _k, 2.72 * _k, fc="#eaf2f8", ec="k", lw=1.0, zorder=1)); _A.add_patch(Rectangle((_PX(29.3), _PY(.9)), 1.8 * _k, 1.8 * _k, fc="none", ec="k", lw=.6, zorder=1))
_A.add_patch(Rectangle((_PX(-1.9), _PY(1.0)), 1.9 * _k, 2.0 * _k, fc="none", ec="k", lw=.8, ls=(0, (4, 3)), zorder=1)); sh.t(_PX(-1.95), _PY(-2.2), "to the\nhabitat", size=6, ha="left", va="center", role="ref"); sh.t(_PX(27.95), _PY(-2.6), "surface lock\n(D-419)", size=6, ha="center", va="center", role="ref")
for _x, _z in ((8.7, -15.58), (17.4, -16.58), (8.7, 16.58)): _A.add_patch(Rectangle((_PX(_x - .56), _PY(_z + .45)), 1.12 * _k, .9 * _k, fc="#ffffff", ec="k", lw=.7, zorder=2))
for _x, _z, _s in ((8.7, -18.4, "XO-01"), (17.4, -19.3, "XO-02"), (8.7, 19.3, "XO-03")): sh.t(_PX(_x), _PY(_z), _s, size=6, ha="center", va="center", role="ref")
_dead = set()
for _a, _b, _d in _w47["E"]:
    if _N[_a]["space"] == "CEL" or _N[_b]["space"] == "CEL": continue
    _A.plot([_PX(_N[_a]["p"][0]), _PX(_N[_b]["p"][0])], [_PY(_N[_a]["p"][1]), _PY(_N[_b]["p"][1])], color=_GRN, lw=1.3, zorder=3, solid_capstyle="round")
for _l in _L47["lamps"]:
    if _l[0] != "CEL": _A.add_patch(Circle((_PX(_l[1]), _PY(_l[3])), .042, fc="#ffffff", ec="k", lw=.7, zorder=5))
for _x in (27.35, 28.75): _A.add_patch(Circle((_PX(_x), _PY(.35)), .042, fc="#ffffff", ec="k", lw=.7, zorder=5))
for _x, _z in ((6.2, -3.2), (6.5, 4.3), (15.2, -4.3), (15.2, 4.3), (23.9, -4.3), (7.95, -1.05), (9.15, 1.05), (18.0, 1.05), (28.1, 1.0), (4.4, -3.6)): _A.add_patch(Polygon([(_PX(_x) - .05, _PY(_z) - .045), (_PX(_x) + .05, _PY(_z) - .045), (_PX(_x), _PY(_z) + .05)], closed=True, fc="#148f8f", ec="k", lw=.5, zorder=6))
_kx, _ky = 5.15, 3.42; _A.plot([_kx, _kx + .3], [_ky, _ky], color=_GRN, lw=1.6); sh.t(_kx + .38, _ky, "arrows in the floor", size=6, va="center", role="ref"); _A.add_patch(Circle((_kx + .15, _ky - .17), .042, fc="#ffffff", ec="k", lw=.7)); sh.t(_kx + .38, _ky - .17, f"lamp with its own battery ({_L47['total']})", size=6, va="center", role="ref", src=["E-547", "E-565"])
_A.add_patch(Polygon([(_kx + .10, _ky - .385), (_kx + .20, _ky - .385), (_kx + .15, _ky - .29)], closed=True, fc="#148f8f", ec="k", lw=.5)); sh.t(_kx + .38, _ky - .34, "breathing sets", size=6, va="center", role="ref"); sh.t(_kx, _ky - .53, "Under C1 the cellar has 7 lamps\nand two breathing sets at stair A.", size=6, va="top", role="ref", src=_e47)
# 2 the cellar opening
_k2 = 1 / .62; _QX = lambda u: 8.05 + u * _k2; _QY = lambda h: 7.42 + h * _k2
sh.t(7.55, 9.90, "2  Stair A to the cellar, from the side (1 in = 0.62 m)", size=8, weight="bold", role="ref")
_A.add_patch(Rectangle((_QX(-.30), _QY(-.12)), .28 * _k2, .12 * _k2, fc="#c5ccd1", ec="k", lw=.7)); _A.add_patch(Rectangle((_QX(.96), _QY(-.12)), .95 * _k2, .12 * _k2, fc="#c5ccd1", ec="k", lw=.7)); sh.t(_QX(.46), _QY(-.10), "opening", size=6, ha="center", va="center", role="ref")
_t = math.radians(80); _cv = [(0.0, 0.0), (-.935 * math.cos(_t), .935 * math.sin(_t))]; _nx = (.030 * math.sin(_t), .030 * math.cos(_t))
_A.add_patch(Polygon([(_QX(a), _QY(b)) for a, b in ((0, 0), _cv[1], (_cv[1][0] - _nx[0], _cv[1][1] - _nx[1]), (-_nx[0], -_nx[1]))], closed=True, fc="#dfe5e9", ec="k", lw=.9, zorder=4))
_A.add_patch(Rectangle((_QX(-.30), _QY(0)), .05 * _k2, .95 * _k2, fc="#8d949a", ec="k", lw=.7, zorder=3)); _A.add_patch(Rectangle((_QX(-.26), _QY(.885)), .11 * _k2, .035 * _k2, fc="#c0392b", ec="k", lw=.6, zorder=5))
for _q in (.24, .36): _A.plot([_QX(-.25), _QX(-_q * math.cos(_t) - .02)], [_QY(_q - .14), _QY(_q * math.sin(_t))], color="#1f6fb2", lw=2.0, zorder=4)
_A.plot([_QX(1.02)] * 2, [_QY(0), _QY(1.07)], color="#b7950b", lw=2.2, zorder=4); _A.plot([_QX(1.02), _QX(1.66), _QX(1.66), _QX(1.02)], [_QY(1.07), _QY(1.07), _QY(.12), _QY(.12)], color="#b7950b", lw=1.6, zorder=4); _A.plot([_QX(1.02), _QX(1.66)], [_QY(.55)] * 2, color="#b7950b", lw=1.0, zorder=4); sh.t(_QX(1.34), _QY(.80), "OPEN\nSTAIR", size=6, ha="center", va="center", role="ref")
_ld47 = lambda x, y, tx, ty, s, ha="left": (_A.plot([_QX(x), _QX(tx)], [_QY(y), _QY(ty)], color="#555555", lw=.55, zorder=7), sh.t(_QX(tx) + (.03 if ha == "left" else -.03), _QY(ty), s, size=6, ha=ha, va="center", role="ref", src=_e47))
_ld47(-.20, .90, .10, 1.22, "steel hook holds the cover;\na magnet only holds the hook"); _ld47(-.28, .20, .22, .42, "two dampers, each\nenough alone"); _ld47(1.40, 1.07, 1.30, 1.36, "gate 1.07 high, shuts itself,\nswings away from the hole", "left"); sh.t(_QX(-.10), _QY(-.32), "The hoist parks beside the opening with its hook up. In smoke the magnet lets go and the cover sinks in 3 to 10 s.", size=6, role="ref", src=_e47)
# 3 the robot's area
_k3 = 1 / 2.35; _RX = lambda w: 14.65 + w * _k3; _RY = lambda u: 8.33 + u * _k3
sh.t(12.55, 9.90, "3  The harvest robot's area (1 in = 2.35 m)", size=8, weight="bold", role="ref")
_A.add_patch(Rectangle((_RX(-1.3665), _RY(-3.2)), 2.733 * _k3, 6.4 * _k3, fc="#fdebd0", ec="k", lw=1.0, zorder=2)); sh.t(_RX(0), _RY(1.1), "robot, lifts,\ndrum, tables", size=6, ha="center", va="center", role="ref", zorder=9)
for _u in (-1.42, -.785, .785, 1.42): 
    for _s in (-1, 1): _A.add_patch(Rectangle((_RX(1.3665 if _s > 0 else -4.12), _RY(_u - .30 if abs(_u) > 1 else _u - .30)), 2.75 * _k3, .58 * _k3, fc="#e9f7ef", ec="#1e8449", lw=.4, zorder=1))
for _u in (-2.985, 2.985):
    for _s in (-1, 1): _A.add_patch(Rectangle((_RX(1.3665 if _s > 0 else -4.12), _RY(_u - .28)), 2.75 * _k3, .56 * _k3, fc="#e9f7ef", ec="#1e8449", lw=.4, zorder=1))
for _u in (-2.21, 0, 2.21):
    for _s in (-1, 1): _A.add_patch(Rectangle((_RX(_s * 3.5665 - .075), _RY(_u - .49)), .15 * _k3, .98 * _k3, fc=_YEL, ec="k", lw=.6, hatch="////", zorder=6)); _A.add_patch(Circle((_RX(_s * 3.5665), _RY(_u + .40)), .035, fc="#e67e22", ec="k", lw=.5, zorder=7))
_A.annotate("", xy=(_RX(1.3665), _RY(0)), xytext=(_RX(3.5665), _RY(0)), arrowprops=dict(arrowstyle="<->", lw=.8, color="k"), zorder=8); sh.t(_RX(2.45), _RY(.10), "2.2", size=7, ha="center", role="label", src=_e47, zorder=9, bbox=dict(fc="white", ec="none", pad=.5)); sh.t(_RX(-2.45), _RY(0), "lane", size=6, ha="center", va="center", role="ref"); sh.t(_RX(0), _RY(-3.60), "Striped line, sign and lamp in each lane. Amber: the robot works. Red: it has stopped for somebody.", size=6, ha="center", role="ref", src=_e47)
# 4 the signs
_cnt = {}
for _q in _s47["moon"]["signs"]: _cnt.setdefault(_q["sign"], []).append(_q)
_S4 = [("robot", "ROBOT WORKS HERE", "yellow", "over each striped line"), ("lift", "TRAY LIFTS MOVE HERE", "yellow", "at the work area"), ("stop", "EMERGENCY STOP", "yellow", "over the stop buttons"), ("hole", "OPEN STAIR", "yellow", "on the gate of stair A"), ("below", "THIS COVER OPENS FROM BELOW", "yellow", "on and over the cover of stair B"), ("volt", "LIVE PANEL", "yellow", "power boards and panels"), ("hot", "HOT SURFACES", "yellow", "galley hood"), ("mill", "MOVING PARTS, DUST", "yellow", "mill, thresher"), ("oxygen", "OXYGEN-RICH AIR", "yellow", "way in from the habitat"), ("vacuum", "NO AIR OUTSIDE", "yellow", "both doors of the lock"), ("head", "MIND YOUR HEAD", "yellow", "escape doors, cellar"), ("hands", "BOTH HANDS ON THE RAILS", "blue", "top of stair A"), ("mask", "BREATHING SETS", "green", "at every set"), ("out", "WAY OUT", "green", "over the room doors"), ("habitat", "HABITAT", "green", "corridor, lock"), ("surface", "SURFACE LOCK", "green", "corridor, outside"), ("keep", "KEEP CLEAR", "green", "floor at the escape doors"), ("fire", "FIRE EXTINGUISHER", "red", "growth rooms")]
_rows4 = [(a, c, w, str(len(_cnt.get(k, []))), f"{1000 * min(q['height_m'] for q in _cnt[k]):.0f}") for k, a, c, w in _S4]
_h1 = sh.table(7.55, 6.42, ["Sign", "Colour", "Where", "Number", "Height (mm)"], _rows4[:9], [1.88, .52, 1.52, .52, .72], src_rows=[_e47] * 9, size=5.8, rowh=.152, title="4  The signs"); sh.table(12.83, 6.42, ["Sign", "Colour", "Where", "Number"], [r[:4] for r in _rows4[9:]], [1.58, .50, 1.24, .52], src_rows=[_e47] * 9, size=5.8, rowh=.152)
# 5 checked
_c = _r47["A cover"]; _d = _r47["D light"]
_ok = _s47["moon"]["count"] - len(_s47["moon"]["bad"])
_y5 = sh.table(7.55, 4.52, ["Checked", "Result", "Limit"], [("A push on the cover, magnet alone (old way)", "lets go at 106 N", "890 N"), ("The same with the hook: post; pin", "77; 19 MPa", "150; 80"), ("Cover resting on a person, Earth, Mars, Moon", "37, 17, 10 N", "67 N"), ("Robot: room needed to stop in time", "2.19 m", "2.2 m given"), ("Light on the floor, least, robot anywhere", f"{min(v['least'] for v in _L47['spaces'].values()):.1f} lux", "1.1"), ("Light on the floor, lowest average", f"{min(v['average'] for v in _L47['spaces'].values()):.1f} lux", "10.8"), ("Any one lamp dead", f"{min(v['one_dead'] for v in _L47['spaces'].values()):.2f} lux", "0.55"), ("Sets of bad spaces tried, every point", "110,592 cases", "never green into bad air"), ("Longest clean way", "43 m", ""), ("Signs seen from the ways people walk", f"{_ok} of {_s47['moon']['count']}", "8 places in 10")], [2.35, 1.10, 1.30], src_rows=[_e47] * 10, size=5.9, rowh=.152, title="5  Checked")
notes(sh, 12.50, 4.52, [("Power out and all air good: the lights lead to the habitat. Any air bad: to the nearest place with good air that can be shut, a room or the habitat. An escape door counts 5 m more.", _e47), ("Amber: no clean way is left. Mask on first, then the shortest way.", _e47), ("Each lamp lasts 90 minutes on its own battery. Strips that glow without power mark the same ways.", _e47), ("In the growth rooms the light holds with the plants, wherever the robot stops, and with any one lamp dead (E-565).", ["E-565"]), ("The robot stops when anyone crosses the striped line (D-413, SF-47). A robot at 2 m/s would need 6.8 m.", _e47), ("Three signs at XO-01 in the commons are hidden from the main aisle by the mushroom room until one turns the corner.", _e47), ("Pictures on the signs follow ISO 7010 when they are made; here they are simplified.", _e47)], w=4.2, size=6.1)
sh.hold(7.60, 2.70, "Signs and escape lights: sensors that say which air is bad, wiring, lamp test, glow (E-547)", "OI-637")
save(sh, "D-418_Safe_openings_signs_escape_lights", holdpos=(7.55, 2.34), holdw=[0.6, 4.15, 0.6])
