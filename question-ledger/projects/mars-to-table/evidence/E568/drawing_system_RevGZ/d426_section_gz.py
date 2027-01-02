# ---------------- D-426 (E-563): how a person reaches the high things of a growth room ----------------
from matplotlib.patches import Circle, Rectangle, Polygon
_e63 = ["E-563"]; _S63 = json.load(open("../E568/sheet_E568.json")); _W63 = json.load(open("../E563/mass_E563.json")); _K63 = json.load(open("../E563/jaws_E563_A4.json"))
sh = S("D-426"); sh.scale = "As noted"; head(sh, "Who reaches what, standing on what, and which things came down to hand height (E-563, E-568). Two bodies are checked: a short woman (5th percentile) and a tall man (95th). Dimensions in m.")
_A = sh.ax; _NEW, _OLD, _STP, _POL, _SK = "#0b7a4b", "#b3261e", "#333a40", "#d5782b", "#5b6b7a"
# 1 along the room
_k = 1 / 2.0; _X = lambda z: .62 + (z + 8.65) * _k; _Y = lambda y: 6.86 + y * _k; sh.t(.45, 9.72, "1  Along the room, hatch on the left (1 in = 2.0 m). Green: new place. Red ring: where it was", size=8, weight="bold", role="ref")
_A.add_patch(Rectangle((_X(-8.5), _Y(-.15)), 17.0 * _k, .15 * _k, fc="#8d949a", ec="none", zorder=2)); _A.plot([_X(-6.83), _X(6.83)], [_Y(4.95)] * 2, color="k", lw=.9); [_A.plot([_X(s * (6.83 + 1.82 * math.sin(a))) for a in [math.pi / 2 * i / 20 for i in range(21)]], [_Y(1.275 + 3.675 * math.cos(a)) for a in [math.pi / 2 * i / 20 for i in range(21)]], color="k", lw=.9) for s in (-1, 1)]
for a, b in ((-6.23, -1.37), (1.37, 6.23)):
    for y in (.12, 1.24, 2.68): _A.add_patch(Rectangle((_X(a), _Y(y)), (b - a) * _k, .10 * _k, fc="#cfd8c8", ec="none", zorder=2))
    for y in (1.07, 2.19, 4.03): _A.add_patch(Rectangle((_X(a), _Y(y)), (b - a) * _k, .05 * _k, fc="#fff2a8", ec="#b59b2a", lw=.3, zorder=2))
    for i in range(1, 8): _A.plot([_X(a + (b - a) * i / 8)] * 2, [_Y(4.02), _Y(4.09)], color="#7a6a1a", lw=.6, zorder=3)
_A.add_patch(Rectangle((_X(-7.94), _Y(0)), .51 * _k, 1.9 * _k, fc="#ffffff", ec="k", lw=.7, zorder=3)); _A.add_patch(Rectangle((_X(7.03), _Y(0)), .5 * _k, 1.95 * _k, fc="#e7ebee", ec="k", lw=.6, zorder=3))
for s in (-1, 1): _A.plot([_X(s * 1.29)] * 2, [_Y(0), _Y(3.05)], color="#8d949a", lw=2.2, zorder=3, solid_capstyle="butt")
for v, n in ((1.812, "short woman, 1.81"), (2.334, "tall man, 2.33")): _A.plot([_X(-8.3), _X(8.3)], [_Y(v)] * 2, color=_SK, lw=.7, ls=(0, (6, 3)), zorder=4); sh.t(_X(6.1), _Y(v) + .035, "reach of a " + n, size=5.8, ha="right", role="ref", src=["SRC-488"])
def _man(z, h, H, face=1, up=(0, 0)):   # a plain figure: feet at height h, body height H, hand at up
    s = H / 1.75; x, y = _X(z), _Y(h); u = _k * s; _A.add_patch(Circle((x, y + 1.64 * u), .105 * u, fc=_SK, ec="none", zorder=7)); _A.plot([x, x], [y + .88 * u, y + 1.46 * u], color=_SK, lw=4.6 * s, solid_capstyle="round", zorder=7); [_A.plot([x, x + d * .10 * u], [y + .88 * u, y + .03 * u], color=_SK, lw=2.6 * s, solid_capstyle="round", zorder=7) for d in (-1, 1)]
    _A.plot([x, _X(up[0])], [y + 1.42 * u, _Y(up[1])], color=_SK, lw=2.0 * s, solid_capstyle="round", zorder=8)
