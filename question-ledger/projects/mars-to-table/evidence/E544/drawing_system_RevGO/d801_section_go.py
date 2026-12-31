# ---------------- D-801 (E-484, DR-198): build and start-up sequence ----------------
sh = S("D-801"); sh.scale = "Not to scale"; head(sh, "How phase 1 (G1, G2, C1 and two corridor pieces) goes from the first cargo landing to a base that has run empty for 14 days. Step times are planning guesses (E-484); sequence for Mars, same order on the Moon.")
E484 = json.load(open("../E484/results_E484.json")); A484 = json.load(open("../E484/results_E484_A3.json")); _e = ["E-484"]; _A = sh.ax
_TK = {t["id"]: t for t in E484["tasks"]}; _ord = [t["id"] for t in E484["tasks"]]; _row = {a: (b, c) for a, b, c in E484["D_rows_middle"]}
_row = {a: (b, c) for a, b, c in json.load(open("../E484/results_E484_A4.json"))["rows_middle"]}   # A1: heat before the leak hold; A2: 22 days for it; A4: eight diggers
_ord.remove("U4"); _ord.insert(_ord.index("U3"), "U4")
_nm = {"K1": "Site kit lands and is checked: crane, carriers, diggers", "K2": "Survey, mark out, look for buried rock", "K3": "Grade and pack the beds", "P1": "Two reactors set 3 km out", "P2": "Two cables laid; converter station set", "P3": "Cable tests; reactors load tested", "S1": "Two corridor pieces carried 2 km and set", "S2": "Corridor pieces joined; leak check", "X1": "Crossover XO-01 joined; leak check", "H1": "Far end: hatch and surface lock", "T1": "Insulation over every shell", "T2": "Emergency radiator RAD-EM out and joined", "T3": "Soil cover, 0.5 m, in bags", "U1": "Pressure raised in steps; relief valves proved", "U2": "Safety system SIS-01: every trip tried", "U4": "Heat on, still in nitrogen", "U3": "Leak hold, room by room", "U5": "First air: oxygen in steps; air proven", "U6": "First water: loops, tanks, panels", "U7": "Lights, fans, pumps, room by room", "U8": "Whole base runs empty for 14 days"}
for _m in ("C1", "G1", "G2"): _nm.update({_m + "a": f"{_m}: first half carried 2 km and set", _m + "b": f"{_m}: second half brought up to it", _m + "c": f"{_m}: 24 m joint bolted and sealed; leak check", _m + "d": f"{_m}: joined to the corridor; leak check", _m + "e": f"{_m}: power, pipes, ducts, data connected"})
_c = {"yes": "#1e8449", "partly": "#b7950b", "study": "#2e86c1", "no": "#c0392b"}
_x0, _k, _y0, _dy = 4.05, 0.0091, 9.52, 0.153; _yb = _y0 - _dy * (len(_ord) - 1) - 0.1
sh.t(0.45, 9.92, "1  The build, day by day (middle guess, eight diggers)", size=8, weight="bold", role="ref")
for _d in range(0, 501, 100): _A.plot([_x0 + _d * _k] * 2, [_yb, _y0 + 0.1], color="#d5d8dc", lw=0.6, zorder=1); sh.t(_x0 + _d * _k, _y0 + 0.17, f"day {_d}" if _d == 0 else f"{_d}", size=6, ha="center", role="ref")
for _i, _id in enumerate(_ord):
    _y = _y0 - _i * _dy; _a, _b = _row[_id]; sh.t(0.45, _y, _nm[_id], size=6, va="center", role="label", src=_e)
    _A.add_patch(Rectangle((_x0 + _a * _k, _y - 0.045), max((_b - _a) * _k, 0.03), 0.09, fc=_c[_TK[_id]["shown"]], ec="none", zorder=4)); sh.t(_x0 + _b * _k + 0.05, _y, f"{_a} to {_b}", size=6, va="center", role="label", src=_e, zorder=5, bbox=dict(fc="white", ec="none", pad=0.5) if _id == "T3" else None)
