# ---------------- D-430 (E-569): the way under the floor of a growth room, and the safety things that stand there ----------------
from matplotlib.patches import Circle, Rectangle, Polygon
_e9 = ["E-569"]; _S9 = json.load(open("../E569/sheet_E569.json")); _B9 = json.load(open("../E569/below.json"))["G1"]; _C9 = json.load(open("../E569/results_calc_A2.json")); _W9 = json.load(open("../E569/weight569.json"))
sh = S("D-430"); sh.scale = "As noted"; head(sh, "How people get under the floor of a growth room, and where everything stands that keeps the room safe with no power: the warm panels of the heater, the tanks that take the cooling water before it freezes, small safety tanks, valves and handles (E-569). Drawn for G1. Dimensions in m.")
_A = sh.ax; _k9 = 1 / 1.95; _ox9, _oy9 = .45, 7.62; _X9 = lambda z: _ox9 + (z + 8.85) * _k9; _Y9 = lambda x: _oy9 - x * _k9   # the hatch on the left; the room's right side is down
def _r9(x0, x1, z0, z1, fc="#fff", ec="k", lw=.7, z=4, ls="-"): _A.add_patch(Rectangle((_X9(z0), _Y9(x1)), (z1 - z0) * _k9, (x1 - x0) * _k9, fc=fc, ec=ec, lw=lw, zorder=z, ls=ls))
def _c9(x, z, r, fc): _A.add_patch(Circle((_X9(z), _Y9(x)), r * _k9, fc=fc, ec="k", lw=.7, zorder=5))
def _n9(n, x, z): _A.add_patch(Circle((_X9(z), _Y9(x)), .085, fc="#fff", ec="#b3261e", lw=1, zorder=12)); sh.t(_X9(z), _Y9(x), str(n), size=6, ha="center", va="center", role="ref", zorder=13)
sh.t(.45, 9.72, "1  Under the floor, seen from above (1 in = 1.95 m); the hatch is on the left", size=8, weight="bold", role="ref")
_A.add_patch(Polygon([(_X9(-6.83), _Y9(-3.6)), (_X9(6.83), _Y9(-3.6))] + [(_X9(6.83 + 1.83 * math.cos(t)), _Y9(-3.6 * math.sin(-t))) for t in [-math.pi / 2 + math.pi * i / 40 for i in range(41)]] + [(_X9(-6.83 - 1.83 * math.cos(t)), _Y9(-3.6 * math.sin(-t))) for t in [math.pi / 2 - math.pi * i / 40 for i in range(41)]], closed=True, fc="#fbfbfa", ec="k", lw=1.0, zorder=1))
for _z in [q + .5 for q in range(-7, 7)]: _r9(-3.37, 3.37, _z - .025, _z + .025, "#d5dade", "none", 0, 2); [_r9(s * 1.075 - .03, s * 1.075 + .03, _z - .03, _z + .03, "#8d949a", "none", 0, 3) for s in (-1, 1)]
for _a, _b in ((-4.72, -.52), (3.26, 6.82)): _r9(-.55, .55, _a, _b, "#dbeaf6", "#1f6fb2", .9, 3)
_r9(-1.30, 2.20, -.48, 3.22, "#f1f1ee", "#777", .7, 2, "--"); sh.t(_X9(2.55), _Y9(1.98), "drip pan", size=6, ha="center", va="center", role="ref")
for _zc, _s in ((-4, 1), (5, -1)):
    _r9(-.33, .33, _zc - .4675, _zc + .4675, "#fff4c2", "#c79a00", 1.2, 6)
    for _i in range(1, 9): _z = _zc - _s * .44 + _s * .82 * (1 - _i / 9); _A.plot([_X9(_z)] * 2, [_Y9(-.28), _Y9(.28)], color="#8a6d00", lw=.6, zorder=7)
    _A.annotate("", (_X9(_zc + _s * .38), _Y9(0)), (_X9(_zc - _s * .38), _Y9(0)), arrowprops=dict(arrowstyle="-|>", lw=1, color="#8a6d00"), zorder=8)
