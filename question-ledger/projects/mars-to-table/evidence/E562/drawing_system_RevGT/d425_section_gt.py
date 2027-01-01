# ---------------- D-425 (E-562): what holds the pipes, gutters and ducts of a growth room ----------------
from matplotlib.patches import Circle, Rectangle, Polygon
_e62 = ["E-562"]; _S62 = json.load(open("../E562/sheet_E562.json")); _F62 = {g: json.load(open(f"../E562/fr_{g}.json")) for g in ("G1", "G2", "G3", "G4")}; _J62 = json.load(open("../E562/judge_E562.json")); _H62 = json.load(open("../E562/hj_E562.json")); _M62 = json.load(open("../E562/mass_E562.json")); _R62 = json.load(open("../E562/rest_E562.json"))
sh = S("D-425"); sh.scale = "As noted"; head(sh, "How every pipe, gutter and hose of a growth room is held, and how it can move when the room gets cold (E-562). Drawn for G1; G2 to G4 follow the same rules. Dimensions in m.")
_A = sh.ax; _SV = {"Plant food to the shelves": "#2e8b57", "Plant food back (drains)": "#8a5a2b", "Plant food, main": "#2e8b57", "The room's own cooling": "#e0762f", "Cooling from the habitat": "#2b6fb3", "Emergency loop": "#7d4fb0", "Water, condensate, CO2": "#555555", "Fire water": "#b3261e"}
_L62 = _S62["rooms"]["G1"]["lines"]; _FR62 = [q + .5 for q in range(-7, 7)]
_HW = min(r['half_width_m'] for r in json.load(open('../E562/endbeam_E562.json'))['rows'])
# 1 plan under the floor, 2 plan above it
def _plan(x0, y0, k, low, title):
    X = lambda z: x0 + (z + 8.8) * k; Y = lambda x: y0 + (3.75 - x) * k; sh.t(x0, Y(-3.75) + .28 if False else y0 + 7.5 * k + .12, title, size=8, weight="bold", role="ref")
    _A.add_patch(Polygon([(X(-6.83), Y(-3.6)), (X(6.83), Y(-3.6))] + [(X(6.83 + 1.83 * math.cos(t)), Y(3.6 * math.sin(t))) for t in [-math.pi / 2 + math.pi * i / 40 for i in range(41)]] + [(X(-6.83 - 1.83 * math.cos(t)), Y(3.6 * math.sin(t))) for t in [math.pi / 2 - math.pi * i / 40 for i in range(41)]], closed=True, fc="#fbfbfa", ec="k", lw=1.0, zorder=1))
    if low:
        for z in _FR62: _A.add_patch(Rectangle((X(z) - .012, Y(3.37)), .024, 6.74 * k, fc="#c9ced3", ec="none", zorder=2)); [_A.add_patch(Rectangle((X(z) - .03, Y(s * 1.075) - .03), .06, .06, fc="#8d949a", ec="none", zorder=3)) for s in (-1, 1)]
        for z, h in [(s * z, h) for s in (-1, 1) for z, h in ((7.5, 3.14), (8.4, _HW))]: _A.add_patch(Rectangle((X(z) - .012, Y(h)), .024, 2 * h * k, fc="#c9ced3", ec="none", zorder=2))
    else:
        for s in (-1, 1):
            for a, b in ((.53, 1.68), (2.72, 3.33)):
                for z0, z1 in ((-6.2, -1.4), (1.4, 6.2)): _A.add_patch(Rectangle((X(z0), Y(max(s * a, s * b))), (z1 - z0) * k, (b - a) * k, fc="#e9f1e4", ec="#b9c8b0", lw=.4, zorder=2))
    if not low:
        for q in _S62["rooms"]["G1"]["gutters"]: _A.plot([X(q["P"][0][2]), X(q["P"][1][2])], [Y(q["P"][0][0]), Y(q["P"][1][0])], color="#c9a27a", lw=1.0, zorder=3)
    for l in _L62:
        P = l["P"]; seg = []
        for p, q in zip(P, P[1:]):
            if ((p[1] + q[1]) / 2 < -.05) == low: _A.plot([X(p[2]), X(q[2])], [Y(p[0]), Y(q[0])], color=_SV.get(l["s"], "#999999"), lw=max(.5, min(2.6, l["od"] / 38)), solid_capstyle="round", zorder=5)
        for h in l["holds"]:
            c = h["c"]
            if (c[1] < -.05) == low: _A.plot([X(c[2])], [Y(c[0])], marker="D" if h["grip"] else "o", ms=3.4 if h["grip"] else 1.5, mfc="#ffd400" if h["grip"] else "k", mec="k", mew=.4 if h["grip"] else 0, ls="none", zorder=8)
    return X, Y
