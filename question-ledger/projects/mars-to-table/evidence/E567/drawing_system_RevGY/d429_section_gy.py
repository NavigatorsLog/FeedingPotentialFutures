# ---------------- D-429 (E-567): cables, trays, sockets, sensors and lamps of the commons and its cellar ----------------
_e67 = ["E-567"]; _P7 = json.load(open("../E567/places_E567.json")); _L7 = json.load(open("../E567/layout_E567.json")); _S7 = json.load(open("../E567/size_E567.json"))["options"]; _O7 = _S7["S2O"]; _M7 = json.load(open("../E567/lamps_E567.json")); _li7 = json.load(open("../E567/light_E567.json")); _l07 = json.load(open("../E567/light_before.json")); _re7 = json.load(open("../E567/reach_E567.json")); _to7 = json.load(open("../E567/totals_E567.json"))
from matplotlib.patches import Circle as _C7
sh = S("D-429"); sh.scale = "1 in = 1.68 m"; head(sh, "Where every cable of the commons and its cellar runs, where the sensors, sockets and lamps hang, and how thick each power cable is (E-567). The panel PNL-C1 stands at the corridor end, left in the plan.")
_k7 = 1 / 1.68; _u0, _v0 = .62, 7.55; _X7 = lambda z: _u0 + (z + 8.1) * _k7; _Y7 = lambda x: _v0 - x * _k7   # plan: along the room to the right, the kitchen side below
def _b7_(x0, x1, z0, z1, fc="none", ec="k", lw=.5, ls="-", z=3): sh.ax.add_patch(Rectangle((_X7(z0), _Y7(x1)), (z1 - z0) * _k7, (x1 - x0) * _k7, fc=fc, ec=ec, lw=lw, ls=ls, zorder=z))
sh.t(.45, 9.78, "1  Seen from above", size=8, weight="bold", role="ref")
_b7_(-3.5, 3.5, -8.0, 8.0, "#fbfbfa", "k", 1.1, z=1)
for _n, _q, _s in (("PNL-C1", (.60, 2.23, -7.44, -6.92), "PNL-C1"), ("box B", (-1.3, -.7, -7.2, -6.95), ""), ("RR", (-3.44, -.6, -6.23, -3.78), "repair room"), ("racks", (-3.4, -.6, -3.74, -.57), "food racks"), ("digester", (-3.36, -1.80, .785, 2.205), "digester"), ("TOX", (-3.4, -2.55, -.135, .765), "burner"), ("PR", (-1.03, -.67, -.47, .74), ""), ("NIT", (-1.37, -.64, 1.46, 2.18), ""), ("MUSH", (-3.44, -.6, 2.25, 4.30), "mushrooms"), ("TH", (2.64, 3.44, -4.11, -3.19), "thresher"), ("RS", (2.54, 3.44, -3.15, -2.40), "roots"), ("DC", (2.44, 3.44, -2.35, -1.60), "dryer"), ("ML", (1.99, 3.01, -1.47, -.49), "mill"), ("CS", (2.64, 3.44, -.40, .30), "cold"), ("K", (2.74, 3.44, .35, 4.56), "cooking line"), ("I", (.36, 1.06, -.4, 4.6), "sinks and work table"), ("D1", (-2.4, -1.1, 5.4, 7.4), "table"), ("D2", (.65, 3.17, 5.25, 7.45), "table"), ("GAL", (2.73, 3.23, 4.58, 4.80), ""), ("INV", (2.92, 3.14, -6.85, -6.35), ""), ("rk", (1.0, 3.4, -6.2, -4.3), "food racks")):
    _b7_(*_q, "#eceae4", "#9aa0a4", .5, z=2)
    if _s: sh.t(_X7((_q[2] + _q[3]) / 2), _Y7((_q[0] + _q[1]) / 2), _s, size=5.6, ha="center", va="center", role="ref", color="#6b7278") if False else sh.t(_X7((_q[2] + _q[3]) / 2), _Y7((_q[0] + _q[1]) / 2), _s, size=5.6, ha="center", va="center", role="ref")
_c7 = {"R": "#1f6fb2", "L": "#a8322a", "W": "#7a4f9a", "U": "#2e7d4f", "K": "#c47a12"}
for _k, _t in _L7["trays"].items():
    _g = _k[0]; _ud = _g == "U"; _zz = [p[2] for p in _t["way"]]; _xx = [p[0] for p in _t["way"]]
    sh.ax.plot([_X7(z) for z in _zz], [_Y7(x) for x in _xx], color=_c7[_g], lw=2.6 if _k in "RL" else 1.5, ls="--" if _ud else "-", zorder=6, solid_capstyle="butt")
    if "-" in _k: sh.ax.plot([_X7(_zz[-1])], [_Y7(_xx[-1])], "s", color=_c7[_g], ms=3.2, zorder=8)