for _x, _z, _r, _t in ((-.5, 1.9, .4815, "TK-NS"), (-.65, 2.75, .25, ""), (1.45, 1.9, .16, ""), (1.97, 1.9, .16, ""), (2.49, 1.9, .2, ""), (-2.25, .92, .13, "")): _c9(_x, _z, _r, "#dfeadd"); _t and sh.t(_X9(_z), _Y9(_x), _t, size=6, ha="center", va="center", role="ref", zorder=9)
for _x, _z in ((-.85, .75), (-.45, .75), (1.0, -.2), (1.4, -.2)): _r9(_x - .1, _x + .1, _z - .2, _z + .24, "#cfe0d4")
for _x in (1.25, 1.55): _r9(_x - .06, _x + .06, .73, .98, "#cfd8dd")
if True: _r9(-.49, .49, -6.68, -5.12, "#f3d7d2", "#b3261e", .8, 3); sh.t(_X9(-5.9), _Y9(0), "fire water\n(G1, G4)", size=6, ha="center", va="center", role="ref")
_col = lambda t: "#e0762f" if t.startswith("HW-Gn-01") else "#2b6fb3" if t.startswith("HW-Gn-02") else "#7a7a7a" if t.startswith(("VO", "TSL", "HS")) else "#c79a00" if t.startswith("CO2") else "#1f8a8a"
for _t, _m, _r, _P, _b in _B9["tubes"]:
    for _p, _q in zip(_P, _P[1:]):
        if max(_p[1], _q[1]) < .2: _A.plot([_X9(_p[2]), _X9(_q[2])], [_Y9(_p[0]), _Y9(_q[0])], color=_col(_t), lw=1.9 if _t.startswith("HW-Gn-0") and _t[-1] != "3" else .9, zorder=4, solid_capstyle="round")