for _d, _t, _col in ((354, "30% to spare", "#7f8c8d"), (505, "crew launches", "#922b21")): _A.plot([_x0 + _d * _k] * 2, [_yb, _y0 + 0.1], color=_col, lw=1.2, ls="--" if _d == 354 else "-", zorder=2); sh.t(_x0 + _d * _k, _yb - 0.13, f"day {_d}: {_t}", size=6, ha="right", role="label", src=_e)
_xl = 6.98; _A.add_patch(Rectangle((_xl - 0.06, 8.42), 1.6, 0.86, fc="white", ec="none", zorder=3))
sh.t(_xl, 9.17, "Shown by a machine?", size=6.5, weight="bold", role="ref")
for _i, (_q, _t) in enumerate((("yes", "yes, in some form"), ("partly", "part of it"), ("study", "on paper only"), ("no", "not at all"))): _A.add_patch(Rectangle((_xl, 8.97 - _i * 0.15), 0.18, 0.09, fc=_c[_q], ec="none", zorder=4)); sh.t(_xl + 0.25, 9.015 - _i * 0.15, f"{_t}: {E484['E_count'][_q]} steps", size=6, va="center", role="label", src=_e)
# ---- 2 order of the pieces
_s = 0.078; _px, _py = 0.75, 2.02
sh.t(0.45, 3.72, "2  Order of the pieces", size=8, weight="bold", role="ref")
_VS = {"C1": (4.35, 1, SZ["commons"]["overall_len"]), "G2": (13.05, 1, SZ["growth"]["overall_len"]), "G4": (21.75, 1, SZ["growth"]["overall_len"]), "G1": (4.35, -1, SZ["growth"]["overall_len"]), "G3": (13.05, -1, SZ["growth"]["overall_len"])}
_no = {"C1": (3, 5), "G2": (4, 6), "G1": (7, 8)}
for _i in range(3): _A.add_patch(Rectangle((_px + _i * 8.7 * _s, _py - 1.72 * _s), 8.7 * _s, 3.44 * _s, fc="#d6eaf8" if _i < 2 else "white", ec="#1f618d", lw=1.0, ls="-" if _i < 2 else "--", zorder=4)); sh.t(_px + (_i + 0.5) * 8.7 * _s, _py, str(_i + 1) if _i < 2 else "", size=7, weight="bold", ha="center", va="center", role="label", src=_e)
for _g, (_vx, _sg, _L) in _VS.items():
    _ya = _py + _sg * 2.035 * _s; _p1 = _g in _no
    for _h in (0, 1):
        _A.add_patch(Rectangle((_px + (_vx - 3.85) * _s, _ya + (_sg * _h * _L / 2 * _s if _sg > 0 else -(_h + 1) * _L / 2 * _s)), 7.7 * _s, _L / 2 * _s, fc="#d5f5e3" if _p1 else "white", ec="#1e8449" if _p1 else "#7f8c8d", lw=1.0, ls="-" if _p1 else "--", zorder=3))
        if _p1: sh.t(_px + _vx * _s, _ya + _sg * (_h + 0.5) * _L / 2 * _s, f"{_no[_g][_h]}", size=7, weight="bold", ha="center", va="center", role="label", src=_e)
    sh.t(_px + _vx * _s, _ya + _sg * (_L * _s + 0.08), _g, size=6.5, weight="bold", ha="center", va="center", role="ref")
_yn = notes(sh, 3.15, 3.72, [
  ("The corridor flies as three 8.7 m pieces, one for each segment, joined at 8.7 and 17.4 m. Two 13.05 m pieces would have put the joint in the middle of two doorways.", _e),
  ("Room halves are lowered open end down, laid on their sides on the carrier, taken 2 km from the pad (D-401, D-403), and drawn together on the bed. Numbers show the order; dashed pieces come later. Building the pad itself comes first and is not in these days (D-401, D-403).", ["DR-39", "E-484"]),
  ("Racks, lights and fans fly inside the halves (DR-39). Pipes, ducts, cables and data cross each doorway on site.", ["DR-39"]),
  ("The lowest three rows of bags go down first, as a kerb; then the bed behind them; then the room (E-546). After that, soil on both sides of a room together, never one side more than 0.5 m ahead (D-802).", ["E-498", "E-499", "E-546"]),
  ("Whether this fits before the crew launches is not settled: 269 days at the middle guess, 552 if every step is slow. With four diggers it would be 387 and 787.", _e),
  ("Robots must do every step before anyone lands (DR-107). No step goes to robots on Mars until it has been done on the Earth twin and on the Moon (DR-198).", ["DR-107", "DR-198"]), ("First crops: sow wheat every 10 days, not every 7. In week 5 read how much CO2 it takes up and stop sowing at the area the grain needs; weigh the first harvest. Otherwise the CO2 store can run dry (E-526, DR-213).", ["E-526", "DR-213"])], w=5.55, size=6.2)
