# ---------------- D-621 (E-541): fire water, parts and places ----------------
_r41 = json.load(open("../E541/results_E541_A4.json")); _i41 = json.load(open("../E541/inputs_E541.json")); _p41 = json.load(open("../E541/places_built.json"))["new"]; _e41 = ["E-541"]; _RED = "#b3261e"
sh = S("D-621"); sh.scale = "As noted"; head(sh, "Two sets of bottles, two pipes along the corridor and nozzles that heat opens: how much water, where it stands and how it gets to every space with no power (E-541). Dimensions in m.")
# 1 plan
sh.t(0.45, 9.72, "1  Plan: sets, pipes and valves (corridor to scale, 1 in = 3.35 m; rooms cut short)", size=8, weight="bold", role="ref")
_k = 1 / 3.35; _px = lambda x: 0.75 + x * _k; _cy = 7.98; _hw = 1.72 * _k
sh.ax.add_patch(Rectangle((_px(0), _cy - _hw), 26.1 * _k, 2 * _hw, fc="#f4f6f8", ec="k", lw=1.2, zorder=2))
for _x, _n in ((8.7, "HT-SP-02"), (17.4, "HT-SP-03")): sh.ax.plot([_px(_x)] * 2, [_cy - _hw, _cy + _hw], "k", lw=2.2, zorder=4)
_rm = {"C1": (4.35, 1), "G1": (4.35, -1), "G2": (13.05, 1), "G3": (13.05, -1), "G4": (21.75, 1)}
for _n, (_x, _s) in _rm.items():
    _y0 = _cy + _s * (_hw + .10); sh.ax.add_patch(Rectangle((_px(_x - 3.85), min(_y0, _y0 + _s * .86)), 7.7 * _k, .86, fc="#ffffff", ec="k", lw=0.9, zorder=2)); sh.t(_px(_x) + .78, _y0 + _s * .62, _n, size=8, weight="bold", ha="center", va="center", role="ref")
_h1, _h2 = _cy - .17, _cy + .10
sh.ax.plot([_px(2.86), _px(20.25)], [_h1] * 2, color=_RED, lw=1.5, ls="--", zorder=5); sh.ax.plot([_px(2.86), _px(23.1)], [_h2] * 2, color=_RED, lw=1.5, zorder=5)
for _n, (_x, _s) in _rm.items():
    _a = _px(_x - 1.5); _b = _px(_x - 1.36) if _n != "C1" else _px(_x + 1.36); _a = _a if _n != "C1" else _px(_x + 1.5); _w = _cy + _s * (_hw - .06); _y0 = _cy + _s * (_hw + .10)
    sh.ax.plot([_a, _a], [_h1 if _s > 0 else _h2, _w], color=_RED, lw=1.0, zorder=5); sh.ax.plot([_a, _a], [_h1, _h2], color=_RED, lw=1.0, zorder=5); sh.ax.plot([_a], [_w], "s", ms=4.2, mfc="#ffffff", mec=_RED, zorder=7)
    sh.ax.plot([_a, _b, _b], [_w, _w, _y0 + _s * .22], color=_RED, lw=1.0, zorder=5); sh.ax.plot([_b - .30 if _n != "C1" else _b + .30, _b], [_y0 + _s * .22] * 2, color=_RED, lw=1.0, zorder=5); sh.t(_b - .33 if _n != "C1" else _b + .33, _y0 + _s * .22, {"C1": "WM-C1", "G1": "WM-G1", "G2": "WM-G2", "G3": "WM-G3", "G4": "WM-G4"}[_n], size=6, ha="right" if _n != "C1" else "left", va="center", role="ref")
for _j in range(9): sh.ax.plot([_px(1.45 + 2.9 * _j + (.30 if _j in (2, 8) else 0))], [_cy - .03], "v", ms=3.6, color="#1f6fb2", zorder=6)
for _n, _t, _x in (("G1", "TK-WM-1", 4.35), ("G4", "TK-WM-2", 21.75)):
    _s = _rm[_n][1]; _y0 = _cy + _s * (_hw + .10); _yb = _y0 + _s * .54; sh.ax.add_patch(Rectangle((_px(_x) - .13, _yb - .15), .26, .30, fc="#d7e6f2", ec="k", lw=0.9, zorder=5)); sh.t(_px(_x) + (.17 if _n == "G1" else -.17), _yb, _t, size=6, weight="bold", ha="left" if _n == "G1" else "right", va="center", role="tag")
    _xh = _px(3.6) if _n == "G1" else _px(23.1); sh.ax.plot([_px(_x) + (-.13 if _n == "G1" else .13), _xh, _xh], [_yb, _yb, _h1 if _n == "G1" else _h2], color=_RED, lw=1.5, ls="--" if _n == "G1" else "-", zorder=4)
