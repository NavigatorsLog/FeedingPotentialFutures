# ---------------- D-303 (E-527): where the plant food pipes run in a growth room ----------------
import math; from matplotlib.patches import Circle as _Cs, Polygon as _Ps, Rectangle
sh = S("D-303"); sh.scale = "as marked"; head(sh, "Where the plant food goes up to the trays and how it runs back to its tank by its own weight. Drawn for G2, which pumps the most; the same in every growth room. Dimensions in m.")
_L = [p for p in json.load(open("../E529/pipes.json")) if "2" in p[3]]; R527 = json.load(open("../E529/results_pipes_E529.json")); _RM = R527["rooms"]; _A = sh.ax
_FC, _BC, _CC = "#27ae60", "#145a32", "#b2babb"; _gd = ["E-527"]
def _w(r, k): return max(0.7, 2 * r / 1000 * k * 72 * 0.5)
# ---- A: plan under the floor. Along the page: the room's length, hatch end left
_K = 1 / 1.95; _cx, _cy = 5.25, 7.45; _U = lambda z: _cx + z * _K; _V = lambda x: _cy + x * _K; _hf = 3.63; _hd = 1.82
_el = [(_U(6.833 + _hd * math.sin(t)), _V(_hf * math.cos(t))) for t in [math.pi * i / 40 for i in range(41)]]; _er = [(_U(-6.833 - _hd * math.sin(t)), _V(-_hf * math.cos(t))) for t in [math.pi * i / 40 for i in range(41)]]
_A.add_patch(_Ps(_el + _er, closed=True, fc="#fbfcfc", ec="k", lw=1.2, zorder=2))
for _x in (-2.985, -1.4225, -0.7875, 0.7875, 1.4225, 2.985):
    for _s in (-1, 1): _A.add_patch(Rectangle((_U(_s * 3.80 - 2.4335), _V(_x - 0.275)), 4.867 * _K, 0.55 * _K, fc="#eafaf1", ec="#a9dfbf", lw=0.4, zorder=3))
for _s in (-1, 1): _A.add_patch(Rectangle((_U(6.946), _V(_s * 2.008 - 0.608)), 0.55 * _K, 1.216 * _K, fc="#eafaf1", ec="#a9dfbf", lw=0.4, zorder=3))
_A.add_patch(_Cs((_U(1.9), _V(-0.5)), 0.4815 * _K, fc="#d5f5e3", ec="k", lw=0.9, zorder=5)); _A.add_patch(_Cs((_U(2.75), _V(-0.65)), 0.25 * _K, fc="#d6eaf8", ec="k", lw=0.8, zorder=5))
for _x in (-0.85, -0.45): _A.add_patch(Rectangle((_U(0.60), _V(_x - 0.085)), 0.42 * _K, 0.17 * _K, fc="white", ec="k", lw=0.8, zorder=8))
for _ln, _r, _kd, _rm, _pt in _L:
    if _kd in ("drip", "gutter"): continue
    _q = [(z, x) for x, y, z in _pt if y < 0]
    if len(_q) > 1: _A.plot([_U(a / 1000) for a, b in _q], [_V(b / 1000) for a, b in _q], color=_BC if _ln == "NS-Gn-02" else _FC, lw=_w(_r, _K) * (1.7 if _kd == "collector" else 1.3), solid_capstyle="round", solid_joinstyle="round", zorder=6 if _ln == "NS-Gn-02" else 7)
