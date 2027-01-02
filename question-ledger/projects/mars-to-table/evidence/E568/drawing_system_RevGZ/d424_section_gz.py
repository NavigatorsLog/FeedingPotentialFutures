# ---------------- D-424 (E-561): cables and trays of a growth room ----------------
from matplotlib.patches import Circle, Rectangle, Polygon
_e61 = ["E-561"]; _F61 = json.load(open("../E561/final_E561.json")); _L61 = json.load(open("../E568/layout568_held.json")); _L61["boxes"] = [b for b in _L61["boxes"] if b.get("rooms", 1) & 1]; _L61["tubes"] = [t for t in _L61["tubes"] if t.get("only", 1) & 1]; _W68 = json.load(open("../E568/weight568.json")); _J61 = json.load(open("../E561/judge_E561.json")); _J68 = json.load(open("../E568/judge568.json")); _M61 = json.load(open("../E561/mass_GS.json"))
sh = S("D-424"); sh.scale = "As noted"; head(sh, "Where every cable of a growth room runs, from the two cabinets beside the hatch to each lamp, fan, pump, heater, sensor, valve and machine, and what holds it (E-561, E-563, E-568). Drawn for G1; the valves at the hatch are mirrored in G2 and G4. Dimensions in m.")
_A = sh.ax; _RED, _BLU, _AMB, _GRY = "#b3261e", "#1f6fb2", "#d5782b", "#555555"; _TC = {"RO": _RED, "RU": _RED, "LO": _BLU, "LU": _BLU, "RW": _AMB, "LW": _AMB, "X": _AMB, "floor frame": _GRY}
# 1 across the room
_k = 1 / 1.55; _X = lambda x: 2.98 + x * _k; _Y = lambda y: 6.47 + y * _k
sh.t(0.45, 9.78, "1  Across the room, seen from the far end (1 in = 1.55 m)", size=8, weight="bold", role="ref")
_A.add_patch(Circle((_X(0), _Y(1.28)), 3.64 * _k, fc="#fbfbfa", ec="k", lw=1.1, zorder=1)); _A.add_patch(Rectangle((_X(-3.41), _Y(-.15)), 6.82 * _k, .15 * _k, fc="#8d949a", ec="k", lw=.5, zorder=2))
for s in (-1, 1):
    for a, b, ys in ((.53, 1.68, (.12, 1.24, 2.68)), (2.72, 3.26, (.12, 1.24))):
        for y in ys: _A.add_patch(Rectangle((_X(min(s * a, s * b)), _Y(y)), (b - a) * _k, .13 * _k, fc="#cfd8c8", ec="k", lw=.4, zorder=3))
        for y in ((1.07, 2.2, 4.03) if a < 1 else (1.07, 2.2)): _A.add_patch(Rectangle((_X(min(s * a, s * b)), _Y(y)), (b - a) * _k, .05 * _k, fc="#fff2a8", ec="k", lw=.4, zorder=3))
    _A.plot([_X(s * 1.105)] * 2, [_Y(0), _Y(4.46)], color="#777777", lw=1.3, zorder=2); _A.plot([_X(s * 3.30)] * 2, [_Y(0), _Y(2.24)], color="#777777", lw=1.1, zorder=2)
    for a, b in ((-.48, .48), (1.76, 2.67)): _A.add_patch(Rectangle((_X(s * a if s > 0 or a < 0 else -b), _Y(0)), (b - a) * _k, 2.03 * _k, fc="none", ec="#3c8c46", lw=.7, ls=(0, (5, 3)), zorder=2))
    _A.plot([_X(s * .75 + (1.757 - .75) * s * t) for t in (0, 1)] + [_X(s * 3.52 * math.cos(math.radians(q))) for q in range(60, 9, -5)], [_Y(4.33)] * 2 + [_Y(1.28 + 3.52 * math.sin(math.radians(q))) for q in range(60, 9, -5)], color=_AMB, lw=1.6, ls=(0, (3, 1.5)), zorder=6)
