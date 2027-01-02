# ---------------- D-513 (E-536, E-537): commons floor plan and the cellar under it ----------------
import numpy as np
from matplotlib.patches import Circle as _Circ
_r6 = json.load(open("../E536/results_E536_A1.json")); _i6 = json.load(open("../E536/inputs_E536_A1.json")); _so = json.load(open("../E536/solids_before.json")); _e6 = ["E-536"]; _e7 = ["E-537"]; _r7 = json.load(open("../E537/results_E537_A1.json")); _f7 = json.load(open("../E537/results_E537_A2.json")); _i7 = json.load(open("../E537/inputs_E537.json")); _w4 = json.load(open("../E537/results_E537_A3_flawed.json")); _ly = _i6["layout"]
sh = S("D-513"); sh.scale = "1 in = 1.75 m"; head(sh, "Where the kitchen, the food stores, the grain machines and the repair room stand in C1, and the cellar under them that holds the rest of the food (E-536, E-537). Seen from above; the corridor is on the left.")
_K = 1 / 1.75; _OX, _OY = 5.05, 7.50; _X = lambda z: _OX + z * _K; _Y = lambda x: _OY - x * _K           # along the room to the right, right side of the room down
def _bx(oy, r, fc="#ffffff", lw=0.8, ls="-", z=4): x0, x1, z0, z1 = r; sh.ax.add_patch(Rectangle((_X(z0), oy - x1 * _K), (z1 - z0) * _K, (x1 - x0) * _K, fc=fc, ec="k", lw=lw, ls=ls, zorder=z))
def _lb(oy, r, s, size=6, w="normal", dy=0): sh.t(_X((r[2] + r[3]) / 2), oy - (r[0] + r[1]) / 2 * _K + dy, s, size=size, ha="center", va="center", role="ref", weight=w)
def _shell(oy, dash=False):
    a, R_, hw = 1.925, 3.70, 3.47; sh.ax.plot([_X(-6.335), _X(6.335)], [oy - hw * _K] * 2, "k", lw=1.6, zorder=3); sh.ax.plot([_X(-6.335), _X(6.335)], [oy + hw * _K] * 2, "k", lw=1.6, zorder=3)
    for s in (-1, 1):   # the 2:1 head, cut at floor level, 1.275 m below the middle
        xs = np.linspace(-hw, hw, 61); sh.ax.plot([_X(s * (6.335 + a * math.sqrt(max(0, 1 - (x * x + 1.275 ** 2) / R_ ** 2)))) for x in xs], [oy - x * _K for x in xs], "k", lw=1.6, zorder=3)