sh.t(0.45, 9.78, "A  Plan under the floor (1 in = 1.95 m); racks above shown pale", size=7.5, weight="bold", role="ref")
sh.t(_U(-6.0), _V(3.95), "hatch end", size=6, ha="center", role="ref"); sh.t(_U(6.0), _V(3.95), "far end", size=6, ha="center", role="ref"); _bbw = dict(fc="white", ec="none", pad=0.5)
sh.sym("box", _U(1.9), _V(-0.5), tag="TK-NS-Gn", tag_pos=None, w=0.02, h=0.02, ref=True, allow_text_over=True); sh.t(_U(1.9), _V(-0.57), "TK-NS-Gn", size=6, ha="center", role="tag", zorder=9, bbox=_bbw)
sh.t(_U(3.12), _V(-0.70), "TK-CD-Gn", size=6, role="tag", zorder=9, bbox=_bbw); sh.sym("box", _U(2.75), _V(-0.65), tag="TK-CD-Gn", tag_pos=None, w=0.02, h=0.02, ref=True, allow_text_over=True)
sh.t(_U(0.52), _V(-0.62), "P-NS-Gn-A, B", size=6, ha="right", role="tag", zorder=9, bbox=_bbw); sh.sym("box", _U(0.8), _V(-0.65), tag="P-NS-Gn-A", tag_pos=None, w=0.02, h=0.02, ref=True, allow_text_over=True)
sh.sym("box", _U(0.92), _V(-2.25), tag="F-NS-Gn", tag_pos=None, w=0.02, h=0.02, ref=True, allow_text_over=True); _A.add_patch(_Cs((_U(0.92), _V(-2.25)), 0.13 * _K, fc="white", ec="k", lw=0.8, zorder=8)); sh.t(_U(0.70), _V(-2.32), "F-NS-Gn", size=6, ha="right", role="tag", zorder=9, bbox=_bbw)
for _y, _tx, _c in ((0.0, "feed main NS-Gn-04", _FC), (1.0, "run-back NS-Gn-02", _BC)):
    _A.plot([0.6, 0.95], [5.32 - 0.0, 5.32 - 0.0] if not _y else [5.32, 5.32], color="none"); _x0 = 1.0 + _y * 2.6; _A.plot([_x0, _x0 + 0.35], [5.33, 5.33], color=_c, lw=2.6, zorder=6); sh.t(_x0 + 0.42, 5.30, _tx, size=6, role="ref")
# ---- B: section across the room at one bay
_K2 = 1 / 1.28; _bx0, _by0 = 3.55, 2.62; _X = lambda x: _bx0 + x * _K2; _Y = lambda y: _by0 + y * _K2; _ax = 1.275; _hs = math.sqrt(3.699 ** 2 - _ax ** 2)
_arc = [(3.699 * math.cos(t), _ax + 3.699 * math.sin(t)) for t in [math.radians(a) for a in range(-90 - 47, -90 + 48, 2)]]; _A.plot([_X(a) for a, b in _arc], [_Y(b) for a, b in _arc], color="#7f8c8d", lw=0.8, zorder=3)
for _s in (-1, 1): _w1 = [(_s * 3.699 * math.cos(t), _ax + 3.699 * math.sin(t)) for t in [math.radians(a) for a in range(-20, 25, 2)]]; _A.plot([_X(a) for a, b in _w1], [_Y(b) for a, b in _w1], color="#7f8c8d", lw=0.8, zorder=3)
_A.add_patch(Rectangle((_X(-_hs), _Y(-0.03)), 2 * _hs * _K2, 0.03 * _K2, fc="#34495e", ec="none", zorder=4))
def _r2(x, y, w, h, fc, ec="k", lw=0.5, z=5): _A.add_patch(Rectangle((_X(x - w / 2), _Y(y)), w * _K2, h * _K2, fc=fc, ec=ec, lw=lw, zorder=z))
for _j in range(-3, 4): _r2(_j * 0.62, -0.41, 0.56, 0.10, "#aed6f1", lw=0.3)
for _s in (-1, 1): _r2(_s * 1.105, 0, 0.06, 2.95, "#d5d8dc", "#909497", 0.3, 4); _r2(_s * 3.30, 0, 0.06, 2.25, "#d5d8dc", "#909497", 0.3, 4)
for _s in (-1, 1):
    for _x in (0.7875, 1.4225, 2.985):
        for _y in (0.24, 1.365, 2.85) if _x < 2 else (0.24, 1.365): _r2(_s * _x, _y - 0.11, 0.55, 0.11, "#eafaf1", "#1e8449", 0.7, 6); _r2(_s * _x, _y - 0.143, 0.536, 0.03, "#aeb6bf", "none", 0, 6)