sh.hold(3.15, _yn - 0.12, "Robots joining, sealing and connecting the pieces, or a crew that does it (E-484)", "OI-587"); sh.t(3.68, _yn - 0.12, "who builds it", size=6, role="ref", va="center")
# ---- 3 first start
_rx = 9.25
y = sh.table(_rx, 9.75, ["", "Step", "Go when", "Number from"], [
  ("1", "Power: cables, converter, reactors", "every test passed before energising", "none yet, OI-485"), ("2", "Pressure up in steps, gas only", "relief lifts at 73.0 kPa; shell holds 75.0 kPa", "D-611"), ("3", "Safety system, every trip tried", "all 14 trips act at their set points", "D-612, OI-582"),
  ("4", "Heat on, still in nitrogen", "all water lines above 0 degC; heater on at 16.0 degC", "D-612, D-321"), ("5", "Leak hold, 11 days, two rounds", "at most 0.23 kg a day (planning)", "E-484"), ("6", "Oxygen in, in steps", "56.5 kPa and 34%, or 66.2 kPa and 28.5%", "D-611"),
  ("7", "Air proven before anyone breathes it", "trace gases under NASA limits", "none yet, OI-312"), ("8", "Water in; loops filled; quality", f"reserve tank {_R185['reserve_tank_m3'] * 800:.0f} to 595 L, nutrient tanks 225 to 265 L", "D-301"), ("9", "Lights, fans, pumps by room", "21 degC held at full light; load shed tried", "D-600, D-321"), ("10", "Runs empty for 14 days", "GREEN for 14 days, one planned fault a day", "E-444")],
  [0.28, 2.3, 3.05, 1.45], src_rows=[["E-484", "D-611"]] * 10, size=6.2, rowh=0.17, title="3  The first start: no step begins until the one above is a go")
sh.hold(_rx, y - 0.14, "Allowed leak rate and leak test for each vessel (E-484)", "OI-586"); sh.t(_rx + 0.55, y - 0.14, "leak limit. Heat comes before the leak hold, because a cooling room looks like a leaking one.", size=6, role="ref", va="center")
_a1 = E484["A1"]; _yn2 = {True: "NASA study covers it", False: "nothing covers it"}
y = sh.table(_rx, y - 0.62, ["Piece", "Mass (t)", "Moon (kN)", "Mars (kN)", "Crane, Moon", "Crane, Mars"], [(_l, f1(_a1[_q]["t"]), f1(_a1[_q]["kN_Moon"]), f1(_a1[_q]["kN_Mars"]), "studied" if _a1[_q]["Moon"] else "none found", "studied" if _a1[_q]["Mars"] else "none found") for _l, _q in (("Growth room half, racks in", "growth half, racks in"), ("Commons half, fitted", "commons half, fitted"), ("Corridor piece, 8.7 m", "corridor piece, 8.7 m"), ("Reactor unit", "reactor unit"))], [2.0, 0.8, 0.95, 0.95, 1.15, 1.15], src_rows=[_e] * 4, size=6.2, rowh=0.17, title="4  What has to be lifted (weight before 25% margin)")
sh.hold(_rx, y - 0.14, "Lander offload, crane and carrier for room halves and reactors (E-484)", "OI-585"); sh.t(_rx + 0.55, y - 0.14, "lander, crane and carrier", size=6, role="ref", va="center")
_B = E484["B"]["phase 1"]; _B3 = A484["phase 1"]; _C = E484["C"]["phase 1"]
y = sh.table(_rx, y - 0.62, ["Phase 1 needs", "Amount", "Note"], [("Soil in bags against the shells", f"{f0(_B3['bags_m3'])} m3, {f0(_B3['bags_t'])} t", f"{_B3['days_8_diggers']} days with eight diggers at 2.7 t a day, half of each day"), ("Soil for beds 6 m wide", "102 m3, 153 t", "14 more days: 283 at the middle guess, not 269 (E-501)"), ("Soil from the bed out to the kerb", "93 m3, 140 t", "13 more days: 296 (E-546)"), ("The same cover as a mound", f"{f0(_B['mound_m3'])} m3", "about six times as much"), ("Oxygen, first fill", "0.58 to 0.59 t", "flown or made there: open, OI-588"), ("Nitrogen, first fill", "1.00 to 1.27 t", "test G1 and G2 first, then pass the gas on"), ("Water, first fill", "about 10 t", "tanks, thermal-mass panels, loops (DR-134)")], [1.95, 1.4, 3.75], src_rows=[_e, ["E-501"], ["E-546"], _e, _e, _e, _e], size=6.2, rowh=0.17, title="5  Soil, air and water")
sh.hold(_rx, y - 0.14, "Soil bags on the shells: holding, load on insulation, digging rate (E-484)", "OI-589"); sh.t(_rx + 0.55, y - 0.14, "soil bags: see D-802", size=6, role="ref", va="center"); sh.hold(_rx + 2.2, y - 0.14, "What the rooms and corridor stand on: packed beds, steel stands (E-484)", "OI-590"); sh.t(_rx + 2.75, y - 0.14, "rooms on packed beds (D-802), corridor on stands 2.13 m high (planning)", size=6, role="ref", va="center")
save(sh, "D-801_Build_and_start_up_sequence", holdpos=(9.25, 3.35), holdw=[0.65, 5.2, 0.75], keypos=(9.25, 1.9), keycols=1, keycolw=3.0)