sh.t(_px(11.95), _h1 - .03, "W-SP-21, under the floor", size=6, ha="left", va="top", role="ref"); sh.t(_px(11.95), _h2 + .03, "W-SP-22, overhead", size=6, ha="left", va="bottom", role="ref"); sh.t(_px(0) - .04, _cy, "habitat\nend", size=6, ha="right", va="center", role="ref"); sh.t(_px(26.1) + .05, _cy, "far\nend", size=6, ha="left", va="center", role="ref")
sh.t(0.75, 6.42, "Square: the valves of detail 3, by the door. Triangle: nozzle WM-SP-1 to WM-SP-3, one row down the corridor; the third and the last stand 0.30 m further on, clear of cabinets (E-544).", size=6, role="ref")
# 2 section of a growth room
_K = 1 / 2.05; _cx, _czy = 13.75, 7.55; _X = lambda x: _cx + x * _K; _Y = lambda y: _czy + (y - 1.275) * _K
sh.t(11.35, 9.72, "2  Across a growth room, G4 (1 in = 2.05 m)", size=8, weight="bold", role="ref")
sh.ax.add_patch(Circle((_cx, _czy), 3.70 * _K, fc="#ffffff", ec="k", lw=1.3, zorder=1)); sh.ax.plot([_X(-3.47), _X(3.47)], [_Y(0)] * 2, "k", lw=2.2, zorder=4)
def _rc(x0, x1, y0, y1, fc, lw=0.6, z=3): sh.ax.add_patch(Rectangle((_X(x0), _Y(y0)), (x1 - x0) * _K, (y1 - y0) * _K, fc=fc, ec="k", lw=lw, zorder=z))
for _x in (-2.985, -1.4225, -.7875, .7875, 1.4225, 2.985):
    for _y in (.24, 1.365): _rc(_x - .275, _x + .275, _y, _y + .11, "#dfe9d5"); _rc(_x - .25, _x + .25, _y + .80, _y + .84, "#e8d9b0", .4)
for _x in (-1.4225, -.7875, .7875, 1.4225): _rc(_x - .275, _x + .275, 2.85, 2.96, "#dfe9d5"); _rc(_x - .25, _x + .25, 4.02, 4.07, "#e8d9b0", .4)
_rc(-.48, .48, 2.80, 4.70, "#e3e7ea"); _rc(1.96, 2.78, 2.80, 3.60, "#e3e7ea"); _rc(-2.78, -1.96, 2.80, 3.60, "#e3e7ea"); _rc(-1.9, 1.9, -.41, -.31, "#cfd6db", .4)
for _xy in sorted({(round(q[0], 2), round(q[1], 2)) for q in _p41}): sh.ax.plot([_X(_xy[0])], [_Y(_xy[1]) - .02], "v", ms=5, color="#1f6fb2", zorder=8)
for _j, _x in enumerate((-.30, 0, .30)): _rc(_x - .13, _x + .13, -2.25, -.72, "#d7e6f2" if _j < 2 else "#ffffff", .7, 5)
for _x, _y, _tx, _ty, _s, _h in ((0, 2.78, -.25, 1.72, "15 over the aisles,\nout of the ducts", "right"), (1.65, 3.89, 2.05, 4.95, "8 under the upper lights", "left"), (-1.05, 4.55, -1.70, 5.10, "8 above them", "right"), (-1.0, -.56, -2.45, -1.75, "2 at the pumps", "right"), (.43, -1.9, 1.75, -2.25, "TK-WM-2: nine of water,\nsix of air", "left")):
    sh.ax.plot([_X(_x), _X(_tx)], [_Y(_y), _Y(_ty)], color="#555555", lw=0.6, zorder=7); sh.t(_X(_tx) + (.03 if _h == "left" else -.03), _Y(_ty), _s, size=6, ha=_h, va="center", role="ref", src=_e41, bg=True) if False else sh.t(_X(_tx) + (.03 if _h == "left" else -.03), _Y(_ty), _s, size=6, ha=_h, va="center", role="ref", src=_e41)