for _ln, _r, _kd, _rm, _pt in _L:
    _pt = [[p[0], p[1], -p[2]] for p in _pt]; _z = [p[2] / 1000 for p in _pt]
    if not (max(_z) > 3.83 and min(_z) < 5.0 and min(_z) > 0.5): 
        if _kd not in ("collector", "feed") or not (min(_z) < 4.4 < max(_z)): continue
    if _kd in ("collector",) or (_kd == "feed" and abs(_z[0] - _z[-1]) > 2): 
        _i = next((i for i in range(len(_pt) - 1) if (_z[i] - 4.4) * (_z[i + 1] - 4.4) <= 0), None)
        if _i is None: continue
        _f = (4.4 - _z[_i]) / (_z[_i + 1] - _z[_i]); _px, _pyy = [(_pt[_i][k] + _f * (_pt[_i + 1][k] - _pt[_i][k])) / 1000 for k in (0, 1)]
        _A.add_patch(_Cs((_X(_px), _Y(_pyy)), max(_r / 1000 * _K2, 0.02), fc=_BC if _ln == "NS-Gn-02" else _FC, ec="k", lw=0.4, zorder=9)); continue
    if _kd == "gutter": _A.add_patch(Rectangle((_X(_pt[0][0] / 1000 - 0.045), _Y(_pt[0][1] / 1000 - 0.018)), 0.09 * _K2, 0.036 * _K2, fc="white", ec=_BC, lw=0.8, zorder=8)); continue
    _A.plot([_X(p[0] / 1000) for p in _pt], [_Y(p[1] / 1000) for p in _pt], color=_BC if _ln == "NS-Gn-02" else _FC, lw=0.7 if _kd == "drip" else 2.2 if _kd == "down" else 1.2, zorder=7, solid_joinstyle="round")
sh.t(0.45, 5.02, "B  Section across the room at one bay (1 in = 1.28 m)", size=7.5, weight="bold", role="ref")
def _lb(x, y, tx, ty, s, ha="left"): _A.plot([_X(x), tx], [_Y(y), ty], color="#333333", lw=0.5, zorder=10); sh.t(tx + (0.04 if ha == "left" else -0.04), ty - 0.03, s, size=6, ha=ha, role="ref", zorder=11, bbox=_bbw)
_lb(2.80, -0.47, 6.05, 1.62, "collector, wall racks"); _lb(1.20, -0.55, 5.35, 1.36, "collector, inner racks"); _lb(-1.25, -0.27, 1.95, 1.62, "feed main", "right"); _lb(0.0, -0.36, 3.55, 1.72, "water panels", "right"); _lb(1.105, 2.0, 3.72, 4.62, "downpipe and riser", "right"); _lb(3.36, 0.9, 6.55, 3.86, "wall racks", "left")
# ---- C: one bay between the racks, seen from the lane with the front row taken away
_K3 = 1 / 0.80; _cx0, _cy0 = 8.05, 1.10; _Z = lambda z: _cx0 + (z - 3.83) * _K3; _W = lambda y: _cy0 + (y + 0.0) * _K3
for _z in (3.80, 5.002): _A.add_patch(Rectangle((_Z(_z - 0.03), _W(0)), 0.06 * _K3, 3.05 * _K3, fc="#d5d8dc", ec="#909497", lw=0.4, zorder=4))
_A.add_patch(Rectangle((_Z(3.77), _W(-0.03)), 1.262 * _K3, 0.03 * _K3, fc="#34495e", ec="none", zorder=4))
for _y in (0.24, 1.365, 2.85):
    for _c in (4.097, 4.705): _A.add_patch(Rectangle((_Z(_c - 0.30), _W(_y - 0.11)), 0.60 * _K3, 0.11 * _K3, fc="#eafaf1", ec="#1e8449", lw=0.7, zorder=5))
for _ln, _r, _kd, _rm, _pt in _L:
    _z = [p[2] / 1000 for p in _pt]; _x = [p[0] / 1000 for p in _pt]
    if not (min(_z) > 3.83 and max(_z) < 5.0 and 0.9 < _x[0] < 1.3): continue
    _pp = [p for p in _pt if p[1] > -120]
    if _kd == "drip": _A.plot([_Z(_z[-1])] * 2, [_W(_pt[0][1] / 1000), _W(_pt[0][1] / 1000 - 0.06)], color=_FC, lw=1.0, zorder=8); continue
    _A.plot([_Z(p[2] / 1000) for p in _pp], [_W(p[1] / 1000) for p in _pp], color=_BC if _ln == "NS-Gn-02" else _FC, lw=3.4 if _kd == "down" else 2.4 if _kd == "gutter" else 1.7, zorder=7, solid_joinstyle="round")
