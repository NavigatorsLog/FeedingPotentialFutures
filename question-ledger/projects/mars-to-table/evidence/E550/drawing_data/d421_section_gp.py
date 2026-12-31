# ---------------- D-421 (E-551): the habitat next door ----------------
from matplotlib.patches import Circle, Rectangle, Polygon, Ellipse
_e51 = ["E-551"]; _r51 = json.load(open("../E551/results_E551.json")); _i51 = json.load(open("../E551/inputs_E551.json")); _v51 = lambda k: _i51[k]["v"]
sh = S("D-421"); sh.scale = "As noted"; head(sh, "Which published habitat could stand beside the food system, what fits through the door between them, and what has to go round it (E-551). Read from papers: none of these is built. Dimensions in m.")
_A = sh.ax
# 1 three openings
_k = 1 / .85; _y0 = 6.95; sh.t(0.45, 9.78, "1  Three doors, and who fits (1 in = 0.85 m)", size=8, weight="bold", role="ref")
def _man(x, h, st=False):
    _q = _k * (h / 1.78); _A.add_patch(Circle((x, _y0 + 1.62 * _q), .115 * _q, fc="#c9ced2", ec="#6b7479", lw=.7, zorder=4)); _A.add_patch(Polygon([(x - .24 * _q, _y0 + 1.42 * _q), (x + .24 * _q, _y0 + 1.42 * _q), (x + .17 * _q, _y0 + .82 * _q), (x + .15 * _q, _y0), (x + .02 * _q, _y0), (x, _y0 + .74 * _q), (x - .02 * _q, _y0), (x - .15 * _q, _y0), (x - .17 * _q, _y0 + .82 * _q)], closed=True, fc="#c9ced2", ec="#6b7479", lw=.7, zorder=4))
for _x, _w, _h, _n, _t in ((1.35, 1.02, 2.032, "ours, D-404", "19 of 19 loads"), (3.15, 1.016, 1.524, "NASA study", "19 of 19 loads; stoop"), (4.90, .80, .80, "docking standard", "6 of 19 loads")):
    if _h > 1: _A.add_patch(Rectangle((_x - _w / 2 * _k, _y0), _w * _k, _h * _k, fc="#ffffff", ec="k", lw=1.6, zorder=3))
    else: _A.add_patch(Circle((_x, _y0 + .85 * _k), .40 * _k, fc="#ffffff", ec="k", lw=1.6, zorder=3))
    sh.t(_x, _y0 - .10, _n, size=6.5, weight="bold", ha="center", va="top", role="ref"); sh.t(_x, _y0 - .25, f"{_w:.2f} x {_h:.2f}" if _h > 1 else "0.80 round", size=6, ha="center", va="top", role="ref", src=_e51); sh.t(_x, _y0 - .39, _t, size=6, ha="center", va="top", role="ref", src=_e51)