for _k, _m in _M7.items():
    _a, _b = _m["from"], _m["to"]; _cel = 10 < int(_k[-2:]) < 17
    if not _cel: sh.ax.plot([_X7(_a[2]), _X7(_b[2])], [_Y7(_a[0]), _Y7(_b[0])], color="#f2c230", lw=3.6, zorder=5, solid_capstyle="butt")
_grp = {"smoke": ("s", "#5b6b78"), "methane": ("m", "#a8322a"), "sulfide or CO": ("t", "#7a4f9a"), "air": ("a", "#1f6fb2"), "other": ("", "#2b2b2b")}
def _kind7(k):
    n = k[-3:]
    return "smoke" if n in ("407", "415", "416", "417", "433", "434", "435") and k.startswith("AT") else "methane" if n in ("420", "428", "432", "402", "412") else "sulfide or CO" if n in ("421", "429", "404", "403", "422", "423") else "air" if n in ("425", "427", "418", "426", "430", "431", "409", "401", "408") else "other"
for _k, _p in _P7.items():
    if _p["kind"] != "signal": continue
    _e = _p["body"] or _p["end"]; _s, _c = _grp[_kind7(_k)]; sh.ax.add_patch(_C7((_X7(_e[2]), _Y7(_e[0])), .055, fc=_c, ec="white", lw=.5, zorder=9)); 
    if _s: sh.ax.text(_X7(_e[2]), _Y7(_e[0]) - .003, _s, size=4.6, ha="center", va="center", color="white", zorder=10)
for _x, _lab, _co in ((.62, "tray R, signals and normal power", _c7["R"]), (2.72, "tray L", _c7["L"]), (3.42, "tray W", _c7["W"]), (4.12, "cellar, trays U and UK", _c7["U"]), (5.72, "kitchen channel K", _c7["K"])):
    sh.ax.plot([_x, _x + .2], [5.28, 5.28], color=_co, lw=2.4, ls="--" if "cellar" in _lab else "-"); sh.t(_x + .25, 5.28, _lab, size=5.8, va="center", role="ref")
sh.t(.62, 5.10, "Squares: channels that go down to the machines. Yellow: room lights. Circles: sensors; s smoke, m methane, t hydrogen sulfide or carbon monoxide, a oxygen, carbon dioxide or pressure.", size=5.8, va="center", role="ref")
# power circuits
_nm = {"INV-GAL-C1 dc link": "kitchen inverter, 120 V dc", "E-GAL-C1 400 V": "inverter to the kitchen, 400 V", "A to the left cabinet": "section A to the left box"}; _rw = []
for _k, _c in _O7["cables"].items():
    if _c.get("signal") or _k.startswith("LT"): continue
    _rw.append((_nm.get(_k, _k), f"{_c['A']:.1f}", str(_c["breaker"]), _c["AWG"], f"{_c['drop']:.2f}", f"{_c['L']:.0f}", {"R": "R", "L": "L", "W": "W", "U": "U", "UK": "UK", "K": "K"}.get(_c["tray"], "")))