def _st(z, n, run, top, rise, face=1):   # a step seen from the side, high end at z
    L = run * (n - 1) + top; x0 = _X(z); _A.plot([x0 - face * L * _k, x0 - face * top * _k], [_Y(0), _Y(n * rise)], color=_STP, lw=1.1, zorder=6); [_A.plot([x0 - face * q * _k] * 2, [_Y(0), _Y(n * rise)], color=_STP, lw=1.1, zorder=6) for q in (0, top)]
    for i in range(n): a = L - run * i if i < n - 1 else top; b = a - (run if i < n - 1 else top); _A.plot([x0 - face * a * _k, x0 - face * b * _k], [_Y((i + 1) * rise)] * 2, color=_STP, lw=1.8, zorder=6)
    _A.plot([x0] * 2, [_Y(n * rise), _Y(n * rise + .95)], color="#c79a00", lw=1.5, zorder=6)
for o in _S63["old"]: _A.plot([_X(o[0])], [_Y(o[1])], marker="o", ms=5.2, mfc="none", mec=_OLD, mew=1.0, ls="none", zorder=9)
for i, (z, y, t, tz, ty, ha) in enumerate(_S63["points"]): _A.plot([_X(z)], [_Y(y)], marker="o", ms=4.2, mfc=_NEW if t[0] == "+" else "#ffffff", mec=_NEW if t[0] == "+" else "k", mew=.8, ls="none", zorder=10); _A.plot([_X(z), _X(tz)], [_Y(y), _Y(ty)], color="#777777", lw=.5, zorder=9); sh.t(_X(tz), _Y(ty), t.lstrip("+"), size=7, weight="bold", ha=ha, va="center", role="ref", src=_e63, zorder=12, bbox=None) if False else sh.t(_X(tz), _Y(ty), t.lstrip("+"), size=6.6, weight="bold", ha=ha, va="center", role="ref", src=_e63, zorder=12)
_man(-7.10, 0, 1.525, up=(-7.38, 1.15)); _st(-4.55, 2, .20, .28, .30); _man(-4.70, .6, 1.525, up=(-4.55, 2.17)); _st(-2.55, 4, .18, .28, .30); _man(-2.70, 1.2, 1.525, up=(-2.62, 2.76)); _man(-.62, 0, 1.525, up=(-.36, 1.25)); _A.plot([_X(-.34)] * 2, [_Y(.35), _Y(3.86)], color=_POL, lw=2.0, zorder=8); _st(1.20, 7, .10, .30, .35); _man(1.04, 2.45, 1.525, up=(1.42, 3.98)); _man(6.62, 0, 1.87, up=(7.0, 1.60))
# 2 the steps
_q = 1 / .95; _sx, _sy = .75, 2.72; sh.t(.45, 6.02, "2  Two steps in each room, one high step for the base (1 in = 0.95 m)", size=8, weight="bold", role="ref")
def _big(x0, H, run, top, name, wide):
    X = lambda u: x0 + u * _q; Y = lambda y: _sy + y * _q * (1 if H[-1] < 2 else 1); n = len(H); L = run * (n - 1) + top; _A.plot([X(0), X(run * (n - 1))], [Y(0), Y(H[-1])], color=_STP, lw=1.6, zorder=5); [_A.plot([X(u)] * 2, [Y(0), Y(H[-1])], color=_STP, lw=1.6, zorder=5) for u in (run * (n - 1), L)]; _A.plot([X(0), X(L)], [Y(.02)] * 2, color=_STP, lw=1.6, zorder=5)
    for i, h in enumerate(H): a = run * i; b = a + (run if i < n - 1 else top); _A.add_patch(Rectangle((X(a), Y(h) - .035), (b - a) * _q, .035, fc="#b7bdc3", ec="k", lw=.5, zorder=6)); _A.add_patch(Rectangle((X(a), Y(h) - .008), .03, .016, fc="#ffd400", ec="none", zorder=7))
    if H[-1] < 2: _A.plot([X(L)] * 2, [Y(H[-1]), Y(H[-1] + .95)], color="#c79a00", lw=2.2, zorder=6)
    for y in ((.11, 1.25) if H[-1] < 2 else (.11, 2.24)): _A.plot([X(L), X(L) + .30], [Y(y)] * 2, color="#8d949a", lw=1.6, zorder=5); _A.add_patch(Rectangle((X(L) + .30, Y(y) - .05), .09, .10, fc=_POL, ec="k", lw=.5, zorder=6))
    _A.add_patch(Rectangle((X(L) + .40, _sy), .07, min(2.62, (2.3 if H[-1] > 2 else 1.5) * _q), fc="#cfd8c8", ec="#8a9a80", lw=.5, zorder=3)); sh.t(X(L / 2), _sy - .14, name, size=6.4, weight="bold", ha="center", role="ref", src=_e63); sh.t(X(L / 2), _sy - .28, f"{L:.2f} long, {wide} wide", size=6, ha="center", role="ref", src=_e63); sh.t(X(0) - .06, Y(H[-1]), f"{H[-1]:.2f}".rstrip("0"), size=6.4, ha="right", va="center", role="label", src=_e63)
