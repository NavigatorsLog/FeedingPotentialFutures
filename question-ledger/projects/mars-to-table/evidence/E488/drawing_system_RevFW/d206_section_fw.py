# ---------------- D-206 Main board and essential bus locations, fire zones (DR-58, E-151) ----------------
_R = json.load(open("../E151/results_E151.json")); _RA = json.load(open("../E151/asdrawn_C.json"))["options"]["C_as_drawn"]; _IA = json.load(open("../E151/asdrawn/inputs_frozen.json"))
_FZ = json.load(open("../E151/fire_C_as_drawn.json")); _s = ["E-151"]
sh = S("D-206"); sh.scale = "As noted"
head(sh, "Where the main board MDP-01, the transfer switches and the essential buses sit in the spine, and why: one fire must not cut both essential buses off from a growth room (DR-58).")
_K = 0.33; _X0 = 0.9; _YC = 7.55; _rr = _IA["spine"]["r_room_m"]; _hw = _rr * _K; _Lsp = _IA["spine"]["len_m"]
_px = lambda m: _X0 + m * _K
# spine outline and bulkheads
sh.ax.add_patch(Rectangle((_X0, _YC - _hw), _Lsp * _K, 2 * _hw, fc="#f4f6f7", ec="k", lw=1.2, zorder=3))
for _xm, _tg in ((8.7, "HT-SP-02"), (17.4, "HT-SP-03")):
    sh.ax.plot([_px(_xm), _px(_xm)], [_YC - _hw, _YC + _hw], color="k", lw=2.2, zorder=5)[0].set_gid("section"); sh.t(_px(_xm) + 0.06, _YC + 0.22, _tg, size=6, ha="left", va="center", role="tag")
sh.t(_X0 - 0.05, _YC + 0.02, "HT-SP-01", size=6, ha="right", va="center", role="tag"); sh.t(_X0 - 0.05, _YC - 0.14, "habitat end", size=6, ha="right", va="center", role="ref")
sh.t(_px(_Lsp) + 0.05, _YC + 0.02, "HT-SP-04", size=6, ha="left", va="center", role="tag"); sh.t(_px(_Lsp) + 0.05, _YC - 0.14, "far end", size=6, ha="left", va="center", role="ref")
# modules (stubs) and fire-zone labels
_MW = 7.7 * _K
for _g, _xm, _top in (("C1", 4.35, True), ("G2", 13.05, True), ("G4", 21.75, True), ("G1", 4.35, False), ("G3", 13.05, False)):
    _y = _YC + _hw + 0.1 if _top else _YC - _hw - 0.75
    sh.ax.add_patch(Rectangle((_px(_xm) - _MW / 2, _y), _MW, 0.65, fc="white", ec="#555555", lw=0.9, ls="--", zorder=2)); sh.t(_px(_xm), _y + (0.42 if _top else 0.2), _g, size=8, weight="bold", ha="center", role="tag")
for _z, (_a, _b) in _IA["segments"].items():
    sh.t(_px((_a + _b) / 2), _YC + _hw + 1.0, f"fire zone {_z}", size=6.5, weight="bold", ha="center", role="ref")
# cabinets to scale (plan), one wall each
_CAB = [("MDP-01", 1.0, 3.35, True, "#d6eaf8"), ("ATS-01, ESB-01", 6.525 - 1.626 / 2, 6.525 + 1.626 / 2, False, "#d5f5e3"), ("ATS-02, ESB-02", 23.925 - 1.626 / 2, 23.925 + 1.626 / 2, False, "#fdebd0")]
for _tg, _a, _b, _top, _fc in _CAB:
    _d = (0.965 if _tg == "MDP-01" else 1.219) * _K
    _in = (_rr - (_rr ** 2 - (2.286 - 1.08) ** 2) ** 0.5) * _K   # E-488: the cabinet back stands where the section puts it, about 0.54 m in from the shell line (E-478)
    _y = _YC + _hw - _in - _d if _top else _YC - _hw + _in
    sh.ax.add_patch(Rectangle((_px(_a), _y), (_b - _a) * _K, _d, fc=_fc, ec="k", lw=1.0, zorder=4))
    if _top: sh.t(_px((_a + _b) / 2), _y + _d / 2, _tg, size=6, weight="bold", ha="center", va="center", role="tag")
    else:
        for _j, _part in enumerate(_tg.split(", ")): sh.t(_px((_a + _b) / 2), _y + _d - 0.16 - 0.1 * _j, _part, size=6, weight="bold", ha="center", va="center", role="tag")