_rw.sort(key=lambda r: -float(r[2])); _h = (len(_rw) + 1) // 2
sh.table(10.55, 9.72, ["Power cable", "A", "Breaker", "AWG", "Drop %", "m", "Tray"], _rw[:_h], [1.42, .36, .44, .36, .42, .28, .32], src_rows=[_e67] * _h, size=5.6, rowh=.142, title="2  Power cables (copper, sized as on D-424)")
sh.table(14.35 - .05, 9.72, ["Power cable", "A", "Br.", "AWG", "Drop", "m"], [r[:6] for r in _rw[_h:]], [.78, .32, .28, .36, .36, .25], src_rows=[_e67] * (len(_rw) - _h), size=5.6, rowh=.142, title=" ")
_fl = _O7["fill"]; _tr = [("R, under the ceiling, right", "R"), ("L, under the ceiling, left", "L"), ("W, left wall", "W"), ("U, cellar", "U"), ("UK, cellar, to the work table", "UK"), ("K, closed, in the kitchen cupboards", "K")]
_y3 = sh.table(.62, 4.78, ["Tray", "Width (mm)", "Power cables", "Signal cables"], [(a, str(max(50, _fl[k]["width_mm"])), str(_fl[k]["power"]), str(_fl[k]["signals"])) for a, k in _tr], [1.95, .65, .75, .75], src_rows=[_e67] * 6, size=6, rowh=.155, title="3  Trays")
# sensors
_sr = [("smoke, three that vote", "AT-C1-415, -416, -417", "under the ceiling, in the air that goes back; one in each third"), ("smoke, stops the machines", "AT-C1-407", "before the fan coil FCU-C1"), ("smoke, cellar, three that vote", "AT-C1-433, -434, -435", "cellar's ceiling, one in each third"), ("methane in the room, two", "AT-C1-420, -428", "over the digester, 0.5 and 0.4 m under the shell"), ("hydrogen sulfide, two; CO", "AT-C1-421, -429; AT-C1-404", "walls of the waste corner, 1.2 to 1.4 m up"), ("CO2 and oxygen of the room", "AT-C1-425, -427", "wall of the mushroom room, 1.6 m up"), ("gas of the digester", "PT-C1-401, AT-C1-402, -412, -430, -431", "on the gas pipes in the digester's box; six glands in its side"), ("burner", "AT-C1-403, -432, PDT-C1-408, TT-C1-405", "front of the burner's box, plugs at its back"), ("exhaust", "AT-C1-422, -423", "between fan and catalyst"), ("mill", "AT-C1-418, -426, FS-C1-406, TSH-C1-411", "in the mill; plugs on its top"), ("thresher", "FS-C1-434, TSH-C1-435, ZS-C1-436, HS-C1-437", "in the thresher; plugs on its top"), ("dryer, root store", "TSH-C1-438, -442, TSL-C1-439, TT-C1-440, -441, -443, -444", "in the machines; plugs on their tops"), ("hood, pressure, hand switch", "TSH-C1-410, PT-C1-409, HS-C1-361", "hood; right and left side of PNL-C1")]
_y4 = sh.table(5.05, 4.78, ["Sensor", "Tags", "Where"], _sr, [1.35, 2.62, 2.75], src_rows=[_e67 + ["E-566"]] * len(_sr), size=5.7, rowh=.150, title="4  43 sensors")
_pw = _O7["kg"]; _k = lambda a, b="mean": f"{a[b]:.0f}"; _rc = [("Parts on the sheets without a cable in the 3D model", "all 97", "0"), ("Kitchen worktops, light on average, 300 lux asked", _k(_l07["worktops of the kitchen"]), _k(_li7["worktops of the kitchen"])), ("Cellar, 100 asked", _k(_l07["cellar"]), _k(_li7["cellar"])), ("Places for hands below 50 lux", str(len(_l07["hands"]["dark"])), str(len(_li7["hands"]["dark"]))), ("Largest drop from panel to machine, 3% allowed", "", f"{_O7['worst_drop'][0][0]:.1f}%"), ("Plugs, sensors, lamps and breakers out of reach, of 130", "", str(len(_re7["out_of_reach"]))), ("Heat in the cables, mean and in the largest cooking burst", "", f"{1000 * _to7['heat_kW']['mean']:.0f} and {1000 * _to7['heat_kW']['cooking_burst']:.0f} W"), ("Weight: cables, trays, sensors, sockets", "", f"{_O7['total_kg']:.0f} kg")]
_y5 = sh.table(12.0, 6.80, ["What was asked", "Before", "Now"], _rc, [3.25, .62, .82], src_rows=[_e67] * len(_rc), size=5.9, rowh=.155, title="5  Result")
notes(sh, 12.0, _y5 - .20, [
 ("The inverter INV-GAL-C1 stands beside PNL-C1 now, not in the kitchen: 400 V ac across the room needs a far thinner cable than 120 V dc. It saves " + f"{_S7['S1O']['total_kg'] - _O7['total_kg']:.0f} kg (DR-246).", _e67 + ["DR-246"]),
 ("Sensors that vote, and the two of a pair, never share a tray. A metal wall stands between power and signals. Cables into the gas and dust boxes cannot spark and keep 50 mm from all others.", _e67),
 ("Room lights: 15 bars over the commons, 595 W, and 6 in the cellar, 58 W, on three circuits each. The sheets had their power and never said where they hang.", _e67 + ["E-177"]),
 ("Everything is in reach of a short woman and a tall man: from the floor, on the knees, from a step of at most 1.2 m, or with the pole of D-426 for heads near the ceiling. Five things have their plug on a lead where a hand gets to it.", _e67 + ["DR-242"]),
 ("The breathing sets of the commons hang 0.22 m further back and the refuge kit stands under them: the way to them is 0.70 m wide now, before 0.49 with the kit in it.", _e67),
 ("Contactors K-GAL-C1, K-MC-C1, K-DC-C1, K-TH-C1-A and -B and the controller CTL-C1 sit in PNL-C1, the power manager PM-GAL-C1 in PNL-GAL-C1.", _e67 + ["D-512"]),
 ("The stirrer of the ash tank and the air pump of the nitrifier had no power on any sheet: 30 W each [CL].", _e67),
 ("The safety boards PNL-SYS-A and -B, the annunciator ANN-01 and the signal cables between the rooms are in no view yet (OI-652).", _e67),
 ("Every place to the millimetre: evidence/E567/layout_E567.json.", _e67)], title="Notes", w=4.65, size=6.0)
sh.hold(.62, 3.45, "Commons: makers and trial of sensors, lamps and sockets; safety boards and signal cables between rooms (E-567)", "OI-652")
save(sh, "D-429_Cables_sensors_and_lamps_of_the_commons", holdpos=(.45, 2.40), holdw=[.65, 5.6, .7])
