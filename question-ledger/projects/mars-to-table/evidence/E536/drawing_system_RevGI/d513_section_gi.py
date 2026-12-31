# ---------------- D-513 (E-536): commons floor plan, and the cellar the floor leaves room for ----------------
import numpy as np
from matplotlib.patches import Circle as _Circ
_r6 = json.load(open("../E536/results_E536_A1.json")); _i6 = json.load(open("../E536/inputs_E536_A1.json")); _so = json.load(open("../E536/solids_before.json")); _e6 = ["E-536"]; _ly = _i6["layout"]
sh = S("D-513"); sh.scale = "1 in = 1.75 m"; head(sh, "Where the kitchen, the food stores, the grain machines and the repair room stand in C1, and how many people's food fits (E-536) [CL]. Seen from above; the corridor is on the left.")
_K = 1 / 1.75; _OX, _OY = 5.05, 7.50; _X = lambda z: _OX + z * _K; _Y = lambda x: _OY - x * _K           # along the room to the right, right side of the room down
def _bx(oy, r, fc="#ffffff", lw=0.8, ls="-", z=4): x0, x1, z0, z1 = r; sh.ax.add_patch(Rectangle((_X(z0), oy - x1 * _K), (z1 - z0) * _K, (x1 - x0) * _K, fc=fc, ec="k", lw=lw, ls=ls, zorder=z))
def _lb(oy, r, s, size=6, w="normal", dy=0): sh.t(_X((r[2] + r[3]) / 2), oy - (r[0] + r[1]) / 2 * _K + dy, s, size=size, ha="center", va="center", role="ref", weight=w)
def _shell(oy, dash=False):
    a, R_, hw = 1.925, 3.70, 3.47; sh.ax.plot([_X(-6.335), _X(6.335)], [oy - hw * _K] * 2, "k", lw=1.6, zorder=3); sh.ax.plot([_X(-6.335), _X(6.335)], [oy + hw * _K] * 2, "k", lw=1.6, zorder=3)
    for s in (-1, 1):   # the 2:1 head, cut at floor level, 1.275 m below the middle
        xs = np.linspace(-hw, hw, 61); sh.ax.plot([_X(s * (6.335 + a * math.sqrt(max(0, 1 - (x * x + 1.275 ** 2) / R_ ** 2)))) for x in xs], [oy - x * _K for x in xs], "k", lw=1.6, zorder=3)