# 3 one station
sh.t(0.45, 6.10, "3  By each door: from two pipes to one room", size=8, weight="bold", role="ref"); _y = 5.32
for _q, _n in ((.24, "W-SP-22"), (-.24, "W-SP-21")): sh.t(0.45, _y + _q + .03, _n, size=6, ha="left", va="bottom", role="ref"); sh.ax.plot([0.45, 2.35], [_y + _q] * 2, color=_RED, lw=1.3, zorder=3); _box(1.62, _y + _q, .62, .22, "check valve", "#ffffff", 5.8)
sh.ax.plot([2.35, 2.35], [_y - .24, _y + .24], color=_RED, lw=1.3, zorder=3); sh.ax.plot([2.35, 6.35], [_y] * 2, color=_RED, lw=1.3, zorder=3); _box(3.0, _y, .82, .26, "FL-WM-Gn\nflow limiter", "#ffffff", 5.8); _box(4.12, _y, .95, .26, "XV-WM-Gn, FO\nby hand, open", "#ffffff", 5.8); _box(5.22, _y, .72, .26, "FS-WM-Gn\nflow alarm", "#ffffff", 5.8); _box(6.7, _y, .8, .30, "nozzles of\nthe room", "#eef1f3", 6)
_g = _r41["R5"]["pick"]; _O = _r41["set_kg"]; _S4 = _r41["R3"]["minutes"]
_y4 = sh.table(0.45, 4.72, ["One set, TK-WM-1 or TK-WM-2", "Value"], [("Water bottles, 80 L", f"{_r41['R3']['water_bottles']}, {_r41['R3']['set_L']} L"), ("Pressed air, 50 L at 300 bar", f"{_r41['gas']['bottles']}"), ("Pressure in the pipes, at the nozzle (bar)", f"{_r41['set_bar']}, 50 at least"), ("Weight, full (t)", f"{_O[0] / 1000:.2f} to {_O[1] / 1000:.2f}"), ("Pipes along the corridor (mm)", f"{_g['header'][0]} x {_g['header'][1]}, titanium"), ("Pipes in the rooms (mm)", f"{_g['room'][0]} x {_g['room'][1]}, titanium"), ("Both sets, pipes and nozzles (t)", f"{_r41['total_t'][0]:.1f} to {_r41['total_t'][1]:.1f}")], [2.55, 1.55], src_rows=[_e41] * 7, size=6.2, rowh=0.17, title="4  A set in numbers")
_m = lambda n, k: f"{_S4[n][k]:.0f}" if _S4[n][k] >= 10 else f"{_S4[n][k]:.1f}"
_rows = [(a, str(c), f"{_r41['spaces'][b]['L_min_each']:.1f}", _m(b, "two_one_set"), _m(b, "many_one_set"), _m(b, "many_both")) for a, b, c in (("Growth room, 4 of them", "growth room, between the racks", 33), ("Commons", "commons floor", 8), ("Repair room, mushroom room, Lookout", "repair room", "1 each"), ("Cooking line, under the hood", "cooking line", 3), ("Cellar", "cellar", 4), ("Corridor, each piece", "corridor piece", 3))]
_y5 = sh.table(4.85, 4.72, ["Space", "Nozzles", "L/min each", "2 open, 1 set", "9 open, 1 set", "9 open, 2 sets"], _rows, [2.15, 0.6, 0.75, 0.9, 0.9, 0.95], src_rows=[_e41] * 6, size=6.2, rowh=0.19, title="5  How many minutes the water lasts")
sh.t(4.85, _y5 - .16, f"9 open: or all, where a space has fewer. {_r41['R2']['base']} nozzles in the base. An ordinary listing asks for nine nozzles and 30 minutes (SRC-461).", size=6, role="ref", src=_e41)
notes(sh, 0.45, min(_y4, _y5) - 0.38, [
  ("Why high pressure: D-611 asks for drops of about 0.03 mm, the size proven at 34% oxygen. At the 16 bar planned before E-541 a nozzle makes drops of about 0.14 mm; at 40 to 80 bar about 0.035 mm (SRC-458, SRC-459).", _e41),
  ("Pressed air drives the water, not nitrogen: no inert gas may blow where crew wear filter masks (D-611). Each water bottle has a stop that shuts when it is empty. Without it the air of one set would lift the pressure in a corridor piece by about 116 kPa.", _e41),
  ("Why under G1 and G4: far apart, no gas bottle may stand in the cellar (D-513), and these rooms stay above 5 degC without power for 140 h on the Moon and 9 to 15 h on Mars (E-507, E-510). Lift a floor plate and a water panel to reach the bottles; their gauges are read at the hatch.", _e41),
  ("The corridor cools in hours without power. Below 5 degC its pipes are drained and stand dry; a nozzle that opens then gets water after about 15 s.", _e41),
  ("A pipe that breaks in a room: the crew shuts XV-WM-Gn by the door within 5 minutes, and enough is left for any other space.", _e41),
  ("Relief: every air bottle has a burst disc and the pipe behind the air regulator a relief valve, both into the growth room. One air bottle adds 2.6 kPa: with a fire 64.0 kPa, and the room's valves lift at 73.0 (D-620). Set pressures: HOLD 198.", _e41)], title="Notes", w=9.7, size=6.2)
sh.hold(15.55, 5.05, "Fire water: fire test in our air, nozzles, minutes, heat at the nozzles, fire review (E-541)", "OI-632")
save(sh, "D-621_Fire_water_sets_pipes_nozzles", holdpos=(11.35, 2.62), holdw=[0.6, 4.05, 0.62])
