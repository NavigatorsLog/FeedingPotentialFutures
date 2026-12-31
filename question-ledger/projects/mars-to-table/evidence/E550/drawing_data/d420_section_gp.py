# ---------------- D-420 (E-550): corridor coolers and galley drains ----------------
from matplotlib.patches import Circle, Rectangle, Polygon
_e50 = ["E-550"]; _p50 = json.load(open("../E550/places_corridor.json")); _g50 = json.load(open("../E550/places_galley.json")); _s50 = json.load(open("../E550/sums_E550.json")); _m50 = json.load(open("../E550/mass_E550.json")); _r50 = json.load(open("../E550/results_E550.json"))
sh = S("D-420"); sh.scale = "As noted"; head(sh, "The sixteen small coolers of the corridor with their pipes, and how waste water runs off in the galley when things weigh a sixth (E-550). Dimensions in m unless marked.")
_A = sh.ax; _BL, _TL, _PU, _OR = "#1f6fb2", "#1b8a8f", "#7a4fa3", "#d9822b"; _FL = .195
_box = sorted([t for t in _p50["things"] if t["id"].startswith("FC-SP") and t["shape"] == "box"], key=lambda t: t["id"]); _pip = [t for t in _p50["things"] if t["shape"] == "round"]; _ris = [t for t in _pip if t["id"].startswith("CW-") and not t["id"].endswith("h")]
# 1 plan
_K9 = 1 / 2.55; _U = lambda x: 0.55 + x * _K9; _V = lambda z: 8.55 - z * _K9
sh.t(0.45, 9.78, "1  Plan of the corridor, coolers under the ceiling (1 in = 2.55 m)", size=8, weight="bold", role="ref")
_A.add_patch(Rectangle((_U(0), _V(1.62)), 26.1 * _K9, 3.24 * _K9, fc="#fbfcfc", ec="k", lw=1.2, zorder=2))
for _d, _s, _n in ((4.35, -1, "C1"), (4.35, 1, "G1"), (13.05, -1, "G2"), (13.05, 1, "G3"), (21.75, -1, "G4")): _A.plot([_U(_d - 0.51), _U(_d + 0.51)], [_V(_s * 1.62)] * 2, color="white", lw=3.5, zorder=4); sh.t(_U(_d), _V(_s * 2.12) - .03, _n, size=6.5, weight="bold", ha="center", role="ref")
for _b in (8.7, 17.4): _A.plot([_U(_b)] * 2, [_V(-1.62), _V(1.62)], color="k", lw=2.0, zorder=4)
for _q, _z, _x0, _x1, _c in (("cold", .4, 0, 22.9, _BL), ("warm", -.4, 0, 22.9, _TL), ("em", .56, 5.0, 26.1, _PU), ("em", -.56, 5.0, 26.1, _PU)): _A.plot([_U(_x0), _U(_x1)], [_V(_z)] * 2, color=_c, lw=1.2, ls=(0, (5, 2)), zorder=3)
for _t in _box:
    _x, _z = _t["c"][0], _t["c"][2]; _c = _PU if _t["loop"] == "E" else _BL; _A.add_patch(Rectangle((_U(_x - .35), _V(_z + .14) if _z > 0 else _V(_z + .14)), .70 * _K9, .28 * _K9, fc="#ffffff", ec=_c, lw=1.4, zorder=6)); sh.t(_U(_x), _V(_z) - .005, str(int(_t["id"][-2:])), size=6, ha="center", va="center", role="ref", src=_e50, zorder=8)
for _t in _ris:
    _x = _t["pts"][0][0]; _s = 1 if _t["pts"][-1][2] > 0 else -1; _c = _PU if _t["loop"] == "E" else _BL if _t["main"] == 0 else _TL; _A.plot([_U(_x)] * 2, [_V(_t["pts"][0][2]), _V(_s * 1.42)], color=_c, lw=.9, zorder=5)