sh.t(7.55, 5.02, "C  One bay, from the side (1 in = 0.80 m)", size=7.5, weight="bold", role="ref")
sh.t(7.92, _W(2.02), "feed", size=6, ha="right", role="ref"); sh.t(9.66, _W(1.10), "back", size=6, role="ref") ; sh.t(8.80, _W(1.62) + 0.02, "drips", size=6, ha="center", role="ref")
# ---- tables
_rx = 10.55; _T5 = R527["table"]; _pk = lambda w, t=None: next(q for q in _T5 if q["what"] == w and (t is None or q["tube"] == t)); _row = lambda w, n, how, t=None: (n, f"{_pk(w, t)['od']:.0f} / {_pk(w, t)['bore']:.0f}", f"{_pk(w, t)['worst_L_s']:.2f}", how)
y = sh.table(_rx, 9.75, ["Pipe", "Outside / bore (mm)", "Most (L/s)", "How it runs"], [_row("trunk, with filter F-NS-Gn", "Pump lines and trunk", "one pump carries it all"), _row("main across the room", "Main across", "over the water panels", "3 1/2"), _row("main, inner racks", "Mains, inner racks (4)", "over the water panels"), _row("main, wall racks", "Mains, wall racks (4)", "over the water panels"), _row("riser, inner racks", "Risers, inner racks (16)", "in the 85 mm gap"), _row("riser, wall racks", "Risers, wall and far racks", "behind the posts"), _row("gutter between the racks", "Gutters, 80 wide, 35 deep", "1% fall, open on top"), _row("downpipe, inner racks", "Downpipes, inner racks (16)", "between two water panels"), _row("downpipe, wall racks", "Downpipes, wall and far racks", "4% fall under the floor"), _row("collector, inner racks", "Collectors, inner racks (4)", "2% fall, under the panels"), _row("collector, wall racks", "Collectors, wall racks (4)", "2% fall"), _row("last stretch to the tank", "Last stretch to the tank (4)", "2% fall, ends in the tank")],
  [2.05, 1.35, 0.8, 1.75], src_rows=[["E-527", "E-529"]] * 12, size=6.2, rowh=0.165, title="1  The pipes: titanium grade 2 (D-805)")
_g4 = ("G1", "G2", "G3", "G4")
y = sh.table(_rx, y - 0.40, ["Check", *_g4], [("Flow (L/s, E-490)", *[f2(_RM[g]["flow_L_s"]) for g in _g4]), ("Fastest pumped line (limit 1.2 m/s)", *[f2(_RM[g]["fastest"][1]) for g in _g4]), ("Fullest drain, Moon (1.0 = half full)", *[f2(_RM[g]["fullest"][1]) for g in _g4]), ("Pump power, Earth twin (limit 2.14 kW)", *[f2(_RM[g]["pump"]["Earth"][1]) for g in _g4]), ("Pump power, Mars / Moon (kW)", *[f"{_RM[g]['pump']['Mars'][1]:.2f} / {_RM[g]['pump']['Moon'][1]:.2f}" for g in _g4]), ("Runs back when the pumps stop (L)", *[f0(_RM[g]["runs_back_L"]) for g in _g4]), ("Runs back in a freeze, all lines (L)", *[f0(_RM[g]["runs_back_in_a_freeze_L"]) for g in _g4]), ("Normal tank level (L)", "265", "225", "228", "265")], [2.55, 0.85, 0.85, 0.85, 0.85], src_rows=[["E-490"]] + [_gd] * 7, size=6.2, rowh=0.165, title="2  What was checked")
y = notes(sh, _rx, y - 0.33, [
  ("Drains are sized for the Moon, where water runs slowest: at most half full, with walls ten times rougher than new tube for slime. Sized for Earth they would carry 38% of the flow (E-527).", _gd),
  ("No pipe touches a rack, tray, beam, post, tank or cooling pipe, and no tray meets a pipe on its way out: 17 mm is the least (E-527).", _gd),
  ("Check valves keep the mains full when the pumps stop. FPV-NS-Gn empties them in a freeze (D-300); G2 and G3 keep a lower level so that this water has room. Thinner walls hold more water, so mains and risers are a size smaller than in Rev GE, where G3 was 3 L over (E-529) [CL].", ["D-300", "E-527", "E-529"]),
  ("Crops may move between places as long as the inner racks in one corner of the room need no more than 2.5 L/s (E-527).", _gd),
  ("Cooling and condensate pipes: D-320, D-300. Wall crossings by the hatch: HOLD 75 on D-404.", ["D-404"])], w=5.75, size=6.2)
sh.hold(_rx, y - 0.10, "Plant food pipes: clamp joints, gutter clogging, low-gravity drain test (E-527)", "OI-618"); sh.t(_rx + 0.55, y - 0.10, "joints, clogging, drain test", size=6, role="ref", va="center")
save(sh, "D-303_Plant_food_pipe_routes", holdpos=(10.55, 3.05), holdw=[0.65, 4.45, 0.7], keypos=(0.45, 0.62), keycols=1, keycolw=3.0)
