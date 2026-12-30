# ---------------- D-804 (E-527): handrails and grips in the corridor ----------------
from matplotlib.patches import Circle as _Cs, Polygon as _Ps, Rectangle
sh = S("D-804"); sh.scale = "as marked"; head(sh, "Something to hold in low gravity: rails along the corridor and a grip bar on both faces of every hatch. Sizes from NASA and OSHA figures (E-527). Dimensions in m.")
_R7 = json.load(open("../E527/results_E527.json")); _rl, _gp = _R7["rails"]["rail"], _R7["rails"]["grip"]; _rc7 = _R7["rails_control"]; _A = sh.ax; _g7 = ["E-527"]; _YL = "#d4ac0d"
def _dm7(x0, y0, x1, y1, s, tx, ty, ha="center"): _A.annotate("", xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle="<|-|>,head_length=0.35,head_width=0.12", color="#333333", lw=0.7), zorder=9); sh.t(tx, ty, s, size=6, src=_g7, role="label", ha=ha, va="center", zorder=10, bbox=dict(fc="white", ec="none", pad=0.6))
# ---- A: section across the corridor
_K = 1 / 0.68; _cx, _cy = 3.15, 7.05; _X = lambda x: _cx + x * _K; _Y = lambda h: _cy + (h - 1.08) * _K                 # h above the corridor floor
_A.add_patch(_Cs((_cx, _cy), 1.72 * _K, fc="#fbfcfc", ec="k", lw=1.5, zorder=2)); _A.add_patch(_Cs((_cx, _cy), 1.62 * _K, fill=False, ec="#7f8c8d", lw=0.8, zorder=3)); _hf = math.sqrt(1.62 ** 2 - 1.08 ** 2)
_A.plot([_X(-_hf), _X(_hf)], [_Y(0)] * 2, color="k", lw=1.6, zorder=5)[0].set_gid("section"); _wl = math.sqrt(1.62 ** 2 - (_rl["height_m"] - 1.08) ** 2); _zr = _wl - _rl["gap_mm"] / 1000 - _rl["outside_mm"] / 2000
for _s in (-1, 1): _A.plot([_X(_s * _zr), _X(_s * _wl)], [_Y(_rl["height_m"] - 0.016)] * 2, color="#7d6608", lw=1.6, zorder=6); _A.add_patch(_Cs((_X(_s * _zr), _Y(_rl["height_m"])), _rl["outside_mm"] / 2000 * _K, fc=_YL, ec="k", lw=0.8, zorder=7))
_A.add_patch(_Cs((_X(0.30), _Y(2.52)), 0.1475 * _K, fc="#d6dbdf", ec="k", lw=0.8, zorder=5)); sh.t(_X(0.30), _Y(2.50), "air", size=6, ha="center", role="ref", zorder=9)
_A.add_patch(Rectangle((_X(-0.14), _Y(2.585)), 0.12 * _K, 0.03 * _K, fc="#fcf3cf", ec="k", lw=0.7, zorder=6)); _A.plot([_X(-0.08)] * 2, [_Y(2.615), _Y(1.08 + math.sqrt(1.62 ** 2 - 0.08 ** 2))], color="#333333", lw=1.0, zorder=5); sh.t(_X(-0.22), _Y(2.44), "lamp on two rods", size=6, ha="right", role="ref", zorder=9)
_dm7(_X(-1.0), _Y(0), _X(-1.0), _Y(_rl["height_m"]), f"{_rl['height_m']:.2f}", _X(-1.0), _Y(0.45)); _A.plot([_X(-1.04), _X(-_zr)], [_Y(_rl["height_m"])] * 2, color="#333333", lw=0.4, zorder=6)
sh.t(_X(-0.05), _Y(1.45), f"rail: tube {_rl['outside_mm']:.0f} mm across, wall {_rl['wall_mm']:.0f} mm", size=6.5, ha="center", role="label", src=_g7); sh.t(_X(-0.05), _Y(1.32), f"{_rl['gap_mm']:.0f} mm clear of the wall", size=6.5, ha="center", role="label", src=_g7)
_A.plot([_X(0.92), _X(_zr - 0.02)], [_Y(1.36), _Y(0.95)], color="#333333", lw=0.5, zorder=8); sh.t(_X(0), _Y(0.05), "corridor floor", size=6, ha="center", role="ref")
sh.t(0.45, 9.78, "A  Section across the corridor (1 in = 0.68 m)", size=7.5, weight="bold", role="ref")
# ---- B: a hatch plate with its grip bar
_K8 = 1 / 0.56; _px, _py = 8.62, 6.95; _X8 = lambda x: _px + x * _K8; _Y8 = lambda h: _py + (h - 1.08) * _K8
_A.add_patch(_Cs((_px, _py), 1.27 * _K8, fc="#f4f6f7", ec="k", lw=1.5, zorder=2)); _A.add_patch(Rectangle((_X8(-0.51), _Y8(0.03)), 1.02 * _K8, 2.032 * _K8, fc="white", ec="k", lw=1.2, zorder=3)); _A.add_patch(_Cs((_X8(-0.87), _Y8(1.15)), 0.172 * _K8, fc="#eaeded", ec="#5d6d7e", lw=0.8, zorder=4)); sh.t(_X8(-0.87), _Y8(1.13), "valve", size=6, ha="center", role="ref", zorder=9)
_A.add_patch(Rectangle((_X8(-0.655 - 0.019), _Y8(0.60)), 0.038 * _K8, 0.86 * _K8, fc=_YL, ec="k", lw=0.8, zorder=6)); _A.plot([_X8(-1.24), _X8(1.24)], [_Y8(0)] * 2, color="k", lw=1.2, zorder=4)
for _h in (0.27, 0.68, 1.12, 1.55, 1.86): _A.add_patch(Rectangle((_X8(-0.607), _Y8(_h - 0.035)), 0.05 * _K8, 0.07 * _K8, fc="#aab7b8", ec="k", lw=0.5, zorder=5))
_dm7(_X8(-0.51), _Y8(1.72), _X8(-0.636), _Y8(1.72), f"{_gp['from_opening_mm'] / 1000:.2f}", _X8(-0.80), _Y8(1.72)); _dm7(_X8(-0.74), _Y8(_gp["clear_stretch_from_m"]), _X8(-0.74), _Y8(_gp["clear_stretch_to_m"]), f"{_gp['clear_stretch_mm'] / 1000:.2f} free for a hand", _X8(-0.80), _Y8(0.60), "center")
sh.t(_X8(0), _Y8(1.24), "door opening", size=6, ha="center", role="ref"); sh.t(_X8(0), _Y8(1.12), "1.02 x 2.03", size=6, ha="center", role="label", src=["D-404"]); sh.t(_X8(0.87), _Y8(1.24), "hinge", size=6, ha="center", role="ref"); sh.t(_X8(0.87), _Y8(1.12), "side", size=6, ha="center", role="ref")
sh.t(6.15, 9.78, "B  Grip bar on a hatch, both faces (1 in = 0.56 m)", size=7.5, weight="bold", role="ref")
# ---- C: plan of the corridor
_K9 = 1 / 2.55; _U = lambda x: 0.55 + x * _K9; _V = lambda z: 2.72 + z * _K9; _A.add_patch(Rectangle((_U(0), _V(-1.62)), 26.1 * _K9, 3.24 * _K9, fc="#fbfcfc", ec="k", lw=1.2, zorder=2))
for _d, _s, _n in ((4.35, -1, "C1"), (4.35, 1, "G1"), (13.05, -1, "G2"), (13.05, 1, "G3"), (21.75, -1, "G4")): _A.plot([_U(_d - 0.51), _U(_d + 0.51)], [_V(_s * 1.62)] * 2, color="white", lw=3.5, zorder=4); sh.t(_U(_d), _V(_s * 2.35) - 0.03, _n, size=6.5, weight="bold", ha="center", role="ref")
for _b in (8.7, 17.4): _A.plot([_U(_b)] * 2, [_V(-1.62), _V(1.62)], color="k", lw=2.0, zorder=4)
for _x0, _x1, _s, _d in ((1.0, 3.35, -1, 0.97), (5.72, 7.34, 1, 1.22), (23.10, 24.72, 1, 1.22)): _A.add_patch(Rectangle((_U(_x0), _V(_s * 1.075 - (_d / 2 if _s > 0 else _d / 2) * 1.0)), (_x1 - _x0) * _K9, _d * _K9, fc="#d6eaf8", ec="k", lw=0.7, zorder=3))
_RS = ((1, .35, 2.95), (-1, 5.75, 7.55), (1, 7.5, 8.45), (-1, 8.95, 11.65), (1, 9.6, 11.65), (-1, 14.45, 17.15), (1, 14.45, 17.15), (-1, 17.65, 20.35), (1, 18.45, 22.9), (-1, 23.15, 25.7)); assert abs(sum(b - a for _, a, b in _RS) - _rl["total_m"]) < .1
for _s, _a, _b in _RS: _A.plot([_U(_a), _U(_b)], [_V(_s * _zr)] * 2, color=_YL, lw=3.0, zorder=5, solid_capstyle="round")
sh.t(0.45, 4.12, "C  Plan of the corridor: rails in yellow, cabinets in blue (1 in = 2.55 m)", size=7.5, weight="bold", role="ref"); sh.t(_U(0.1), _V(-2.35) - 0.03, "habitat end", size=6, role="ref"); sh.t(_U(26.0), _V(-2.35) - 0.03, "far end", size=6, ha="right", role="ref")
# ---- tables
_rx = 11.35; _yn = lambda v: "yes" if v else "no"; _o, _og = _rc7["rail"], _rc7["grip"]
y = sh.table(_rx, 9.75, ["Corridor rail", "Rule", "Drawn"], [("Gap to the wall (mm)", "57 or more", f"{_rl['gap_mm']:.0f}"), ("Height (m)", "0.76 to 0.97", f"{_rl['height_m']:.2f}"), ("Pull or fall it must hold (N)", "1,370", "holds"), ("Share of yield used, with 1.25", "1.00 at most", f"{_rl['yield_use']:.2f}"), ("Share of breaking used, with 2.0", "1.00 at most", f"{_rl['break_use']:.2f}"), ("Widest gap between brackets (m)", "0.90", f"{_rl['widest_bracket_spacing_m']:.2f}"), ("Rail in all (m), brackets", "", f"{_rl['total_m']:.1f}, {_rl['brackets']}")], [2.75, 1.25, 1.1], src_rows=[_g7] * 7, size=6.2, rowh=0.17, title="1  Rails")
y = sh.table(_rx, y - 0.40, ["Grip bar at a hatch", "Rule", "Drawn"], [("From the opening (mm)", "305 at most", f"{_gp['from_opening_mm']}"), ("Gap behind it, corridor and room (mm)", "57 or more", f"{_gp['gap_corridor_mm']} and {_gp['gap_room_mm']}"), ("Free length for a hand (mm)", "150 or more", f"{_gp['clear_stretch_mm']}"), ("Share of breaking used, with 2.0", "1.00 at most", f"{_gp['break_use']:.2f}")], [2.75, 1.25, 1.1], src_rows=[_g7] * 4, size=6.2, rowh=0.17, title="2  Grips")
y = notes(sh, _rx, y - 0.33, [
  ("The gap, the pull and the distance from a hatch are NASA figures for suited people in low or partial gravity; the height is OSHA's for handrails on Earth (SRC-419 to SRC-421) [CL].", ["SRC-419", "SRC-420", "SRC-421"]),
  ("Rails stop where a cabinet, hatch or gas cylinder stands against the wall (E-527) [CL].", _g7),
  ("The first rails in the 3D model came from no standard. They were 50 mm off the wall and 1.02 m up, and a thin tube would have used 1.5 times what breaks it (E-527).", _g7),
  ("Lamps hang from the wall on two 8 mm rods each (E-524) [CL].", ["E-524"]),
  ("Growth rooms and commons have no rails yet. Nobody has checked whether a rack frame may serve as a hold (OI-617).", ["OI-617"])], w=4.95, size=6.2)
sh.hold(_rx, y - 0.10, "Rails and grips: brackets on the shell frames, load test, holds in the rooms (E-527)", "OI-617"); sh.t(_rx + 0.55, y - 0.10, "brackets on the shell, load test, rooms", size=6, role="ref", va="center")
save(sh, "D-804_Handrails_and_grips", holdpos=(5.75, 1.30), holdw=[0.65, 3.85, 0.7], keypos=(0.45, 1.3), keycols=1, keycolw=3.0)