_big(.95, [.3, .6], .20, .28, "two treads", "0.40"); _big(2.60, [.3, .6, .9, 1.2], .18, .28, "four treads", "0.40"); _big(4.70, [.35 * i for i in range(1, 8)], .10, .30, "high step", "0.40, foot 0.52"); sh.t(1.55, 4.98, "two jaws grip\nthe rack", size=6, ha="center", role="ref", src=_e63); sh.t(3.05, 4.98, "post, 0.95 above\nthe top tread", size=6, ha="center", role="ref", src=_e63)
# 3 the cabinet
_c0, _c1 = 6.55, 2.72; sh.t(6.35, 6.02, "3  Right-hand cabinet, front (1 in = 0.85 m)", size=8, weight="bold", role="ref"); _r = 1 / .85; _A.add_patch(Rectangle((_c0, _c1), 1.63 * _r, 1.9 * _r, fc="#ffffff", ec="k", lw=1.0, zorder=2)); _A.add_patch(Rectangle((_c0 + .063 * _r, _c1 + .385 * _r), 1.50 * _r, .95 * _r, fc="#3a4046", ec="none", zorder=3))
for j in range(8):
    for i in range(9):
        if j == 7 and i > 4: continue
        x, y = .815 + (i - 4) * .16, .45 + j * .115; _A.add_patch(Rectangle((_c0 + (x - .073) * _r, _c1 + (y - .047) * _r), .146 * _r, .094 * _r, fc="#c9ced3", ec="k", lw=.35, zorder=4))
for x in (.035, 1.59): _A.plot([_c0 + x * _r] * 2, [_c1 + .10 * _r, _c1 + 1.47 * _r], color="#c79a00", lw=2.4, zorder=5)
_A.add_patch(Circle((_c0 + 1.15 * _r, _c1 + 2.07 * _r), .05, fc="#fff", ec="k", lw=.8, zorder=5)); _A.plot([_c0 + 1.15 * _r] * 2, [_c1 + 1.9 * _r, _c1 + 2.04 * _r], color="k", lw=.8); sh.t(_c0 + 1.05 * _r, _c1 + 2.10 * _r, "AT-Gn-363, smoke", size=6, ha="right", va="center", role="ref", src=_e63)
for y in (.45, 1.255): _A.plot([_c0 + 1.63 * _r + .04, _c0 + 1.63 * _r + .14], [_c1 + y * _r] * 2, color="k", lw=.6); sh.t(_c0 + 1.63 * _r + .18, _c1 + y * _r, f"{y:.2f}", size=6.4, va="center", role="label", src=_e63)
sh.t(_c0 + .815 * _r, _c1 + 1.60 * _r, "G3, G4: 68 units of 1.05 kW\nG1, G2: 36", size=6.2, ha="center", va="center", role="ref", src=_e63, zorder=6); sh.t(_c0 + .815 * _r, _c1 - .14, "yellow: rails to hold", size=6, ha="center", role="ref", src=_e63)
# 4 table of things, 5 numbers
_y = sh.table(9.95, 9.72, ["", "Thing", "Height now (was)", "Short woman", "Tall man"], [tuple(r) for r in _S63["rows"]], [.28, 2.72, 1.35, 1.10, 1.10], src_rows=[_e63] * len(_S63["rows"]), size=5.9, rowh=.155, title="4  Who stands where (the highest of the four rooms)")
_y = sh.table(9.95, _y - .40, ["In numbers", "Found", "Allowed"], [tuple(r) for r in _S63["numbers"]], [4.05, 1.50, 1.00], src_rows=[_e63] * len(_S63["numbers"]), size=5.9, rowh=.155, title="5  What it has to carry")
notes(sh, 9.95, _y - .28, [("A place to stand counts only if a person can walk to it on a way 0.40 wide. Behind the end racks and the cooler is a space that is closed on all sides: nothing in there may need a hand in daily work (E-568).", ["E-568", "DR-246"]), ("Nobody stands higher than 1.2 for work that comes more than once a stay. Top lamps are the exception: rare work for two, lifts down, robot at the other end, one high step for the base. On the Earth twin a guard rail or a harness is needed there.", _e63 + ["SRC-518"]), ("The jaws grip a shelf edge near the floor and at 0.95 to 1.45 (high step: 2.24). Loose, a step tips on the Moon when someone pushes with 11 N.", _e63), ("The cables of D-424 now carry the output of the drivers, up to 108 V.", _e63 + ["D-424"]), ("Top lamps: rows of 8 pieces that slide on two runners to the end of the row.", _e63)], w=6.5, size=6.1)
sh.hold(.45, 1.98, "Growth rooms: trials with people on steps, pole and jaws; makers; cold wall and arc watch of the lamp drivers (E-563)", "OI-646")
save(sh, "D-426_How_a_person_reaches_high_things", holdpos=(0.45, 1.60), holdw=[0.6, 5.7, 0.62])