for _k, _z in (("A", -1.80), ("B", -2.55)): _h = .20; _r9(1.14, 1.76, _z - _h, _z + _h, "#9fd0cd", zorder if False else "k", .8, 5)
for _z in (-1.16, -1.44): _c9(.77, _z, .10, "#9fd0cd")
for _s in (-1, 1): _r9(min(_s * 3.465, _s * 3.495), max(_s * 3.465, _s * 3.495), -6.86, 4.14, "#f3c9a6", "#b3541e", .8, 6)
for _n, _x, _z in ((1, .0, -3.25), (1, .0, 4.15), (2, 3.20, -3.9), (2, -3.20, -3.9), (3, 1.98, -2.15), (4, .98, -1.30), (5, 1.02, -3.0), (6, .38, -2.0), (7, .72, .30), (8, 2.80, -3.5), (9, 2.72, 5.06), (10, -.16, 1.18), (11, .40, 2.78), (12, .42, 7.9)): _n9(_n, _x, _z)
_r9(-.45, .45, 8.56, 8.72, "#fff", "k", .8, 4)
sh.t(.45, 5.64, "Blue: the two lanes, 1.10 wide. Yellow: covers in the aisle, each over a stair; the arrow points down. Dashed: drip pan, 0.69 above the deck. Orange and blue pipes: heater without power, hot and cold.", size=6.2, role="ref")
# ---- 2 section across
_k8 = 1 / 1.35; _cx, _cy = 12.55, 7.98; _X8 = lambda x: _cx + x * _k8; _Y8 = lambda y: _cy + (y + .9) * _k8
sh.t(9.60, 9.72, "2  Section through the near lane, looking to the far end (1 in = 1.35 m)", size=8, weight="bold", role="ref")
_th = [math.pi + .18 + (math.pi - .36) * i / 60 for i in range(61)]; _A.plot([_X8(3.70 * math.cos(t)) for t in _th if 1.275 + 3.70 * math.sin(t) < 1.75], [_Y8(1.275 + 3.70 * math.sin(t)) for t in _th if 1.275 + 3.70 * math.sin(t) < 1.75], "k", lw=1.6, zorder=3)
def _b8(x0, x1, y0, y1, fc="#fff", ec="k", lw=.7, z=4): _A.add_patch(Rectangle((_X8(x0), _Y8(y0)), (x1 - x0) * _k8, (y1 - y0) * _k8, fc=fc, ec=ec, lw=lw, zorder=z))
_b8(-3.47, 3.47, -.03, 0, "#8d949a"); _b8(-3.38, 3.38, -.15, -.03, "#d5dade"); [_b8(_i * .62 - .28, _i * .62 + .28, -.41, -.31, "#bcd9ef") for _i in range(-3, 4)]; [_b8(s * 1.075 - .03, s * 1.075 + .03, -2.25, -.15, "#8d949a") for s in (-1, 1)]; _b8(-.55, .55, -2.35, -2.33, "#1f6fb2")
_b8(1.14, 1.76, -1.70, -1.04, "#9fd0cd"); sh.t(_X8(1.45), _Y8(-1.37), "drain\ntank", size=6, ha="center", va="center", role="ref", zorder=9); _b8(.67, .87, -1.48, -1.08, "#9fd0cd"); _A.add_patch(Circle((_X8(.66), _Y8(-.77)), .03, fc="#7d4fb0", ec="k", lw=.5, zorder=6)); [_A.add_patch(Circle((_X8(s * 1.2), _Y8(-.56)), .045, fc="#2e8b57", ec="k", lw=.5, zorder=6)) for s in (-1, 1)]
_A.add_patch(Circle((_X8(-.05), _Y8(-2.33 + 1.87 - .11)), .11 * _k8, fc="#cfd6db", ec="k", lw=.8, zorder=7)); _b8(-.23, .13, -2.33 + .86, -2.33 + 1.60, "#cfd6db"); _b8(-.19, -.07, -2.33, -2.33 + .86, "#cfd6db"); _b8(-.03, .09, -2.33, -2.33 + .86, "#cfd6db")
for _s in (-1, 1): _b8(_s * 3.48 - .025, _s * 3.48 + .025, .37, 1.09, "#f3c9a6", "#b3541e", .9); [_b8(min(a, b), max(a, b), .30, .36, "#dfeadd", "#7fa37a") or _b8(min(a, b), max(a, b), .36, .62, "#cfe5c6", "none") for a, b in ((_s * .51, _s * 1.70), (_s * 2.71, _s * 3.26))]
sh.t(_X8(-1.35), _Y8(-1.20), "a man of 1.87\nstands upright", size=6, ha="center", role="ref"); sh.t(_X8(-2.35), _Y8(-.62), "water panels", size=6, ha="center", role="ref"); sh.t(_X8(0), _Y8(-2.56), "deck", size=6, ha="center", va="top", role="ref"); sh.t(_X8(2.99), _Y8(1.20), "warm panel", size=6, ha="center", role="ref"); sh.t(_X8(-2.99), _Y8(1.20), "warm panel", size=6, ha="center", role="ref"); sh.t(_X8(0), _Y8(.66), "aisle", size=6, ha="center", role="ref")
# ---- 3 list
_rw = [(str(a), b, c, d, e) for a, b, c, d, e in _S9["list"]]
_y = sh.table(.45, 5.32, ["No.", "Tag", "What it does", "Size or setting", "A hand gets there"], _rw, [.30, 2.22, 3.08, 1.72, 1.85], src_rows=[_e9] * len(_rw), size=6, rowh=.165, title="3  What stands where")
# ---- 4 result
_rs = _S9["result"]; _y4 = sh.table(9.95, 5.98, ["What was asked", "Before", "Now"], _rs, [3.8, .95, 1.3], src_rows=[_e9] * len(_rs), size=6, rowh=.165, title="4  Result")
_hh = _C9["heater"]; _q = _hh["Mars burner"]; _o = _hh["Mars need"]; _m = _C9["heater_moon_short"]
_ht = [("Heat (kW)", "7.6", "10.1", "0.7"), ("Panels: two, each 0.72 high, length", "11.0", "11.0", "2.76"), ("Glycol, hot and cold end (degC)", f"{_o['hot_C']:.0f} and {_o['cold_C']:.0f}", f"{_q['hot_C']:.0f} and {_q['cold_C']:.0f}", f"{_m['hot_C']:.0f} and {_m['cold_C']:.0f}"), ("Push by weight alone (Pa)", f"{_o['push_Pa']:.0f}", f"{_q['push_Pa']:.0f}", f"{_m['push_Pa']:.0f}")]
_y5 = sh.table(9.95, _y4 - .28, ["Heater without power, each room", "Mars, needed", "Mars, burner", "Moon"], _ht, [3.0, 1.0, 1.05, 1.0], src_rows=[_e9] * len(_ht), size=6, rowh=.165, title="5  The warm panels: air of 10 degC, room pressure 56.5 kPa")
notes(sh, 9.95, _y5 - .24, [
 ("Two flush covers, 0.66 x 0.94, lift by hand from above and from below and are shut whenever nobody passes. Each took the place of one of 91 water panels; the 89 left hold 3,958 L, and no room needs more than 3,877 (DR-200).", _e9 + ["DR-200"]),
 ("Whoever goes down takes an oxygen and CO2 meter, and a second person stays above: each lane has one way out.", _e9), ("No lane plate is lifted and nobody goes below while a cooling loop drains: nitrogen leaves at point 8, 2 m from the lane.", _e9 + ["E-243"]),
 ("The burner box (12) stands against the shell, under the room's own insulation. Free in the cold its glycol would freeze at -33.5 degC.", _e9), ("Still missing: the duct from the cooler to the two supply ducts, and with it HTR-Gn, FS-Gn-135 and TSH-Gn-136.", _e9)], title="Notes", w=6.1, size=6.1)
sh.hold(.50, 9.40, "Growth rooms: trial of way down, warm panels and freeze valves; the rest of the missing things (E-569)", "OI-655")
save(sh, "D-430_Way_under_the_growth_room_floor", holdpos=(.45, 1.54), holdw=[.65, 5.1, .7])