_rc = lambda s: [s["x"] - s["w"] / 2, s["x"] + s["w"] / 2, s["z"] - s["d"] / 2, s["z"] + s["d"] / 2]; _S = {s["name"]: _rc(s) for s in _so if not s["name"].startswith(("STORES", "FLR"))}
_L6 = json.load(open("../E566/layout_E566.json"))["chosen"]["things"]; _c6 = json.load(open("../E566/check_E566.json"))["food"]; _e66 = ["E-566"]; _S["BR-C1"] = [-3.355, -1.80, .785, 2.205]; _S["TOX-C1"] = _L6["TOX-C1"]; _S["NIT-C1"] = _L6["NIT-C1"]; _S["PR-C1"] = _L6["PR-C1"]; _S["TK-RN-C1"] = _L6["TK-RN-C1"]
sh.t(0.45, 9.72, "1  Floor plan", size=8, weight="bold", role="ref"); _shell(_OY)
for _k in ("MUSH-C1", "BR-C1", "TOX-C1", "NIT-C1", "PR-C1", "TK-RN-C1", "ML-C1", "CS-C1", "SAN-C1", "DW-C1", "HWS-C1", "WT-C1", "BIN-R-C1"): _bx(_OY, _S[_k], "#eef1f3")
_bx(_OY, [2.84, 3.44, 0.35, 4.59], "#eef1f3"); _lb(_OY, [2.84, 3.44, 0.35, 4.59], "cooking line (D-510)")
for _k, _n in (("MUSH-C1", "mushrooms"), ("BR-C1", "digester"), ("ML-C1", "mill")): _lb(_OY, _S[_k], _n)
_lb(_OY, _S["WT-C1"], "work table"); _lb(_OY, _S["SAN-C1"], "sinks"); _lb(_OY, _S["CS-C1"], "cold\nstore"); _lb(_OY, _S["TOX-C1"], "burner"); _lb(_OY, _S["NIT-C1"], "NIT-C1"); _lb(_OY, _S["PR-C1"], "press"); _lb(_OY, _S["TK-RN-C1"], "ash"); _bx(_OY, [-3.44, -.60, -.545, -.495], "k", 0.4)
for _r in ([1.50, 2.34, 4.85, 7.10], [-2.07, -1.23, 5.25, 7.40]): _bx(_OY, _r, "#ffffff"); _lb(_OY, _r, "table")
_ly["up_keep_racks"] = {k: ([r[0], r[1], r[2], -.57] if k == "left wall" else r) for k, r in _ly["up_keep_racks"].items() if not (r[0] < -2 and r[1] > -1 and r[3] > 0)}
for _k, _r in _ly["up_keep_racks"].items(): _bx(_OY, _r, "#e9e2d3")
_lb(_OY, _ly["up_keep_racks"]["left wall"], "food racks"); _lb(_OY, _ly["up_keep_racks"]["right wall"], "racks")
_fc = [1.10 - .65, 1.10 + .65, -2.3 - 1.10, -2.3 + 1.10]; _bx(_OY, _fc, "none", 0.9, "--", 6); sh.t(_X(-2.3), _Y(1.10), "FCU-C1,\noverhead", size=6, ha="center", va="center", role="ref", src=["E-544"])
for _k, _n in (("dryer", "dryer\nDC-C1"), ("root_store", "roots\nRS-C1"), ("thresher", "thresher\nTH-C1"), ("mill_lathe", "closed mill\nand lathe"), ("bench", "bench")): _bx(_OY, _ly[_k], "#cfe0d4", 1.1); _lb(_OY, _ly[_k], _n)
_bx(_OY, _ly["printer_later"], "none", 0.8, "--"); _lb(_OY, _ly["printer_later"], "printer,\nlater", 6)
_rr, _dz = _ly["repair_room"], _ly["repair_door_z"]
for _r in ([_rr[0], _rr[1], _rr[3] - .06, _rr[3]], [_rr[1] - .06, _rr[1], _rr[2], _dz[0]], [_rr[1] - .06, _rr[1], _dz[1], _rr[3]], [_rr[0], _rr[1], -6.25, -6.19]): _bx(_OY, _r, "k", 0.4)
sh.t(_X(-4.95), _Y(-3.44) + 0.10, "repair room RR-C1", size=6.5, weight="bold", ha="center", role="ref")
for _k in "AB": _bx(_OY, _ly["stair_" + _k], "#cfe0d4", 1.0); 
sh.ax.add_patch(Rectangle((_X(-5.42) - .02, _Y(1.04) if _Y(1.04) < _Y(.36) else _Y(.36)), .04, abs(_Y(1.04) - _Y(.36)), fc="#f4d03f", ec="k", lw=.5, zorder=6)); sh.t(_X(-5.0), _Y(0.65), "stair A,\ndown", size=6, ha="center", va="center", role="ref"); sh.t(_X(3.0), _Y(-0.12), "stair B,\nescape", size=6, ha="center", va="center", role="ref")
sh.t(_X(-6.9), _Y(0), "corridor\nhatch", size=6, ha="center", va="center", role="ref"); sh.t(_X(6.75), _Y(0), "to the\nLookout", size=6, ha="center", va="center", role="ref"); sh.t(_X(5.5), _Y(-3.44) + 0.10, "escape door XO-01", size=6, ha="center", role="ref")
sh.ax.annotate("", (_X(5.5), _Y(-3.44) + 0.02), (_X(5.5), _Y(-2.55)), arrowprops=dict(arrowstyle="-|>", lw=1.0), zorder=5)
sh.t(_X(-2.1), _Y(0.05), f"way {_r6['way_m']['covers shut']:.2f} m wide at its narrowest, as before", size=6, ha="center", va="center", role="ref", src=_e6)
# cellar
_o2 = 3.62; sh.t(0.45, 5.07, "2  The cellar, between the floor posts (Christopher, 2026-12-30)", size=8, weight="bold", role="ref")
_cl = 2.05; sh.ax.plot([_X(-6.335), _X(6.335), _X(6.335), _X(-6.335), _X(-6.335)], [_o2 - _cl * _K, _o2 - _cl * _K, _o2 + _cl * _K, _o2 + _cl * _K, _o2 - _cl * _K], "k", lw=1.2, zorder=3)
_cx = _i7["aisle_m"]["v"] / 2; _fd = _i7["rack"]["front_d"]; _ub = json.load(open("../E566/check_E566.json"))["food"]["back_m"]
for _r in ([-_cx - _fd, -_cx, -6.2, 2.525], [-_cx - _fd, -_cx, 3.475, 6.2], [_cx, _cx + _fd, -4.525, _w4["right_racks_z"][0][1]], [_cx, _cx + _fd, _w4["right_racks_z"][1][0], 6.2], [-1.665, -1.115, -6.2, -6.2 + _ub]): _bx(_o2, _r, "#e9e2d3")
for _z in _i6["floor"]["beam_z"]:
    _st = _z in (0.5, 1.5, 2.5); sh.ax.plot([_X(_z)] * 2, [_o2 - _cl * _K, _o2 + _cl * _K], color="k" if _st else "#9aa3aa", lw=1.3 if _st else 0.8, ls="--", zorder=3.4)
    for _s in (-1, 1): _bx(_o2, [_s * 1.075 - .045, _s * 1.075 + .045, _z - .045, _z + .045], "k", 0.3, z=6)
    if _st: _bx(_o2, [-1.845, -1.755, _z - .045, _z + .045], "k", 0.3, z=6); _bx(_o2, [-2.03, -1.95, _z - .045, _z + .045], "k", 0.3, z=6)