_man(1.35, 1.78); _man(3.15, 1.40); _A.add_patch(Rectangle((4.90 - .275 * _k, _y0 + (.85 - .10) * _k), .55 * _k, .20 * _k, fc="#dfe9d5", ec="k", lw=.7, zorder=4)); sh.t(4.90, _y0 + .98 * _k, "grow tray", size=6, ha="center", va="bottom", role="ref", zorder=5)
# 2 the proposal
sh.t(6.35, 9.78, "2  Proposed: people and small lines through the door, the heavy lines round it (not to scale)", size=8, weight="bold", role="ref")
_A.add_patch(Rectangle((6.45, 7.95), 2.75, .95, fc="#e8f1e4", ec="k", lw=1.2, zorder=3)); sh.t(7.82, 8.42, "food system, corridor", size=7, ha="center", va="center", role="ref", zorder=5)
_A.add_patch(Rectangle((9.20, 8.22), .75, .42, fc="#fff3b0", ec="k", lw=1.0, zorder=3)); sh.t(9.57, 8.43, "adapter", size=6, ha="center", va="center", role="ref", zorder=5)
for _y in (8.05, 6.95): _A.add_patch(Rectangle((9.95, _y), 2.9, .78, fc="#dbe7f1", ec="k", lw=1.2, zorder=3)); sh.t(11.40, _y + .39, "habitat for 8" if _y > 8 else "a second one, 8 more", size=7, ha="center", va="center", role="ref", src=_e51, zorder=5)
_A.add_patch(Rectangle((11.10, 7.73), .6, .32, fc="#fff3b0", ec="k", lw=1.0, zorder=3))
_A.plot([7.0, 7.0, 13.6, 13.6], [8.90, 9.30, 9.30, 8.70], color="#1f6fb2", lw=2.4, zorder=2); _A.plot([7.3, 7.3, 13.9, 13.9], [8.90, 9.42, 9.42, 8.70], color="#c0392b", lw=1.6, zorder=2); _A.plot([7.6, 7.6, 10.4, 10.4], [8.90, 9.10, 9.10, 8.83], color="#c9a400", lw=1.4, zorder=2)
_A.add_patch(Rectangle((13.15, 8.05), 1.35, .65, fc="#eceff1", ec="k", lw=1.0, zorder=3)); sh.t(13.82, 8.37, "radiators\nand reactors", size=6.5, ha="center", va="center", role="ref", zorder=5)
sh.t(14.05, 9.36, "cooling, 90 mm or more;\npower", size=6, va="center", role="ref", src=_e51); sh.t(10.55, 9.06, "carbon dioxide; exhaust air", size=6, va="center", role="ref", src=_e51)
sh.t(6.45, 7.72, "Through the adapter: people, carts, drinking and\nwaste water, oxygen, data, and air: 56% of ours,\nor all of it with two more lines of 150 mm.", size=6, va="top", role="ref", src=_e51)
# 3 neighbours
_P = _v51("people"); _m = _r51["modules_for"]; _st = _v51("stay_days")
_y3 = sh.table(0.45, 6.05, ["Habitat", "People each", "For our 15", "For the first 4", "Its stay (days)", "Covers ours", "State"], [
 ("Italian module for the Moon Base", "2", str(_m["MPH"]["15 people"]), str(_m["MPH"]["4 people"]), "up to 30", "no", "agreed 2026-12; not before 2033"), ("NASA surface habitat", "2", str(_m["NASA surface habitat"]["15 people"]), str(_m["NASA surface habitat"]["4 people"]), "30", "no", "concept"),
 ("Common Habitat, Moon and Mars", "8", str(_m["Common Habitat"]["15 people"]), str(_m["Common Habitat"]["4 people"]), "370 to 624", "yes", "NASA study, 2021"), ("Folding habitat, 350 m3 (Max Space)", "not said", "", "", "not said", "", "ground tests; doors not published")],
 [2.45, .8, .75, .9, .95, .8, 2.0], src_rows=[["E-551", "SRC-503"], ["E-551", "SRC-504"], ["E-551", "SRC-502"], ["E-551", "SRC-505"]], size=6.2, rowh=.18, title="3  Neighbours on paper")
# 4 lines
_f = _r51["lines"]["full base"]; _q = lambda k, u, d=0: (f"{_f[k]['need']:,.{d}f} {u}", f"{_f[k]['room']:,.{d}f} {u}", f"{100 * _f[k]['share']:.0f}%" if _f[k]["share"] < 1 else "enough")
_y4 = sh.table(0.45, _y3 - .42, ["What we need at the habitat end", "Ours", "NASA's adapter can take", "Share"], [("Air, at 5 m/s", *_q("air", "m3/h")), ("Cooling water, at 2 m/s and 6 K", *_q("cooling", "kW")), ("Power, aluminium for each pole", *_q("power", "kcmil")), ("Drinking water", *_q("water", "kg a day")), ("Galley waste water", *_q("waste water", "L a day")), ("Carbon dioxide", "3.7 kg/h", "no line", "none"), ("Exhaust air of the commons", "70 m3/h", "no line", "none")], [2.75, 1.45, 1.75, .8], src_rows=[["E-551", "SRC-501"]] * 7, size=6.2, rowh=.17, title="4  Lines through the door: only the two water lines fit")
_e4 = _r51["lines"]["early base, 4 people"]
notes(sh, 9.55, 6.05, [("Reference home for 15: two Common Habitats, on the Moon and on Mars. Early crew of 4: one of them, or two Italian modules beside G1 and G2 (DR-235) [CL].", _e51),
 ("The door: 1.02 x 1.52 m is enough for all 19 loads tried, from a stretcher to the oven, with 25 mm to spare. People stoop. Ours stays taller, so nothing has to change on our side.", _e51 + ["E-139"]),
 (f"Cooling is the big one: {_f['cooling']['need']:.0f} kW against {_f['cooling']['room']:.1f}. Even the first 4 people, with G1, G2 and the commons, need {_e4['cooling']['need']:.0f} kW. Our heat has to go to radiators outside, by its own pipe.", _e51),
 ("Our cabin air is NASA's: case A is 56.5 kPa with 34% oxygen, as its habitats use.", ["SRC-504"]),
 ("NASA pays three firms to try out ways of joining modules, until 2027-09-30, and sets its standard after that (SRC-506). Until then our end of the joint stays a part that can be changed.", ["SRC-506"]),
 ("Not known: the Italian module's doors, floor heights on both sides, the shape of the ground, and whether anyone will build a Common Habitat.", _e51)], w=6.9, size=6.2)
sh.hold(14.05, 9.12, "Lines round the outside of the habitat door: route, valves, shield, joint (E-551)", "OI-640"); sh.hold(9.24, 7.98, "Habitat hatch HT-SP-01 size: IDSS passage or larger", "OI-226")
save(sh, "D-421_Habitat_next_door", holdpos=(0.45, 1.95), holdw=[0.6, 5.0, 0.62])
