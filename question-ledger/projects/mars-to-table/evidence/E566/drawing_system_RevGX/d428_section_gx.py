# ---------------- D-428 (E-566): the waste loop corner of the commons, every machine, pipe and vent in its place ----------------
_j = json.load(open("../E566/judge_E566.json")); _ly6 = json.load(open("../E566/layout_E566.json"))["chosen"]; _in6 = {k: v["v"] for k, v in json.load(open("../E566/inputs_E566.json")).items() if k != "_about"}; _e66 = ["E-566"]
from matplotlib.patches import Circle as _C4
sh = S("D-428"); sh.scale = "1 in = 0.62 m"; head(sh, "The corner of the commons where waste becomes plant food again: digester, burner, press, nitrifier and ash tank, with room to work at each, and every pipe, valve and vent of D-500 and D-501 in its place (E-566).")
_k4 = 1 / .62; _ox, _oy = .62, 9.30; _X4 = lambda x: _ox + (x + 3.44) * _k4; _Y4 = lambda z: _oy - (z + .55) * _k4   # plan: room's x to the right, z down
def _r4(x0, x1, z0, z1, fc="#fff", lw=.9, ls="-", z=4): sh.ax.add_patch(Rectangle((_X4(x0), _Y4(z1)), (x1 - x0) * _k4, (z1 - z0) * _k4, fc=fc, ec="k", lw=lw, ls=ls, zorder=z))
def _t4(x, z, s, size=6, w="normal"): sh.t(_X4(x), _Y4(z), s, size=size, ha="center", va="center", role="ref", weight=w)
sh.t(.45, 9.72, "1  Seen from above", size=8, weight="bold", role="ref"); _r4(-3.44, -.60, -.545, -.495, "#8d969c", .5); _r4(-3.44, -.60, 2.225, 2.275, "#8d969c", .5); sh.ax.plot([_X4(-3.44)] * 2, [_Y4(-.55), _Y4(2.27)], "k", lw=1.6, zorder=3)
_th = _ly6["things"]; _r4(*[-3.355, -1.80, .785, 2.205], "#eef1f3", 1.2); sh.ax.add_patch(_C4((_X4(-2.58), _Y4(1.51)), .625 * _k4, fc="#d9e0e4", ec="k", lw=1, zorder=5)); _t4(-2.58, 1.51, "digester\nBR-C1", 6.5, "bold"); _t4(-3.0, .71 + .17, "", 6); sh.ax.add_patch(_C4((_X4(-1.985), _Y4(.965)), .135 * _k4, fc="#f4d03f", ec="k", lw=.8, zorder=6)); _t4(-1.985, .965, "SCR")
for _n, _s, _f in (("TOX-C1", "burner\nTOX-C1", "#f7dfd0"), ("hopper of BR-C1", "hopper", "#fff"), ("NIT-C1", "", "#fff"), ("PR-C1", "press\nPR-C1", "#fff"), ("TK-RN-C1", "", "#fff")):
    _b = _th[_n]
    if _n in ("NIT-C1", "TK-RN-C1"): _c = ((_b[0] + _b[1]) / 2, (_b[2] + _b[3]) / 2); sh.ax.add_patch(_C4((_X4(_c[0]), _Y4(_c[1])), (_b[1] - _b[0]) / 2 * _k4, fc="#cfe0d4", ec="k", lw=1, zorder=4)); _t4(_c[0], _c[1], "nitrifier\nNIT-C1" if _n[0] == "N" else "ash tank\nTK-RN-C1")
    else: _r4(*_b, _f); _t4((_b[0] + _b[1]) / 2, (_b[2] + _b[3]) / 2, _s)