for _k in "AB":
    _r = _ly["stair_" + _k]; _bx(_o2, _r, "#ffffff", 1.0, z=5)
    for _j in range(1, 8): sh.ax.plot([_X(_r[2] + (_r[3] - _r[2]) * _j / 8)] * 2, [_o2 - _r[0] * _K, _o2 - _r[1] * _K], "k", lw=0.5, zorder=5.2)
_sp = _r7["food"]["nozzle_spacing_m"]
for _j in range(4): _zz = -6.205 + _sp * (_j + .5); sh.ax.plot([_X(_zz)], [_o2], marker="v", ms=6, color="#1f6fb2", zorder=7)
for _zz in (-5.5, -0.5, 5.0): sh.ax.add_patch(_Circ((_X(_zz), _o2 - 0.28 * _K), 0.055, fc="#ffffff", ec="#b3541e", lw=1.2, zorder=7))
for _xx, _zz in ((1.30, -6.17), (1.30, 6.17)): _bx(_o2, [_xx - .125, _xx + .125, _zz - .125, _zz + .125], "#b9c4cb", 0.8, z=6)
pass
sh.t(_X(-3.1), _o2, f"aisle {_i7['aisle_m']['v']:.2f} m", size=6, ha="center", va="center", role="ref", src=_e7); _lb(_o2, [-_cx - _fd, -_cx, -4.2, 2.5], "food racks, 2.06 m high"); _lb(_o2, [_cx, _cx + _fd, -4.5, 2.0], "food racks"); _lb(_o2, [-1.665, -1.115, -6.2, -6.2 + _ub], "back row")
_bx(_o2, [1.25, 1.95, 0.2, 6.0], "none", 0.7, "--"); _lb(_o2, [1.25, 1.95, 1.4, 6.0], "pipes: keep outside the posts"); _bx(_o2, [1.30, 1.90, .70, 1.30], "#d7e6f2", 0.9, z=6); sh.t(_X(1.0), _o2 - 1.60 * _K, "TK-\nWW-C1", size=5.8, ha="center", va="center", role="ref", src=["E-544"]); sh.t(_X(2.7), _o2 + 1.93 * _K, "digester posts, 1.80 and 2.58 m out", size=6, ha="left", va="center", role="ref")
# section
_sx, _sy = 12.65, 7.38; _R = 3.70; _th = np.linspace(0, 2 * math.pi, 121); _P = lambda x, y: (_sx + x * _K, _sy + (y - 1.275) * _K)
sh.t(10.25, 9.72, "3  Across the room, with the cellar", size=8, weight="bold", role="ref"); sh.ax.plot([_sx + _R * _K * math.cos(t) for t in _th], [_sy + _R * _K * math.sin(t) for t in _th], "k", lw=1.6, zorder=3)
def _sb(x0, x1, y0, y1, fc="#fff", lw=0.8, ls="-"): a = _P(x0, y0); sh.ax.add_patch(Rectangle(a, (x1 - x0) * _K, (y1 - y0) * _K, fc=fc, ec="k", lw=lw, ls=ls, zorder=4))
_sb(-3.44, 3.44, -.03, 0, "k"); _sb(-3.40, 3.40, -.15, -.03, "#d5dade")
for _s in (-1, 1): _sb(_s * 1.075 - .03, _s * 1.075 + .03, -2.26, -.15, "k", 0.3)
_sb(-1.05, 1.05, -2.29, -2.25, "#8d969c"); _sb(-_cx - _fd, -_cx, -2.25, -.19, "#e9e2d3"); _sb(_cx, _cx + _fd, -2.25, -.19, "#e9e2d3"); _sb(-1.665, -1.115, -2.0, -.19, "#e9e2d3"); sh.ax.plot([_P(0, 0)[0]], [_P(0, -.24)[1]], marker="v", ms=6, color="#1f6fb2", zorder=7); _sb(-3.395, -2.845, 0, 2.3, "#e9e2d3"); _sb(-2.345, -.895, 0, 2.3, "#e9e2d3"); _sb(2.49, 3.44, 0, 2.0, "#cfe0d4")
for _x, _y in ((0, -2.25), (1.75, 0)): sh.ax.add_patch(_Circ(_P(_x, _y + 1.68), 0.12 * _K, fc="#2f3b46", ec="none", zorder=6)); sh.ax.plot([_P(_x, 0)[0]] * 2, [_P(0, _y + .05)[1], _P(0, _y + 1.52)[1]], color="#2f3b46", lw=5, zorder=6, solid_capstyle="round")
sh.t(*_P(2.965, 1.0), "dryer", size=6, ha="center", va="center", role="ref"); sh.t(*_P(-1.62, 1.15), "food racks", size=6, ha="center", va="center", role="ref"); sh.t(*_P(2.2, -1.1), "pipes", size=6, ha="center", va="center", role="ref"); sh.t(*_P(-2.35, -.85), "free", size=6, ha="center", va="center", role="ref")
sh.t(*_P(0, -2.62), "", size=6, role="ref"); sh.ax.annotate("", _P(4.05, -.15), _P(4.05, -2.25), arrowprops=dict(arrowstyle="<|-|>", lw=0.9), zorder=5); sh.t(_P(4.12, 0)[0], _P(0, -1.2)[1], f"{_r6['cellar']['headroom_m']:.2f} m\nto stand", size=6, va="center", role="ref", src=_e6)
_f = _r7["food"]; _m7 = _r7["mist"]; _w7 = _r7["way_out"]; _k7 = _r7["kg"]; _b7 = _f7["b one post, stronger beam"]; _dry = _k7["dry_total"] - _k7["walls_repair_room"] + _b7["kg"] - _r7["third_post_kg"]
y = sh.table(9.85, 4.92, ["Where the food goes", "m3"], [("Racks on the commons floor", f"{_c6['upstairs_m3']:.1f}"), ("Cellar, both sides of the aisle", f"{_c6['front_m3']:.1f}"), (f"Cellar, back row, {_ub:.1f} m long", f"{_c6['back_m3']:.1f}"), ("A Mars stay for 15 people, reserve and packing counted", f"{_i7['need_m3']['Mars']:.1f}")], [3.3, 0.6], src_rows=[_e7] * 4, size=6.2, rowh=0.17, title="4  All the food fits")
_y2 = sh.table(14.0, 4.92, ["The cellar", ""], [("Fan", "200 m3/h"), ("Mist, a nozzle", f"{_m7['L_min_nozzle']:.0f} L a minute"), ("Mist water", "D-621"), ("Way out", f"{_w4['way_out_min'][0]:.0f} to {_w4['way_out_min'][1]:.0f} min")], [1.15, 1.3], src_rows=[_e7] * 4, size=6.2, rowh=0.17, title="5  In numbers")
y = notes(sh, 9.85, y - 0.24, [
  ("Triangles: four mist nozzles WM-C1-03, opened by heat, no power needed. At least 5 L a m2 a minute, as the US Coast Guard asks in ship store rooms. Boxes stay 0.5 m from a nozzle (E-537).", _e7),
  ("Circles: smoke detectors AT-C1-433 to 435. Two of three stop fan FN-C1-04 and shut the two vents DMP-C1-06 and -07 (grey), 0.06 m2 each. The vents let air through in a leak.", _e7),
  (f"The racks on the right stop short of stair B on both sides, so that people can get past it: {_w4['ways']['B']['narrowest_m']:.2f} m at the narrowest (E-537).", _e7),
  ("Smoke also shuts both stair covers: a steel hook holds A open and a magnet only holds the hook; B is always shut (D-418). Either lifts from below. The mist water comes from two sets under G1 and G4 (D-621).", ["E-538", "E-541"]),
  ("Under the digester corner: two more posts and stronger beams (100 x 100 mm) at three places. Without them the floor fails on the Earth twin, cellar or not (E-537, E-566). The corner itself: D-428.", _e7 + _e66),
  (f"The cellar adds about {(_dry - 161.3 - 2 * (14 - 6.73)) / 1000:.2f} t without its fire water, by guess. No gas line or gas bottle may go in it.", _e7)], w=6.4, size=6.2)
sh.hold(9.85, y - 0.06, "Belt thresher: how much grain it leaves; dust test in our air; fire review (E-542)", "OI-615")
sh.hold(9.85, y - 0.27, "Repair room: chip fire test, noise and proof tests of made parts open (E-533, E-538)", "OI-627")
sh.hold(9.85, y - 0.48, "Cellar: a fire test with packed food, and a safety review (E-537, E-538)", "OI-631")
save(sh, "D-513_Commons_floor_plan_and_cellar", holdpos=(0.45, 2.05), holdw=[0.65, 7.0, 0.7])