_TR = [("RO", .75, 4.33, .15, .05), ("LO", -.75, 4.33, .10, .05), ("RW", 3.47, 1.93, .05, .10), ("LW", -3.47, 1.93, .05, .05), ("RU", 1.92, -.94, .05, .05), ("LU", -1.62, -1.27, .05, .05)]
for n, x, y, w, h in _TR: _A.add_patch(Rectangle((_X(x) - max(w, .11) * _k / 2, _Y(y) - max(h, .09) * _k / 2), max(w, .11) * _k, max(h, .09) * _k, fc=_TC[n], ec="k", lw=.6, zorder=8))
for n, s, tx, ty, ha in (("RO", "RO", 1.25, 4.62, "left"), ("LO", "LO", -1.25, 4.62, "right"), ("RW", "RW", 3.05, 2.42, "right"), ("LW", "LW", -3.05, 2.42, "left"), ("RU", "RU", 2.35, -.98, "left"), ("LU", "LU", -2.05, -1.28, "right")):
    _t = next(q for q in _TR if q[0] == n); _A.plot([_X(_t[1]), _X(tx)], [_Y(_t[2]), _Y(ty)], color=_GRY, lw=.55, zorder=9); sh.t(_X(tx), _Y(ty), s, size=7, weight="bold", ha=ha, va="center", role="ref", src=_e61, zorder=10)
sh.t(_X(0), _Y(1.2), "aisle", size=6, ha="center", role="ref"); sh.t(_X(0), _Y(3.55), "the curve feeds\nthe wall strips\nnear the hatch", size=6, ha="center", va="center", role="ref", src=_e61); sh.t(_X(0), _Y(-1.55), "tanks and pumps", size=6, ha="center", role="ref")
sh.t(0.45, 4.86, "Red: section A. Blue: section B. Orange: lamps and harvest cell. Yellow: lamps. Dashed green: room for people.", size=6, role="ref")
# 2 and 3 along the room, each half seen from the middle
def _along(x0, y0, side, title, k=1 / 2.95):
    X = lambda z: x0 + (z + 8.1) * k; Y = lambda y: y0 + (y + 1.75) * k; sh.t(x0, Y(4.95) + .10, title, size=8, weight="bold", role="ref")
    _A.add_patch(Rectangle((X(-8.0), Y(-.15)), 15.7 * k, .15 * k, fc="#8d949a", ec="none", zorder=2)); _A.plot([X(-6.83), X(6.83)], [Y(4.84)] * 2, color="k", lw=.8, zorder=2); _A.add_patch(Rectangle((X(-7.94), Y(0)), .51 * k, 1.9 * k, fc="#ffffff", ec="k", lw=.7, zorder=3)); _A.add_patch(Rectangle((X(7.03), Y(0)), .5 * k, 1.95 * k, fc="#e7ebee", ec="k", lw=.6, zorder=3))
    for a, b in ((-6.2, -1.4), (1.4, 6.2)):
        for y in (.12, 1.24, 2.68): _A.add_patch(Rectangle((X(a), Y(y)), (b - a) * k, .10 * k, fc="#cfd8c8", ec="none", zorder=2))
        for y in (1.07, 2.2, 4.03): _A.add_patch(Rectangle((X(a), Y(y)), (b - a) * k, .05 * k, fc="#fff2a8", ec="#b59b2a", lw=.3, zorder=2))
    _A.add_patch(Rectangle((X(-1.37), Y(1.55)), 2.74 * k, 1.25 * k, fc="none", ec="#3c8c46", lw=.7, ls=(0, (5, 3)), zorder=2)); sh.t(X(0), Y(2.1), "robot", size=6, ha="center", role="ref")
    for b in _L61["boxes"]:
        c, h = b["c"], b["h"]
        if b["role"] in ("power", "signal") or c[0] * side < .05 and b["id"] != "X": continue
        if b["ax"]: a_ = np.array(b["ax"]); h = list(np.abs(a_.T) @ np.array(h))
        col = {"tray": _TC.get(b["id"], _GRY), "hold": "#8d949a", "panel": _AMB}[b["role"]]; _A.add_patch(Rectangle((X(c[2] - h[2]), Y(c[1] - h[1])), max(2 * h[2] * k, .006), max(2 * h[1] * k, .006), fc=col, ec="none", zorder=6 if b["role"] == "tray" else 5))
    for t in _L61["tubes"]:
        P = np.array(t["P"]); 
        if P[-1][0] * side < -.01 and not ("curtain 0.40" in t["id"] and side > 0): continue
        if "curtain 0.40" in t["id"] and side < 0: continue
        _A.plot([X(p[2]) for p in P], [Y(p[1]) for p in P], color=_BLU if t["role"] == "signal" and False else "#222222" if t["role"] == "power" else "#6a8fb0", lw=1.1 if t["role"] == "power" else .7, zorder=7)
    return X, Y