_rc = lambda s: [s["x"] - s["w"] / 2, s["x"] + s["w"] / 2, s["z"] - s["d"] / 2, s["z"] + s["d"] / 2]; _S = {s["name"]: _rc(s) for s in _so if not s["name"].startswith(("STORES", "FLR"))}
sh.t(0.45, 9.72, "1  Floor plan", size=8, weight="bold", role="ref"); _shell(_OY)
for _k in ("MUSH-C1", "BR-C1", "TOX-C1", "NIT-C1", "ML-C1", "CS-C1", "SAN-C1", "DW-C1", "HWS-C1", "WT-C1", "BIN-R-C1"): _bx(_OY, _S[_k], "#eef1f3")
_bx(_OY, [2.84, 3.44, 0.35, 4.59], "#eef1f3"); _lb(_OY, [2.84, 3.44, 0.35, 4.59], "cooking line (D-510)")
for _k, _n in (("MUSH-C1", "mushrooms"), ("BR-C1", "digester"), ("ML-C1", "mill")): _lb(_OY, _S[_k], _n)
_lb(_OY, _S["WT-C1"], "work table"); _lb(_OY, _S["SAN-C1"], "sinks"); _lb(_OY, _S["CS-C1"], "cold\nstore"); _lb(_OY, _S["TOX-C1"], "burner"); _lb(_OY, _S["NIT-C1"], "NIT-C1")
for _r in ([1.50, 2.34, 4.85, 7.10], [-2.07, -1.23, 5.25, 7.40]): _bx(_OY, _r, "#ffffff"); _lb(_OY, _r, "table")
for _k, _r in _ly["up_keep_racks"].items(): _bx(_OY, _r, "#e9e2d3")
_lb(_OY, _ly["up_keep_racks"]["left wall"], "food racks"); _lb(_OY, _ly["up_keep_racks"]["right wall"], "racks")
for _k, _n in (("dryer", "dryer\nDC-C1"), ("root_store", "roots\nRS-C1"), ("thresher", "thresher\nTH-C1"), ("mill_lathe", "closed mill\nand lathe"), ("bench", "bench")): _bx(_OY, _ly[_k], "#cfe0d4", 1.1); _lb(_OY, _ly[_k], _n)
_bx(_OY, _ly["printer_later"], "none", 0.8, "--"); _lb(_OY, _ly["printer_later"], "printer,\nlater", 6)
_rr, _dz = _ly["repair_room"], _ly["repair_door_z"]
for _r in ([_rr[0], _rr[1], _rr[3] - .06, _rr[3]], [_rr[1] - .06, _rr[1], _rr[2], _dz[0]], [_rr[1] - .06, _rr[1], _dz[1], _rr[3]], [_rr[0], _rr[1], -6.25, -6.19]): _bx(_OY, _r, "k", 0.4)
sh.t(_X(-4.95), _Y(-3.44) + 0.10, "repair room RR-C1", size=6.5, weight="bold", ha="center", role="ref")
for _k in "AB": _bx(_OY, _ly["stair_" + _k], "none", 1.0, ":"); 
sh.t(_X(-5.0), _Y(0.65), "stair A,\nlater", size=6, ha="center", va="center", role="ref"); sh.t(_X(3.0), _Y(-0.12), "stair B,\nlater", size=6, ha="center", va="center", role="ref")
sh.t(_X(-6.9), _Y(0), "corridor\nhatch", size=6, ha="center", va="center", role="ref"); sh.t(_X(6.75), _Y(0), "to the\nLookout", size=6, ha="center", va="center", role="ref"); sh.t(_X(5.5), _Y(-3.44) + 0.10, "escape door XO-01", size=6, ha="center", role="ref")
sh.ax.annotate("", (_X(5.5), _Y(-3.44) + 0.02), (_X(5.5), _Y(-2.55)), arrowprops=dict(arrowstyle="-|>", lw=1.0), zorder=5)
sh.t(_X(-2.1), _Y(0.05), f"way {_r6['way_m']['covers shut']:.2f} m wide at its narrowest, as before", size=6, ha="center", va="center", role="ref", src=_e6)
# cellar
_o2 = 3.62; sh.t(0.45, 5.07, "2  The cellar the floor leaves room for: not built yet, kept free (between the floor posts)", size=8, weight="bold", role="ref")
_cl = 2.05; sh.ax.plot([_X(-6.335), _X(6.335), _X(6.335), _X(-6.335), _X(-6.335)], [_o2 - _cl * _K, _o2 - _cl * _K, _o2 + _cl * _K, _o2 + _cl * _K, _o2 - _cl * _K], "k", lw=1.2, zorder=3)
_cx = _r6["cellar"]["aisle_m"] / 2
for _r in ([-_cx - .55, -_cx, -6.2, 2.5], [-_cx - .55, -_cx, 3.5, 6.2], [_cx, _cx + .55, -4.5, 2.5], [_cx, _cx + .55, 3.5, 6.2], [_cx, _cx + .55, -6.2, -5.5]): _bx(_o2, _r, "#e9e2d3")
for _z in _i6["floor"]["beam_z"]:
    sh.ax.plot([_X(_z)] * 2, [_o2 - _cl * _K, _o2 + _cl * _K], color="#9aa3aa", lw=0.8, ls="--", zorder=3.4)
    for _s in (-1, 1): _bx(_o2, [_s * 1.075 - .045, _s * 1.075 + .045, _z - .045, _z + .045], "k", 0.3, z=6)
for _k in "AB":
    _r = _ly["stair_" + _k]; _bx(_o2, _r, "#ffffff", 1.0, z=5)
    for _j in range(1, 8): sh.ax.plot([_X(_r[2] + (_r[3] - _r[2]) * _j / 8)] * 2, [_o2 - _r[0] * _K, _o2 - _r[1] * _K], "k", lw=0.5, zorder=5.2)