_X1, _Y1 = _plan(.45, 6.00, 1 / 2.15, True, "1  Under the floor, seen from above; the hatch is on the left (1 in = 2.15 m)"); _X2, _Y2 = _plan(.45, 2.02, 1 / 2.15, False, "2  Above the floor, seen from above (1 in = 2.15 m)")
_lx = .45
for n, c in (("plant food out", "#2e8b57"), ("back", "#8a5a2b"), ("cooling", "#e0762f"), ("habitat", "#2b6fb3"), ("emergency", "#7d4fb0"), ("water, CO2", "#555555"), ("fire", "#b3261e")):
    _A.plot([_lx, _lx + .18], [5.80, 5.80], color=c, lw=2.0, zorder=5); sh.t(_lx + .22, 5.80, n, size=6, va="center", role="ref"); _lx += .30 + .062 * len(n) + .12
_A.plot([_lx + .05], [5.80], marker="o", ms=2, color="k", ls="none"); sh.t(_lx + .13, 5.80, "hold: pipe can slide", size=6, va="center", role="ref"); _A.plot([_lx + 1.35], [5.80], marker="D", ms=3.6, mfc="#ffd400", mec="k", mew=.4, ls="none"); sh.t(_lx + 1.43, 5.80, "the one grip", size=6, va="center", role="ref")
# 3 seven ways to hold
_dx0, _dy0 = 9.10, 8.02; sh.t(_dx0, 9.72, "3  Seven details (not to scale)", size=8, weight="bold", role="ref"); _ST, _PI, _AR = "#8d949a", "#2e8b57", "#333333"
def _cap(i, a, b): sh.t(_dx0 + 1.06 * i + .46, _dy0 - .12, a, size=6, ha="center", weight="bold", role="ref"); sh.t(_dx0 + 1.06 * i + .46, _dy0 - .25, b, size=5.6, ha="center", role="ref")
def _ri(x, y, r=.11, c=_PI): _A.add_patch(Circle((x, y), r + .035, fc="#dfe3e6", ec="k", lw=.6, zorder=6)); _A.add_patch(Circle((x, y), r, fc="#ffffff", ec=c, lw=2, zorder=7))
def _bar(x, y, w, h, fc="#b7bdc3"): _A.add_patch(Rectangle((x, y), w, h, fc=fc, ec="k", lw=.5, zorder=5))
_o = lambda i: _dx0 + 1.06 * i
_bar(_o(0) + .06, 9.32, .80, .16, _ST); _ri(_o(0) + .46, 8.72); _bar(_o(0) + .43, 8.86, .06, .46); _cap(0, "a  straight", "to beam or rack")
_bar(_o(1) + .66, 8.20, .16, 1.28, _ST); _ri(_o(1) + .26, 8.50); _bar(_o(1) + .23, 8.64, .06, .46); _bar(_o(1) + .23, 9.04, .43, .06); _cap(1, "b  bent", "to a rack post")
_bar(_o(2) + .12, 8.20, .18, 1.28, _ST); _bar(_o(2) + .30, 8.84, .44, .035); _A.add_patch(Rectangle((_o(2) + .66, 8.20), .10, 1.28, fc="#ffffff", ec=_PI, lw=1.6, zorder=6)); _bar(_o(2) + .63, 8.78, .16, .16, "#dfe3e6"); _A.patches[-1].set_zorder(7); _cap(2, "c  flat strip", "pipe beside a post")
_bar(_o(3) + .08, 9.18, .16, .26, _ST); _bar(_o(3) + .68, 9.18, .16, .26, _ST); _A.add_patch(Polygon([(_o(3) + .30, 9.10), (_o(3) + .30, 8.82), (_o(3) + .62, 8.82), (_o(3) + .62, 9.10)], closed=False, fill=False, ec="#8a5a2b", lw=2.2, zorder=6)); _A.plot([_o(3) + .22, _o(3) + .22, _o(3) + .70, _o(3) + .70], [9.18, 8.77, 8.77, 9.18], color="k", lw=1.1, zorder=5); _cap(3, "d  gutter hook", "both ends of each")
_A.add_patch(Rectangle((_o(4) + .02, 8.80), .42, .20, fc="#fff", ec="#8a5a2b", lw=1.6, zorder=5)); _A.add_patch(Rectangle((_o(4) + .50, 8.80), .40, .20, fc="#fff", ec="#8a5a2b", lw=1.6, zorder=5)); _A.add_patch(Rectangle((_o(4) + .30, 8.75), .34, .30, fc="#dfe3e6", ec="k", lw=.6, alpha=.75, zorder=6)); _A.annotate("", xy=(_o(4) + .72, 9.20), xytext=(_o(4) + .22, 9.20), arrowprops=dict(arrowstyle="<|-|>,head_length=0.3,head_width=0.1", color=_AR, lw=.8)); sh.t(_o(4) + .47, 9.28, "slides", size=5.6, ha="center", role="ref"); _cap(4, "e  sleeve", "joins of drains")
_bar(_o(5) + .02, 8.62, .26, .42, "#4a90c2"); sh.t(_o(5) + .15, 8.52, "pump", size=5.6, ha="center", role="ref"); _hz = [(_o(5) + .28 + .36 * t, 8.83 + .035 * math.sin(4 * math.pi * t)) for t in [i / 30 for i in range(31)]]; _A.plot([p[0] for p in _hz], [p[1] for p in _hz], color="#222222", lw=4, zorder=6); _A.add_patch(Rectangle((_o(5) + .64, 8.77), .28, .12, fc="#fff", ec=_PI, lw=1.6, zorder=5)); _cap(5, "f  hose", "pumps, 8 mains")
_A.add_patch(Rectangle((_o(6) + .06, 8.52), .80, .86, fc="#eef1f3", ec="k", lw=.6, zorder=3)); _bar(_o(6) + .06, 8.52, .80, .07, _ST); _ri(_o(6) + .46, 8.80, .06, "#b3261e"); _bar(_o(6) + .44, 8.59, .04, .12); _A.patches[-1].set_zorder(6); sh.t(_o(6) + .46, 9.18, "air duct", size=5.6, ha="center", role="ref"); _cap(6, "g  in a duct", "fire pipe on its frame")
# 4, 5 tables
_rg6 = lambda a, d=0: f"{a[0]:.{d}f}" if round(a[0], d) == round(a[1], d) else f"{a[0]:.{d}f} to {a[1]:.{d}f}"; _T62 = _S62["table"]; _sp = {"Plant food to the shelves": "1.2 to 3.5", "Plant food back (drains)": "1.05", "The room's own cooling": "2.0 or 2.7", "Cooling from the habitat": "2.7 or 3.5", "Emergency loop": "1.5", "Water, condensate, CO2": "1.0 to 1.5", "Fire water": "1.2 or 1.5"}
_on = lambda s: ", ".join({"floor frame": "floor beams", "duct frame": "duct frames", "own rail": "own rail", "end plate": "end wall"}.get(k, k) for k, _ in _T62[s]["on"][:3])
_rows = [(s, _sp[s], _rg6(_T62[s]["m"]), _rg6(_T62[s]["holds"]), _on(s)) for s in _sp]; _nh = [_J62[g]["holds"] for g in _F62]; _rows.append(("All", "", "", _rg6([min(_nh), max(_nh)]), "")); _rows.append(("Gutters", "both ends", "86 pieces", "172 hooks", "shelf edges"))
_y = sh.table(9.10, 7.42, ["In one room", "At most apart (m)", "Pipe (m)", "Holds", "They stand on"], _rows, [2.05, 1.22, .80, .90, 2.48], src_rows=[["SRC-515", "E-562"]] * len(_rows), size=5.9, rowh=.155, title="4  How many holds, and on what")
_w = lambda k, i=0: max(float(_F62[g][k][i][0]) for g in _F62); _sl = min(float(_F62[g]["slope_kept"][0][0]) for g in _F62); _rel = max(float(_F62[g]["slip_in_a_sleeve_mm"][0][0]) for g in _F62); _cold = max(_R62[g]["coldest_C"]["first"] for g in _F62); _kg = [_M62[g]["total_kg"] for g in _F62]
_rows = [("Sag, full of water, on Earth (mm)", f"{_w('sag_mm'):.1f}", "5"), ("Stress range from warm to -61 C (MPa)", f"{_w('stress_range_MPa'):.0f}", "172"), ("Push on one hold (N)", f"{_w('push_N'):.0f}", "500"), ("Slide in a sleeve (mm)", f"{_rel:.1f}", "10"), ("Fall left in a drain, full, on Earth (%)", f"{100 * _sl:.0f}", "50, at least"), ("Nearest thing to any hold (mm)", f"{min(_J62[g]['nearest_mm'] for g in _F62):.1f}", "5, at least"), ("Coldest room before a limit breaks (C)", f"{_cold:.0f}", "no rule"), ("Weight of all holds, hooks and hoses, one room (kg)", _rg6([min(_kg), max(_kg)]), "no rule")]
_y = sh.table(9.10, _y - .40, ["Worst of the four rooms", "Found", "Allowed"], _rows, [4.10, 1.35, 2.00], src_rows=[_e62] * len(_rows), size=5.9, rowh=.155, title="5  Weight, heat and cold")
notes(sh, 9.10, _y - .28, [("Aluminium floor and shell shrink more than titanium pipe. If every hold gripped, one would be pushed with 35 kN. So all that is joined stiffly has one grip and slides through its other holds (DR-241).", _e62 + ["DR-241"]), ("Drains are joined with sleeves; pumps and the eight plant food mains have hoses.", _e62 + ["DR-241"]), ("Three short rails stand where nothing firm is near: one for the fire pipes in front of the racks, 2.73 up; two under a collector.", _e62),
 ("In G3 and G4 the own cooling pipes are 83 mm thick with foam and lie 95 mm apart (D-321).", _e62 + ["D-321"]), ("Distances follow a maker's table (SRC-515). Gutters are light brown in view 2. Cables: D-424. Corridor: D-423.", ["SRC-515", "D-424", "D-423"])], w=7.4, size=6.1)
sh.hold(.45, 1.72, "Growth rooms: makers and tests of clamps, sleeves and hoses; shaking in flight; rods of the air ducts (E-562)", "OI-644")
save(sh, "D-425_What_holds_the_pipes_of_a_growth_room", holdpos=(0.45, 1.30), holdw=[0.6, 5.35, 0.62])