# supply routes (schematic along the spine axis)
def _route(xa, xb, y, col, tg, lab_x, below=False):
    sh.ax.plot([_px(xa), _px(xb)], [y, y], color=col, lw=1.4, zorder=6); sh.t(_px(lab_x), y - 0.035 if below else y + 0.035, tg, size=6, ha="center", va="top" if below else "bottom", role="tag", color=col)
_route(0.0, 2.175, _YC + 0.12, "#1f618d", "", 1.1, below=True); sh.t(_px(0.1), _YC + 0.41, "E-HAB-01", size=6, role="tag", color="#1f618d")
_route(0.0, 6.525, _YC - 0.31, "#196f3d", "E-BKP-01", 1.6)
_route(2.175, 23.925, _YC - 0.03, "#7d3c98", "E-ATS-02", 15.2)
_route(23.925, _Lsp, _YC - 0.31, "#b9770e", "E-BKP-02", 25.5)
sh.t(_X0, _YC - _hw - 1.05, f"Plan of the spine to scale (1 in = {f2(1 / _K)} m); modules dashed; cabinets drawn where the section puts them, on one wall; coloured lines are the supply routes, drawn on the axis for clarity.", size=6, role="ref", src=_s)
# cross-section (scale 1 in = 1.1 m)
_S2 = 0.9; _cx, _cy = 11.75, 7.7; _h = 1.08; _r = _rr
import math as _m
_th = [i / 200 * 2 * _m.pi for i in range(201)]
sh.ax.plot([_cx + _r * _S2 * _m.cos(t) for t in _th], [_cy + _r * _S2 * _m.sin(t) for t in _th], color="k", lw=1.2, zorder=4)
_W = _m.sqrt(_r * _r - _h * _h); _yf = _cy - _h * _S2
sh.ax.plot([_cx - _W * _S2, _cx + _W * _S2], [_yf, _yf], color="k", lw=1.4, zorder=4)
_H, _dd = 2.286, 0.965; _xb = min(_W, _m.sqrt(_r * _r - (_H - _h) ** 2)); _xf = _xb - _dd
sh.ax.add_patch(Rectangle((_cx + _xf * _S2, _yf), _dd * _S2, _H * _S2, fc="#d6eaf8", ec="k", lw=1.0, zorder=5))
sh.ax.add_patch(Rectangle((_cx + (_xf - 0.9) * _S2, _yf), 0.9 * _S2, 2.0 * _S2, fc="none", ec="#922b21", lw=0.9, ls="--", zorder=5))
sh.t(_cx + (_xf + _dd / 2) * _S2, _yf + _H * _S2 / 2, "MDP-01", size=6, weight="bold", ha="center", va="center", role="tag", rotation=90)
sh.t(_cx + (_xf - 0.45) * _S2, _yf + 1.0 * _S2, "working", size=6, ha="center", va="center", role="ref"); sh.t(_cx + (_xf - 0.45) * _S2, _yf + 0.82 * _S2, "space", size=6, ha="center", va="center", role="ref")
sh.t(_cx, _cy + _r * _S2 + 0.12, "Section across the spine, 1 in = 1.1 m", size=6.5, weight="bold", ha="center", role="ref")
_sec = [("Room circle (m)", f2(2 * _r)), ("Floor below the axis, allowed range (m)", "0.94 to 1.23"), ("Floor drawn at (m)", f2(_h)),
        ("MDP-01 stand-in depth and height (m)", "0.97, 2.29"), ("ATS with ESB stand-in depth and height (m)", "1.22, 2.29"), ("Working space in front, depth and height (m)", "0.90, 2.00")]
ys = sh.table(13.45, _cy + _r * _S2 + 0.05, ["Section check (NEC 110.26)", "Value"], _sec, [2.4, 0.75], src_rows=[_s] * 6, size=6.0, rowh=0.158, title=None)
# options table
_lab = {"A": "control", "B": "", "C": "", "D": "", "F": ""}
def _r2(v): return "pass" if v["R2"]["pass_"] else f"fails ({len(v['R2']['rooms_lost'])} room-zone cases)"
def _r3(v):
    bad = [k for k, f in v["R3"]["cabinets"].items() if not f["pass"]]
    return "pass" if not bad else ("MDP-01 too long" if bad == ["MDP"] else "MDP-01 too long; C1 too full")
_rows = []
for k, v in _R["options"].items():
    o = v["option"]; _rows.append((k + (" (control)" if k == "A" else ""), o["MDP"], o["ESB2"], o["BKP2_entry"], "pass" if v["R1"]["pass_"] else "fails", _r2(v), _r3(v), f1(v["R4_kg"])))