sh.ax.add_patch(_C4((_X4(-1.8425), _Y4(-.36)), .115 * _k4, fc="#b9d7d2", ec="k", lw=.8, zorder=4)); _t4(-1.8425, -.36, "N2"); _r4(-1.35, -1.07, -.495, -.36, "#d7e6f2", .7); sh.t(_X4(-1.22), _Y4(-.28), "F-RN-C1", size=6, ha="center", va="center", role="ref"); sh.ax.plot([_X4(-1.62), _X4(-1.56), _X4(-1.50)], [_Y4(-.43)] * 3, "o", ms=2.6, color="#b3541e", zorder=6)
_r4(-1.73, -1.04, -.21, .48, "none", .8, ":", 3); _t4(-1.385, .16, "0.69 x 0.69 m\nto work", 6); _r4(-2.54, -1.85, .095, .785, "none", .8, ":", 3); _t4(-2.19, .30, "place before\nthe box")
import numpy as np
sh.ax.plot([_X4(-2.537), _X4(-2.537 + .695 * math.cos(1.30))], [_Y4(.80), _Y4(.80 - .695 * math.sin(1.30))], color="#1f6fb2", lw=2, zorder=7); sh.t(_X4(-.52), _Y4(1.08), "way in,\n0.67 m", size=6, ha="left", va="center", role="ref", src=_e66); sh.ax.annotate("", (_X4(-1.02), _Y4(1.08)), (_X4(-.54), _Y4(1.08)), arrowprops=dict(arrowstyle="-|>", lw=1), zorder=6)
sh.t(_X4(-2.0), _Y4(2.44), "outer wall left, corridor end of the room above; SCR: gas scrubber; N2: nitrogen; red dots: drains", size=6, ha="center", va="center", role="ref")
# flows
def _ch(x, y, names, c, w=.92, gap=.16):
    for _i, _n in enumerate(names):
        sh.ax.add_patch(Rectangle((x, y - .13), w, .26, fc="#fff", ec=c, lw=1, zorder=4)); sh.t(x + w / 2, y, _n, size=5.9, ha="center", va="center", role="ref")
        if _i < len(names) - 1: sh.ax.annotate("", (x + w + gap, y), (x + w, y), arrowprops=dict(arrowstyle="-|>", lw=1, color=c, mutation_scale=7), zorder=6)
        x += w + gap
sh.t(6.15, 9.72, "2  In which order things flow", size=8, weight="bold", role="ref")
for _q, (_n, _l, _c) in enumerate((("Gas OG-C1-02", ["BR-C1", "scrubber SCR", "check CV-OG", "shut-off XV-OG", "arrestor FA-01", "burner"], "#a8322a"), ("Exhaust", ["box EN-C1-03", "arrestor FA-02", "burner box", "fan FN-C1-02", "catalyst CAT", "sorbent SB", "A-C1-01"], "#5b6b78"), ("Water", ["BR-C1", "pump P-BR", "press PR-C1", "pump P-PR", "nitrifier", "ash tank", "pump P-RN", "filters F-RN"], "#2e8b57"))):
    sh.t(6.15, 9.42 - .46 * _q, _n, size=6.2, va="center", role="ref", weight="bold"); _ch(7.15, 9.42 - .46 * _q, _l, _c)