sh.t(_U(0.1), _V(-2.12) - .03, "habitat end", size=6, role="ref"); sh.t(_U(26.0), _V(-2.12) - .03, "far end", size=6, ha="right", role="ref")
sh.t(0.55, 7.42, "Blue: on the habitat's cooling water, 11. Purple: on the emergency loop, 5; the 3D model had left them out. Dashed: the mains under the deck. Cooler 11 moved from 25.2 to 21.5, over the mains.", size=6, role="ref", src=_e50)
# 2 section
_k = 1 / .80; _cx, _c0 = 13.75, 5.92; _SX = lambda z: _cx + z * _k; _SY = lambda h: _c0 + h * _k
sh.t(11.35, 9.78, "2  Across the corridor at cooler 12 (1 in = 0.80 m)", size=8, weight="bold", role="ref")
_A.add_patch(Circle((_SX(0), _SY(1.08)), 1.72 * _k, fc="#eceff1", ec="k", lw=1.2, zorder=1)); _A.add_patch(Circle((_SX(0), _SY(1.08)), 1.62 * _k, fc="#ffffff", ec="k", lw=.7, zorder=1)); _A.add_patch(Rectangle((_SX(-1.20), _SY(-.05)), 2.40 * _k, .05 * _k, fc="#8d949a", ec="k", lw=.6, zorder=3))
_n12 = [t for t in _ris if t["id"] in ("CW-EM-07S", "CW-EM-07R")]
for _t, _c, _w in ((_n12[0], _PU, 3.4), (_n12[1], "#b79ad1", 1.6)): _A.plot([_SX(p[2]) for p in _t["pts"]], [_SY(p[1] - _FL) for p in _t["pts"]], color=_c, lw=_w, zorder=5, solid_joinstyle="round")
for _z, _h, _c in ((.40, -.40, _BL), (-.40, -.40, _TL), (.56, -.385, _PU), (-.56, -.385, _PU)): _A.add_patch(Circle((_SX(_z), _SY(_h)), .055 * _k, fc=_c, ec="k", lw=.7, zorder=6))
_A.add_patch(Rectangle((_SX(.87), _SY(1.90)), .24 * _k, .30 * _k, fc="#ffffff", ec="k", lw=1.0, zorder=6)); _A.add_patch(Rectangle((_SX(.87), _SY(2.105)), .012 * _k, .05 * _k, fc=_PU, ec="none", zorder=7)); _hv = [t for t in _p50["things"] if t["id"] == "HV-07S"][0]["c"]; _A.add_patch(Rectangle((_SX(_hv[2] - .03), _SY(1.27)), .06 * _k, .06 * _k, fc="#c9a400", ec="k", lw=.7, zorder=7))
def _ld(z, h, tz, th, s, ha="left"): _A.plot([_SX(z), _SX(tz)], [_SY(h), _SY(th)], color="#555555", lw=.55, zorder=8); sh.t(_SX(tz) + (.03 if ha == "left" else -.03), _SY(th), s, size=6, ha=ha, va="center", role="ref", src=_e50, zorder=9)
_ld(.88, 2.05, .45, 2.05, "cooler", "right"); _ld(1.50, 1.30, .95, 1.10, "hand valve,\n1.30 m up", "right"); _ld(1.53, .80, .95, .62, "there and back,\n12.7 mm in foam", "right"); _ld(.56, -.33, .30, .18, "mains under the deck", "right")
# 3 galley plan
_kg = 1 / 1.05; _GX = lambda x: .75 + x * _kg; _GY = lambda z: 6.62 - (z + .5) * _kg
sh.t(0.45, 7.10, "3  Galley from above: drains and water (1 in = 1.05 m)", size=8, weight="bold", role="ref"); _A.add_patch(Rectangle((_GX(0), _GY(3.05)), 3.55 * _kg, 3.55 * _kg, fc="#fbfcfc", ec="k", lw=.8, zorder=1))
for _n, _x0, _x1, _z0, _z1 in (("sinks", .36, .96, -.4, .6), ("dish-\nwasher", .36, .97, .65, 1.25), ("hand\nwash", .36, .76, 1.3, 1.8), ("peeler", 2.8, 3.44, .35, .79), ("hot water", 2.93, 3.44, 1.87, 2.08), ("oven", 2.82, 3.44, 2.22, 2.88)): _A.add_patch(Rectangle((_GX(_x0), _GY(_z1)), (_x1 - _x0) * _kg, (_z1 - _z0) * _kg, fc="#eef1f3", ec="k", lw=.7, zorder=2)); sh.t(_GX(_x0 + (.02 if _x0 > 1 else .20)), _GY(1.44 if _n == "hand\nwash" else (_z0 + _z1) / 2), _n, size=6, ha="left" if _x0 > 1 else "center", va="center", role="ref", zorder=7)
_A.add_patch(Rectangle((_GX(1.28), _GY(1.32)), .64 * _kg, .64 * _kg, fc="#dfe7ec", ec="k", lw=.9, ls="--", zorder=2)); sh.t(_GX(1.98), _GY(1.24), "tank TK-WW-C1,\nunder the floor", size=6, role="ref", src=_e50, zorder=7)
for _q in _g50["drains"].values(): _A.plot([_GX(p[0]) for p in _q], [_GY(p[2]) for p in _q], color=_OR, lw=2.6, zorder=5, solid_joinstyle="round")
for _q in _g50["supply"].values(): _A.plot([_GX(p[0]) for p in _q], [_GY(p[2]) for p in _q], color="#7d868c", lw=1.0, zorder=4)
_A.add_patch(Circle((_GX(1.56), _GY(.965)), .115 * _kg, fc="#ffffff", ec="k", lw=1.0, zorder=6)); sh.t(_GX(1.42), _GY(.45), "funnel", size=6, ha="center", role="ref", zorder=7); _A.plot([_GX(1.42), _GX(1.52)], [_GY(.50), _GY(.86)], color="#555555", lw=.55, zorder=7); sh.t(_GX(1.92), _GY(2.45), "thick: drains\nthin: water", size=6, role="ref", zorder=7)
# 4 groups
_GR = {}
for _t in _ris: _GR.setdefault(_t["group"], {})[_t["main"]] = _t
_L = []
for _i, _q in sorted(_GR.items()): _co = sorted({t["cooler"] for t in _pip if t.get("group") == _i and "cooler" in t}); _a = _q[0]; _L.append((str(_i), "habitat" if _a["loop"] == "H" else "emergency", " and ".join([", ".join(map(str, _co[:-1])), str(_co[-1])]) if len(_co) > 1 else str(_co[0]), f"{_q[0]['pts'][0][0]:.2f}; {_q[1]['pts'][0][0]:.2f}", f"{_a['kg_s'] * 60:.1f}"))
_y4 = sh.table(5.10, 7.02, ["Group", "Loop", "Coolers", "There; back, at", "kg/min"], _L, [.55, .85, .95, 1.15, .6], src_rows=[_e50] * len(_L), size=6.2, rowh=.17, title="4  Ten groups, each with two hand valves")
# 5 drains
_ls = _s50["least_slope"]; _hf = _s50["drain_half_full_L_s"]; _fm = lambda x: f"{100 * x:.1f}"
_y5 = sh.table(5.10, _y4 - .42, ["To carry 0.42 L/s, half full", "Moon", "Mars", "Earth"], [("Pipe 38 mm must fall (cm a metre)", *[_fm(_ls["38.1"][w]) for w in ("Moon", "Mars", "Earth")]), ("Pipe 51 mm must fall (cm a metre)", *[_fm(_ls["50.8"][w]) for w in ("Moon", "Mars", "Earth")]), ("Drawn: 51 mm, least fall (cm a metre)", *[_fm(_r50["least_slope"])] * 3), ("Plumbing code on Earth, at least", "", "", "2.1")], [2.4, .6, .6, .6], src_rows=[_e50] * 4, size=6.2, rowh=.17, title="5  Waste water runs off slowly where things weigh little")
notes(sh, 9.70, 4.62, [("Sixteen coolers stand on D-205 and D-206 since E-169, but the 3D model showed eleven and no pipe to any. Each now has a pipe there and one back (E-550).", _e50 + ["E-168", "E-169"]),
 ("A group can be shut and mended while the others run. Water shut in between two valves swells when it warms, so the valve on the way back has a small spring relief past its seat [CL].", _e50),
 (f"In our warmest, dampest allowed air (27 degC, 60%) water condenses at {_s50['dew']['at_limits']} degC. The coolers run at 17, so they drip once the air is above {_s50['dew']['RH_at_27_that_drips']}% at 27 degC. How that water is caught is open (HOLD 202).", _e50),
 ("Drains start just under the floor, pass below its beams and end in the open, 25 mm above the funnel (D-301): nothing can be sucked back.", _e50 + ["SRC-499"]),
 ("0.42 L/s is what a maker gives for the worst moment of a larger oven of the same family (SRC-500), so it is on the high side.", ["SRC-500"]),
 ("The handrail stops where pipes stand against the wall, so that no hand meets a pipe (D-804).", _e50),
 (f"All new pipes together, with the fire pipe of E-549: {_m50['t'][0]:.2f} to {_m50['t'][1]:.2f} t (register M-62).", _e50 + ["E-549"])], w=6.7, size=6.2)
sh.hold(12.62, 8.02, "Corridor coolers: water that drips above 55% humidity, pan and drain or warmer water (E-550)", "OI-639")
save(sh, "D-420_Corridor_coolers_and_galley_drains", holdpos=(0.45, 1.75), holdw=[0.6, 5.0, 0.62])