o = _RA["option"]; _rows.append(("C as drawn (chosen)", o["MDP"], o["ESB2"], o["BKP2_entry"], "pass", _r2(_RA), "pass with HOLD", f1(_RA["R4_kg"])))
yo = sh.table(0.45, 5.35, ["Option", "MDP-01 and ESB-01", "ESB-02", "Second backup feed enters", "Cables (3% path)", "One fire (R2)", "Cabinets fit", "Aluminium (kg)"], _rows,
              [1.3, 1.15, 0.6, 1.5, 1.0, 1.75, 1.75, 0.85], src_rows=[_s] * len(_rows), size=6.0, rowh=0.158, title=f"Layouts checked (E-151 comparison, earlier crop plan; D-205 now gives {f1(AL_KG)} kg of aluminium for C)")
_eb = [("Main: MasterPact NW dc, three-pole", "4000 A, 0.44 m wide"), ("Bus feeders: two MasterPact NW dc", "1600 A, 0.44 m wide"), ("Module feeders: six ComPacT NSX dc", "to 630 A, 0.19 m wide"), ("Estimated lineup length (m)", "1.86 stacked (2.50 not)")]
sh.table(13.45, 7.65, ["MDP-01 breakers (E-152, E-488)", "Each"], _eb, [1.95, 1.2], src_rows=[["E-152", "E-488"]] * 4, size=6.0, rowh=0.158, title=None)
_frows = [(r["zone"], "live" if r["ESB01_live"] else "lost", "live" if r["ESB02_live"] else "lost", ", ".join(r["fed"]) or "none", ", ".join(r["inside_or_hatch_in_zone"]) or "none") for r in _FZ]
yf = sh.table(11.0, 5.35, ["Fire in", "ESB-01", "ESB-02", "Growth rooms still fed", "Room or its hatch in the fire"], _frows, [0.55, 0.5, 0.5, 1.15, 1.6], src_rows=[_s] * len(_frows), size=6.0, rowh=0.158, title="One fire, chosen layout")
yn = notes(sh, 0.45, yo - 0.3, [
    ("Rule: after one fire in any spine segment or module, every growth room whose hatch is outside that fire keeps at least one live essential feeder. It follows the separate ride-through bays EB-01 and EB-02 (D-610, D-620).", _s),
    ("With both backup feeds entering at the habitat end, one fire in the first spine segment (SP1) cuts G2, G3 and G4 (layouts A, B and F). Only a second backup feed through the far-end connector passes.", _s),
    ("Cabinets stand on one wall only: two facing cabinets would leave about 0.4 m, under the 0.9 m working space, so ESB-01 sits in the second wall run of segment 1. Every wall run is 2.35 m, keeping 1.0 m clear each side of each hatch.", _s),
    ("Cabinet sizes are stand-ins from sourced ac equipment (a 4000 A three-section lineup, a 1200 to 2000 A drawout transfer switch, a distribution section). MDP-01 must fit its 2.35 m slot.", _s),
    ("No ready-made direct-current switchboard was found (E-152). MDP-01 is a custom enclosure around MasterPact NW dc air breakers and ComPacT NSX dc moulded-case breakers, estimated at 1.86 m long with the two bus-feeder breakers stacked, which the second G4 feeder makes necessary (E-488; 2.50 m unstacked); the maker must confirm the dc breaking duty at cabin pressure.", ["E-152"]),
    ("Space (E-165 to E-169): services need about 0.23 of 0.79 m2 (0.29 with TCS-EM headers, DR-64); overhead kept for ducts. Fan coils: 5, 3, 3 on TCS-HAB with one spare each; 2, 1, 2 on TCS-EM.", _s + ["E-165", "E-166", "E-167", "E-168", "E-169", "DR-64", "E-172"])], w=10.2, size=6.2)
sh.hold(11.0, yf - 0.25, "Maker confirmation of a custom enclosure for the named direct-current breakers within the spine wall run", "OI-98", ha="left")
sh.hold(12.3, yf - 0.25, "Second backup feed through the far-end connector (habitat interface)", "OI-102", ha="left")
resolved_new(sh, "Spine fan-coil unit choice and connection to the coolant headers (ratings E-167)", "(E-168): five, three and three units, one spare each")
sh.hold(13.6, yf - 0.25, "Fan-coil duty at cabin pressure and the coolant supply temperature in the spine (maker test)", "OI-100", ha="left")
resolved_new(sh, "Emergency loop header route to the modules (spine or outside) and its space", "(DR-64, E-170): in the spine, entering at the far end")
save(sh, "D-206_Main_board_and_bus_locations", holdpos=(0.45, 2.1), holdw=[0.6, 5.2, 0.7], keypos=None, keycols=1)