sh.t(_X(-1.0), _o2, f"aisle {_r6['cellar']['aisle_m']:.2f} m; dashed: floor beams overhead", size=6, ha="center", va="center", role="ref", src=_e6); _lb(_o2, [-_cx - .55, -_cx, -6.2, 2.5], "racks, 2.06 m high"); _lb(_o2, [_cx, _cx + .55, -4.5, 2.5], "racks")
_bx(_o2, [1.25, 1.95, 0.2, 6.0], "none", 0.7, "--"); _lb(_o2, [1.25, 1.95, 0.2, 6.0], "galley waste water and pipes: keep outside the posts")
# section
_sx, _sy = 12.65, 7.38; _R = 3.70; _th = np.linspace(0, 2 * math.pi, 121); _P = lambda x, y: (_sx + x * _K, _sy + (y - 1.275) * _K)
sh.t(10.25, 9.72, "3  Across the room, with the cellar", size=8, weight="bold", role="ref"); sh.ax.plot([_sx + _R * _K * math.cos(t) for t in _th], [_sy + _R * _K * math.sin(t) for t in _th], "k", lw=1.6, zorder=3)
def _sb(x0, x1, y0, y1, fc="#fff", lw=0.8, ls="-"): a = _P(x0, y0); sh.ax.add_patch(Rectangle(a, (x1 - x0) * _K, (y1 - y0) * _K, fc=fc, ec="k", lw=lw, ls=ls, zorder=4))
_sb(-3.44, 3.44, -.03, 0, "k"); _sb(-3.40, 3.40, -.15, -.03, "#d5dade")
for _s in (-1, 1): _sb(_s * 1.075 - .03, _s * 1.075 + .03, -2.26, -.15, "k", 0.3)
_sb(-1.05, 1.05, -2.29, -2.25, "#8d969c"); _sb(-_cx - .55, -_cx, -2.25, -.19, "#e9e2d3"); _sb(_cx, _cx + .55, -2.25, -.19, "#e9e2d3"); _sb(-3.395, -2.845, 0, 2.3, "#e9e2d3"); _sb(-2.345, -.895, 0, 2.3, "#e9e2d3"); _sb(2.49, 3.44, 0, 2.0, "#cfe0d4")
for _x, _y in ((0, -2.25), (1.75, 0)): sh.ax.add_patch(_Circ(_P(_x, _y + 1.68), 0.12 * _K, fc="#2f3b46", ec="none", zorder=6)); sh.ax.plot([_P(_x, 0)[0]] * 2, [_P(0, _y + .05)[1], _P(0, _y + 1.52)[1]], color="#2f3b46", lw=5, zorder=6, solid_capstyle="round")
sh.t(*_P(2.965, 1.0), "dryer", size=6, ha="center", va="center", role="ref"); sh.t(*_P(-1.62, 1.15), "food racks", size=6, ha="center", va="center", role="ref"); sh.t(*_P(2.2, -1.1), "pipes", size=6, ha="center", va="center", role="ref"); sh.t(*_P(-2.15, -1.1), "free", size=6, ha="center", va="center", role="ref")
sh.t(*_P(0, -2.62), "", size=6, role="ref"); sh.ax.annotate("", _P(4.05, -.15), _P(4.05, -2.25), arrowprops=dict(arrowstyle="<|-|>", lw=0.9), zorder=5); sh.t(_P(4.12, 0)[0], _P(0, -1.2)[1], f"{_r6['cellar']['headroom_m']:.2f} m\nto stand", size=6, va="center", role="ref", src=_e6)
_cs = _r6["crew_steps"]; _g = _r6["cellar"]; _kk = _r6["cellar_kg"]; _F = _r6["F_cost_if_only_the_overflow_waits"]
y = sh.table(9.85, 4.86, ["People", "Food for a Mars stay (m3)", "Fits upstairs (m3)", "Left over (m3)", "If fetched: trips, hours outside"], [(n, f"{_cs['need_m3'][n]:.1f}", f"{_r6['kept_up_m3']:.1f}", f"{_cs['over_m3'][n]:.1f}", f"{_F[n]['trips']}, {_F[n]['hours']}") for n in ("4", "8", "15")], [0.65, 1.7, 1.25, 1.1, 1.95], src_rows=[_e6] * 3, size=6.2, rowh=0.17, title="4  How many people's food fits (reserve and packing counted)")
y = notes(sh, 9.85, y - 0.26, [
  (f"The racks drawn before held {_r6['drawn_m3']:.1f} m3; a Mars stay for 15 needs {_r6['need_m3']['Mars']:.1f}. With the machines in, {_r6['kept_up_m3']:.1f} m3 stay: enough for 5 people on Mars, or 12 on the Moon with four deliveries (E-536).", _e6),
  ("Until a cellar is built, packed food that does not fit waits in the lander it came in. The food reserve always stays inside.", _e6),
  (f"The cellar would add about {_kk['total'] - 36:.0f} kg, a guess. By weight it pays after about 3 stays of 15 people; it saves {_F['15']['hours']} hours outside in each.", _e6),
  ("Both stairs fit between two floor beams at 70 degrees. No gas line or bottle may go in the cellar; its fan moves 200 m3/h.", _e6),
  ("Metal work stays in its own closed room, away from food.", _e6)], w=6.4, size=6.2)
sh.hold(9.85, y - 0.06, "Drying cabinet, thresher and root store: places set; feeds, controls and grain dust open (E-523, E-536)", "OI-615")
sh.hold(9.85, y - 0.27, "Repair room: place set (D-513); chips, nitrogen, noise and proof tests of made parts open (E-533, E-536)", "OI-627")
sh.hold(9.85, y - 0.48, "Food that waits in the lander: warmth, a carrying box, and whether to build the cellar (E-536)", "OI-631")
save(sh, "D-513_Commons_floor_plan_and_cellar", holdpos=(0.45, 2.05), holdw=[0.65, 7.0, 0.7])