_X2, _Y2 = _along(5.35, 7.33, 1, "2  The side of the normal supply and section A (1 in = 2.95 m)"); _X3, _Y3 = _along(5.35, 4.60, -1, "3  The side of section B")
for X, Y, L in ((_X2, _Y2, (("cabinet: normal\nand A", -7.3, .6, "left"), ("fan A, heater", 6.95, 3.3, "right"), ("harvest panel", -.25, 1.2, "center"), ("RU", -3.0, -1.15, "center"), ("RO", -4.4, 4.55, "center"), ("RW", -2.0, 1.72, "center"))), (_X3, _Y3, (("cabinet: B", -7.3, .6, "left"), ("fan B", 6.95, 3.3, "right"), ("LU", -3.0, -1.5, "center"), ("LO", -4.4, 4.55, "center"), ("LW", -2.0, 1.72, "center")))):
    for s, z, y, ha in L: sh.t(X(z), Y(y), s, size=6, ha=ha, va="center", role="ref", src=_e61, zorder=12)
# tables
_C = {r: {c["what"]: c for c in _F61["rooms"][r]["circuits"]} for r in ("G1", "G2", "G3", "G4")}
def _row(n, *w):
    o = [n]
    for r in ("G1", "G2", "G3", "G4"): q = [_C[r][x] for x in w]; a = sorted({(c["breaker"], int(c["AWG"])) for c in q}); o.append(f"{a[-1][0]} A, {a[-1][1]}")
    o.append(f"{max(_C[r][x]['drop'] for r in _C for x in w):.1f}"); return tuple(o)