# table of rules
_a, _f, _o = _j["4 air"], _j["7 food"], _j["5 arrestor"]; _fl = _j["8 floor"]; _fb = _j["8 what E-537 left out"]; _v = _j["6 vents"]; _mn = {s: min(min(l) for l in _v["now"][s].values()) for s in _v["now"]}; _be = {s: min(min(l) for l in _v["before"][s].values() if l) for s in _v["before"]}
_rw = [("Machines, pipes and valves of the sheets missing in the 3D model", "50 of 106", "none"), ("Places for hands out of reach, floor or step up to 1.2 m", "19 of 49", f"{len(_j['3 reach']['fails'])} of {_j['3 reach']['places']}"), ("Air changes an hour round the digester, 12 needed", "no box", f"{_a['changes_h'][0]:.0f}"), ("Methane there if all gas leaks out, 1.1% allowed", "no box", f"{100 * _a['leak_methane_share'][0]:.1f}%"), ("Pipe from arrestor to burner, 1.27 m allowed", f"{_o['planted: before the scrubber, old pipe, m']:.1f} m", f"{_o['pipe_m']:.2f} m"), ("Relief heads of the rooms above the soil, Moon and Mars", f"{100 * _be['moon']:.0f} and {100 * _be['mars']:.0f} cm", f"{100 * _mn['moon']:.0f} and {100 * _mn['mars']:.0f} cm"), ("Floor beam under it, Earth twin, 241 MPa allowed", f"{_fb['beam_max_MPa']:.0f} MPa", f"{_fl['beam_max_MPa']:.0f} MPa"), ("Room for food, 42.4 m3 needed", "", f"{_f['total_m3']:.1f} m3")]
_y = sh.table(6.15, 7.92, ["What was asked", "Before", "Now"], _rw, [3.75, .95, .95], src_rows=[_e66] * len(_rw), size=6.2, rowh=.17, title="3  Result")
_I = _in6; _sz = lambda k: f"{_I[k]['w']:.2f} x {_I[k]['d']:.2f} x {_I[k]['h']:.2f}"
_mr = [("EN-C1-03", "box round the digester, glass door", "1.56 x 1.42 x 2.74", "107"), ("SCR-C1", "42 L of iron oxide, both pipes on the lid", "0.27 wide, 1.20", "60"), ("PR-C1", "screw press, 1.5 kW, an hour a day", "1.22 x 0.37 x 1.06", "206"), ("TK-RN-C1", "0.19 m3, ash dissolves", "0.55 wide, 1.02", "215"), ("FN-C1-02", "60 to 70 m3/h", _sz("FN-C1-02"), "3"), ("CAT-C1, SB-C1", "6 L and 15 to 20 L", "on the burner", "26"), ("FA-C1-01, -02", "flame arrestors", "DN 25 and 76 mm", "18"), ("F-RN-C1", "two filters in a row", "0.13 wide, 0.35", "12"), ("P-BR, P-PR, P-RN", "pumps, 0.05 kW each, new", "", "24"), ("CYL-N2-C1", "50 L nitrogen, for cleaning out", "0.23 wide, 1.45", "65"), ("F-DX-C1, FN-C1-03", "cleaner and fan, in the mill's box", _sz("F-DX-C1"), "28"), ("ESS-C1-01, F-GR-C1", "explosion stop; grease filter", "", "20"), ("KIT-CO2-C1, PFE-C1-02", "refuge kit; extinguisher", "", "20")]
sh.table(12.0, 7.92, ["Now in the model", "What", "Size (m)", "kg"], _mr, [1.32, 1.95, 1.12, .32], src_rows=[_e66] * len(_mr), size=5.9, rowh=.165, title="4  Machines that were missing (sizes [CL] or from a maker)")
_w = _j["9 weight"]
_yy = notes(sh, 6.15, _y - .22, [
 ("The corner is 1.10 m longer than before. One food rack and 1.1 m of another stood there; their food is in the cellar's back row, which now runs to stair B.", _e66),
 ("The box opens in its right half only: the burner stands before the left half. Everything in it that needs a hand is in the right front corner. Its door opens 75 degrees.", _e66),
 ("At the highest sulfide level of D-501 a full leak makes 45 ppm of hydrogen sulfide in the box. Open the door only after a gas test.", _e66 + ["E-194"]),
 ("Five vents, each on its own line with a shut-off inside and its head above the soil: OG-C1-09 digester, A-C1-12 its box, EV-C1-01 burner box, A-C1-07 exhaust, PSV-C1-02 cabin.", _e66),
 ("The relief heads of the growth rooms were drawn into the soil. They are 0.73 m longer now.", _e66),
 ("No sheet had anything that moves the digestate, the press water or the plant food won back. Three pumps do it now; the nitrifier runs into the ash tank by itself.", _e66),
 (f"Under the corner: beams 100 x 100 mm (5 mm and 1.5 mm) at three places, posts 1.08, 1.80 and 2.58 m out. E-537 had left the nitrifier out of its loads.", _e66),
 (f"New weight {_w['sum_t']:.1f} t with {_w['of_it_water_t']:.2f} t of water.", _e66)], title="Notes", w=5.6, size=6.2)
notes(sh, 12.0, 5.28, [("Cables of these machines and what holds the pipes come next (OI-642).", _e66), ("Two escape lamps hang on the digester's box, so nobody stands here in the dark (D-418). A sign there warns of the gas.", _e66), ("All of the burner's heat into 60 m3/h would make the exhaust about 110 K warmer than the room. Most small fans stop at 60 to 80 degC, and a catalyst wants more than 150. Fan and catalyst need a maker's word (hold).", _e66), ("The arrestor stood before the scrubber in the note of D-500 and after it in its drawing. It belongs next to the flame: at most 50 pipe widths.", _e66), ("Steps of at most 1.2 m as on D-426. Low things are reached on the knees.", _e66), ("Every place to the millimetre: evidence/E566/digester.json.", _e66)], title="Also", w=4.6, size=6.2)
sh.hold(12.0, 3.35, "Waste loop corner: makers, hot fan and catalyst, trial of press and pumps (E-566)", "OI-651")
save(sh, "D-428_Waste_loop_corner_of_the_commons", holdpos=(.45, 3.9), holdw=[.65, 4.0, .7])