_mid = [f"LED {s} mid {h} {y}" for s in ("left", "right") for h in ("near", "far") for y in (1, 2, 4)]; _wal = [f"LED {s} out {h} {y}" for s in ("left", "right") for h in ("near", "far") for y in (1, 2)]; _ew = [f"LED {s} end far {y}" for s in ("left", "right") for y in (1, 2)]
_rows = [_row("12 cables to the middle racks, 2 lamps each", *_mid), _row("8 cables to the racks at the walls, 1 lamp each", *_wal), _row("4 cables to the racks at the far end, 1 lamp each", *_ew), _row("Fan FN-Gn-A or -B", "FN-Gn-A", "FN-Gn-B"), _row("Coolant pump P-CW-Gn-A or -B", "P-CW-Gn-A", "P-CW-Gn-B"), _row("Plant food pump P-NS-Gn-A or -B", "P-NS-Gn-A", "P-NS-Gn-B"), _row("Heater HTR-Gn, each of 3 stages", "HTR-Gn stage 1"), _row("Trace heat HTT-Gn", "HTT-Gn"), _row("Condensate, dosing, water panels, UV, ethylene fan", "P-CD-Gn", "P-DOS-Gn", "P-TM-Gn", "UV-CD-Gn", "UV-TM-Gn", "FN-TC-Gn"), _row("Harvest cell panel PNL-HV-Gn", "PNL-HV-Gn")]
_y = sh.table(10.95, 9.62, ["Breaker, copper (AWG); largest of each row", "G1", "G2", "G3", "G4", "Drop (%)"], _rows, [2.62, .66, .66, .66, .66, .50], src_rows=[_e61] * len(_rows), size=5.9, rowh=.165, title="4  Cables behind the cabinets")
_T4 = {k: max(_F61["rooms"][r]["trays"][k]["share"] for r in _C) for k in _F61["rooms"]["G1"]["trays"]}; _n = _F61["rooms"]["G4"]["trays"]
_tt = [("RO", "300, then 150", "middle lamps of its side, fan A, heater, air sensors", f"{100 * max(_T4['RO'], _T4['RO head']):.0f}"), ("LO", "100", "middle lamps of its side, fan B, second air sensors, methane", f"{100 * (_T4['LO'] + .2 / 30):.0f}"), ("RW", "100", "wall and end lamps, harvest cell, third sensors, CO", f"{100 * (_T4['RW'] + .2 / 30):.0f}"), ("LW", "50", "wall and end lamps", f"{100 * _T4['LW']:.0f}"), ("RU", "50", "pumps A, coolant sensors A", f"{100 * _T4['RU']:.0f}"), ("LU", "50", "pumps B, plant food sensors, small pumps", f"{100 * _T4['LU']:.0f}")]
_y = sh.table(10.95, _y - .40, ["Tray", "Width (mm)", "Carries", "Filled, at most (%)"], _tt, [.55, .95, 3.06, 1.20], src_rows=[_e61] * 6, size=5.9, rowh=.165, title="5  Trays: ladder, aluminium, a metal wall between power and signals")
_to = _F61["totals"]; _kg = lambda a: " ; ".join(f"{_F61['rooms'][r]['kg'][a]:.0f}" for r in _C)
_y = sh.table(10.95, _y - .40, ["In numbers", "Value"], [("Power cable; signal cable in a room, with 20% to spare", "1.0 km; 1.5 km"), ("Power cables, G1 to G4 (kg)", _kg("power cables")), ("Signal cables; trays with hangers, each room (kg)", f"{_F61['rooms']['G1']['kg']['signal cables']:.0f}; {_F61['rooms']['G1']['kg']['trays and hangers']:.0f}"), ("Clips on short bars, and channels, each room", f"{_W68['G1']['clips']} or 69; 9; {_W68['G1']['bars_and_channels_kg'] + _W68['G1']['clips_kg'] + _W68['fan channels, every room, kg']:.0f} kg"), ("Light lost when one cable fails, at most", f"1/16 of the room's"), ("Heat in all room cables, average; worst hour (kW)", f"{_to['loss_kW']['average'][0]:.2f} to {_to['loss_kW']['average'][1]:.2f}; {_to['loss_kW']['worst_hour']:.2f}"), ("Nearest distance to anything else, all four rooms (mm)", f"{min(_J68[r]['nearest_mm'] for r in _C):.0f}"), ("Ends above 2.2; all reached with step or pole (D-426)", "5 places; 13 before E-563")], [3.56, 2.20], src_rows=[_e61] * 3 + [["E-568"]] + [_e61] * 4, size=5.9, rowh=.165, title="6  Worked out")
notes(sh, 0.45, 4.55, [("What keeps a room alive is there twice. Section A lies in RO and RU, section B in LO and LU, 1.5 apart or more; only at a pair of pumps and above the hatch do they come closer. So one burnt tray stops one half at most. Of three sensors that vote, each lies in another tray.", _e61 + ["DR-70", "DR-240"]),
 ("The loads with two supplies (heater, controller, small pumps) take section B or A across the hatch in two pipes of their own, 0.35 apart, to the diode OR in the other cabinet.", _e61 + ["D-210"]),
 ("Copper is chosen for weight and heat together (k = 0.156 t a kW). Heater and harvest cell keep the smallest size that passes, because they seldom run at full.", _e61), ("Cables: copper with PTFE and polyimide (D-805), a plug at every end (DR-219). Through the floor under the cabinets each tray has a frame with a fire seal.", _e61 + ["DR-219"]),
 ("The lamp drivers sit in the right-hand cabinet, so lamp cables carry their output, up to 108 V: at most 2.7% is lost on the way. Who reaches which plug: D-426.", ["E-563", "D-426"]), ("Every cable is held at least every 1.15: by its tray, or by a clip on a short bar to rack, wall, cabinet or floor beam. Where nothing stands near, it lies in a channel. Above the hatch three run in metal pipes, held every 2.5. The cables of the end lamps cross 2.19 up, so that a person can walk in to the valves behind the end racks.", ["E-568", "DR-247"])], w=4.7, size=6.1)
resolved_new(sh, "Growth rooms: a way to reach lamps, trays and sensors 2.2 to 4.6 m above the floor (E-561)", "(E-563): plugs brought down, steps, pole; see D-426")
save(sh, "D-424_Cables_and_trays_of_a_growth_room", holdpos=(0.45, 1.30), holdw=[0.6, 5.0, 0.62])
