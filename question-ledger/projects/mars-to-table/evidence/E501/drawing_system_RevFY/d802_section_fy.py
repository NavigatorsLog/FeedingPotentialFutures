# ---------------- D-802 (E-491 to E-501, DR-202): soil cover, deck and beds ----------------
sh = S("D-802"); sh.scale = "1 in = 2.0 m (sections)"; head(sh, "How the 0.5 m of soil sits on a room, cut across the room. Left: the Moon, where a light deck keeps the bags off the foil blanket. Middle: Mars, where the bags lie on the aerogel. Dimensions in m.")
R501 = json.load(open("../E501/results_E501.json")); X501 = json.load(open("../E501/results_post_E501.json")); W501 = R501["ways"]["P-P 5 MPa 0.15 m"]; R499 = json.load(open("../E499/results_E499.json"))["beds"]
from matplotlib.patches import Circle as _Cs, Wedge as _Wd, Polygon as _Ps, FancyBboxPatch as _Fb
_A = sh.ax; _K = 0.5; _cy = 7.02; _SOIL, _PACK, _FOIL, _DECK, _AER = "#d8c7ae", "#b9a48c", "#c98a00", "#34495e", "#f9e79f"
_R = 3.85; _ab = math.asin(3.0 / _R); _yb = -_R * math.cos(_ab)
def _pt(cx, r, a): return (cx + r * math.sin(a) * _K, _cy + r * math.cos(a) * _K)            # a from the crown
def _bagarc(cx, r0, th, a0, a1, n):
    for q in range(2):
        rr = r0 + th * q / 2; m = n + q
        for i in range(m):
            b0, b1 = a0 + (a1 - a0) * i / m + 0.008, a0 + (a1 - a0) * (i + 1) / m - 0.008; ts = [b0 + (b1 - b0) * j / 5 for j in range(6)]
            _A.add_patch(_Ps([_pt(cx, rr + 0.02, t) for t in ts] + [_pt(cx, rr + th / 2 - 0.02, t) for t in ts[::-1]], closed=True, fc=_SOIL, ec="#8a7660", lw=0.5, zorder=4))
def _wall(cx, sg, xin, yg, ytop):
    n = 15; dy = (ytop - yg) / n
    for i in range(n):
        for j in range(2 if i % 2 else 1):
            w = 0.5 / (2 if i % 2 else 1); x0 = xin + j * w
            _A.add_patch(Rectangle((cx + (sg * x0 if sg > 0 else -(x0 + w)) * _K, _cy + (yg + i * dy + 0.02) * _K), (w - 0.02) * _K, (dy - 0.03) * _K, fc=_SOIL, ec="#8a7660", lw=0.5, zorder=4))
def _room(cx, moon):
    off = 0.215 if moon else 0.05; yg = -_R - off - 0.05
    ts = [math.pi - _ab + 2 * _ab * j / 40 for j in range(41)]                                    # bed shaped to the shell
    _A.add_patch(_Ps([_pt(cx, _R + off, t) for t in ts] + [(cx - 3.75 * _K, _cy + yg * _K), (cx + 3.75 * _K, _cy + yg * _K)], closed=True, fc=_PACK, ec="#6e5c46", lw=0.8, zorder=2))
    _A.add_patch(Rectangle((cx - 5.05 * _K, _cy + (yg - 0.5) * _K), 10.1 * _K, 0.5 * _K, fc="#e5e7e9", ec="none", zorder=1)); _A.plot([cx - 5.05 * _K, cx + 5.05 * _K], [_cy + yg * _K] * 2, color="k", lw=1.0, zorder=3)
    if moon:
        _A.add_patch(_Cs((cx, _cy), (_R + 0.05) * _K, fill=False, ec=_FOIL, lw=1.6, zorder=5))
        for rr, a0, a1 in ((_R + 0.18, -math.pi / 2, math.pi / 2), (_R + 0.18, math.pi - _ab, math.pi + _ab)):
            _t = [a0 + (a1 - a0) * j / 60 for j in range(61)]; _A.plot(*zip(*[_pt(cx, rr, t) for t in _t]), color=_DECK, lw=2.0, zorder=6)
            m = round((a1 - a0) * _R)
            for i in range(m + 1): _A.plot(*zip(_pt(cx, _R, a0 + (a1 - a0) * i / m), _pt(cx, rr, a0 + (a1 - a0) * i / m)), color=_DECK, lw=1.2, zorder=6)
    else: _A.add_patch(_Wd((cx, _cy), (_R + 0.05) * _K, 0, 360, width=0.05 * _K, fc=_AER, ec="#b7950b", lw=0.5, zorder=5))
    _A.add_patch(_Cs((cx, _cy), _R * _K, fc="#fbfcfc", ec="k", lw=1.5, zorder=5)); _r = 3.70; _hf = math.sqrt(_r * _r - 1.275 ** 2)
    _A.plot([cx - _hf * _K, cx + _hf * _K], [_cy - 1.275 * _K] * 2, color="k", lw=1.0, zorder=6)[0].set_gid("section")
    _bagarc(cx, _R + off, 0.5, -math.pi / 2, math.pi / 2, 22); [_wall(cx, s, _R + off, yg, 0.0) for s in (1, -1)]
    return off, yg
def _dimh(x0, x1, y, txt, src):
    _A.annotate("", xy=(x1, y), xytext=(x0, y), arrowprops=dict(arrowstyle="<|-|>,head_length=0.35,head_width=0.12", color="#333333", lw=0.7), zorder=8); sh.t((x0 + x1) / 2, y + 0.05, txt, size=6, src=src, role="label", ha="center", zorder=9, bbox=dict(fc="white", ec="none", pad=0.6))
def _lead(x, y, xt, yt, txt, src, ha="left"): _A.plot([x, xt], [y, yt], color="#333333", lw=0.6, zorder=8); sh.t(xt + (0.04 if ha == "left" else -0.04), yt, txt, size=6, src=src, role="label", ha=ha, va="center", zorder=9, bbox=dict(fc="white", ec="none", pad=0.6))
_xm, _xr = 2.95, 8.35
for _cx, _mn, _tt in ((_xm, True, "Section A: growth room on the Moon"), (_xr, False, "Section B: growth room on Mars")):
    _off, _yg = _room(_cx, _mn); sh.t(_cx, _cy + 4.78 * _K, _tt, size=7.5, weight="bold", ha="center", role="ref")
    _dimh(_cx - _R * _K, _cx + _R * _K, _cy + 0.55 * _K, "vessel 7.70 outside", ["E-113"]); _dimh(_cx - 3.0 * _K, _cx + 3.0 * _K, _cy + (_yg - 0.42) * _K, "bed 6.00 wide, shaped to the shell", ["E-499"])
    sh.t(_cx, _cy - 1.05 * _K, "floor", size=6, ha="center", role="ref"); sh.t(_cx, _cy + 2.0 * _K, "warm room", size=6.5, ha="center", role="ref")
    sh.t(_cx, _cy - 2.45 * _K, "tanks and pumps", size=6, ha="center", role="ref")
_lead(*_pt(_xm, _R + 0.18, -0.35), _xm - 0.45, _cy + 1.32, "deck on posts, 0.215 clear", ["E-501"], "left"); _lead(*_pt(_xr, _R + 0.03, -0.35), _xr - 0.45, _cy + 1.32, "50 mm aerogel", ["DR-146"], "left")
# ---- detail C: the deck
_kx, _ox, _oy = 4.0, 0.62, 2.62                                                                     # 1 in = 0.25 m
_x1 = _ox + 1.08 * _kx
_A.add_patch(Rectangle((_ox, _oy - 0.10 * _kx * 0), _x1 - _ox, 0.006 * _kx, fc="#85929e", ec="k", lw=0.5, zorder=4))
for _i, _px in enumerate((0.04, 1.04)):
    _xx = _ox + _px * _kx; _A.add_patch(Rectangle((_xx - 0.004 * _kx, _oy - 0.084 * _kx), 0.008 * _kx, 0.084 * _kx, fc="#85929e", ec="k", lw=0.4, zorder=4)); _A.add_patch(Rectangle((_xx - 0.03 * _kx, _oy - 0.10 * _kx), 0.06 * _kx, 0.016 * _kx, fc="#85929e", ec="k", lw=0.4, zorder=4))
    _A.add_patch(Rectangle((_xx - 0.0275 * _kx, _oy + 0.01 * _kx), 0.055 * _kx, 0.146 * _kx, fc="#aed6f1", ec="k", lw=0.6, zorder=6)); _A.add_patch(Rectangle((_xx - 0.05 * _kx, _oy + 0.006 * _kx), 0.10 * _kx, 0.004 * _kx, fc=_DECK, ec="none", zorder=7))
    _A.add_patch(Rectangle((_xx - 0.02 * _kx, _oy + 0.156 * _kx), 0.04 * _kx, 0.04 * _kx, fc="white", ec=_DECK, lw=1.4, zorder=6))
_n = 400; _wx = [_ox + (_x1 - _ox) * i / _n for i in range(_n + 1)]
_A.plot(_wx, [_oy + (0.045 + 0.006 * math.sin((x - _ox) * 9)) * _kx for x in _wx], color=_FOIL, lw=2.0, zorder=5)
_A.plot(_wx, [_oy + (0.196 + 0.0125 + 0.0125 * math.sin((x - _ox) / _kx * 2 * math.pi / 0.06)) * _kx for x in _wx], color=_DECK, lw=1.2, zorder=6)
for _i in range(4): _A.add_patch(_Fb((_ox + (0.01 + _i * 0.268) * _kx, _oy + 0.226 * _kx), 0.255 * _kx, 0.13 * _kx, boxstyle="round,pad=0,rounding_size=0.1", fc=_SOIL, ec="#8a7660", lw=0.7, zorder=4))
sh.t(_ox, _oy + 0.39 * _kx, "Detail C: the Moon's deck, over two shell rings (1 in = 0.25 m)", size=7, weight="bold", role="ref")
_mx = _ox + 0.42 * _kx
sh.t(_ox + 0.405 * _kx, _oy + 0.29 * _kx, "soil bags", size=6.5, ha="center", va="center", role="ref", zorder=9); sh.t(_ox + 0.54 * _kx, _oy + 0.125 * _kx, "empty gap", size=6, ha="center", va="center", role="ref", zorder=9)
sh.t(_ox + 0.54 * _kx, _oy + 0.078 * _kx, "foil blanket, 30 layers, lies loose; nothing presses on it", size=6, ha="center", va="center", role="ref", zorder=9)
sh.t(_ox + 0.13 * _kx, _oy + 0.165 * _kx, f"hoop box {W501['deck']['box_mm']} x {W501['deck']['box_mm']} x 2 mm", size=6, va="center", role="label", src=["E-501"], zorder=9); sh.t(_ox + 0.60 * _kx, _oy + 0.165 * _kx, f"waved sheet {W501['deck']['sheet_mm']} mm, waves 25 mm", size=6, va="center", role="label", src=["E-501"], zorder=9)
sh.t(_ox + 0.08 * _kx, _oy - 0.045 * _kx, f"post: glass-epoxy tube {W501['deck']['post_od_mm']} mm outside, 3 mm wall, 0.15 tall, 1.0 apart, over a shell ring", size=6, va="center", role="label", src=["E-501"], zorder=9)
# ---- filling order
_yf = notes(sh, 5.75, 4.42, [
  ("Bed first: packed soil 6.0 m wide and 1.44 m deep at its edges, shaped to the shell. A bed 3 m wide would let a room on Mars sag up to 35 mm with no air inside; this one holds it to 15 mm, limit 19 (E-499).", ["E-499"]),
  ("Then the walls, both sides together, then the top from both sides to the middle. One side may never be more than 0.5 m ahead of the other: soil on one side alone can roll a room off its bed (E-498, E-499) [CL].", ["E-498", "E-499"]),
  ("Bags can't hang under a round shell. Below its widest line they stand as a wall from the ground, clear of the shell. Rooms stand 1.0 m apart, so two neighbours share one wall (E-484).", ["E-484"]),
  ("The shell carries its soil with no air inside, at twice the load, as long as both domed ends hold its shape. Hatch and crossover openings are not in that sum (E-499).", ["E-499"])], title="Filling order and what carries the soil", w=5.35, size=6.2)
# ---- tables
_rx = 11.45; _w = W501["rooms"]; _d, _s = W501["deck"], W501["sole"]
y = sh.table(_rx, 9.75, ["Moon, unpowered room, worst case", "G1", "G2", "G3", "G4"], [
  ("Hours above 5 degC, soil warm", *[f1(_w[g]["settled_h"]) for g in G]), ("Two weeks after the soil goes on", *[f1(_w[g]["day14_h"]) for g in G]), ("A tenth of the soil and deck gone", *[f1(_w[g]["slip_h"]) for g in G]), ("Before any soil", *[f1(_w[g]["start_hold_h"]) for g in G]),
  ("Bags straight on the blanket (old plan)", *[f1(json.load(open("../E500/results_E500.json"))["options"]["A0 bags on the blanket, no pads"]["rooms"][g]["settled_h"]) for g in G])], [2.55, 0.62, 0.62, 0.62, 0.62], src_rows=[["E-501"]] * 4 + [["E-500"]], size=6.2, rowh=0.17, title="1  How long a room stays warm (goal 100 h)")
y = sh.table(_rx, y - 0.42, ["Mars, unpowered room, 50 mm aerogel", "Hours"], [("Before its soil", "7.0 to 7.3"), ("With its soil, worst case", "12.1"), ("With its soil, middle case", "23.8"), ("Needed: longest repair and 2 h (OI-548)", "11.5")], [3.6, 1.43], src_rows=[["E-490"], ["E-491"], ["E-491"], ["E-417"]], size=6.2, rowh=0.17, title="2  Mars: the soil helps, at no cost")
y = sh.table(_rx, y - 0.42, ["Moon deck and sole plates", "Area (m2)", "kg/m2", "Mass (t)"], [
  ("Over the four growth rooms", f0(4 * R501["area_m2"]["top_per_room"]), f1(_d["kg_m2"]), f1(4 * R501["area_m2"]["top_per_room"] * _d["kg_m2"] / 1000)), ("Under the four growth rooms", f0(4 * R501["area_m2"]["bed_per_room"]), f1(_s["kg_m2"]), f1(4 * R501["area_m2"]["bed_per_room"] * _s["kg_m2"] / 1000)),
  ("Commons and corridor", f0(sum(R501["others_m2"].values())), "as above", f1(X501["commons_and_spine_t"])), ("All", "", "", f1(X501["base_t"][1]))], [2.25, 0.95, 0.85, 0.98], src_rows=[["E-501"]] * 4, size=6.2, rowh=0.17, title="3  What the deck weighs")
y = notes(sh, _rx, y - 0.35, [
  ("Posts are planned at 5 MPa. A maker's data sheet gives more than 415 MPa flat for this glass-epoxy (G-10CR). Heat along the fibres, 0.66 W/m K, is the mean of NIST's curve from 100 to 295 K.", ["E-500", "E-501"]),
  ("The deck hangs over the room like a saddle blanket, with no footing. Its pull doubles the push on the posts; the posts are sized for that (E-501).", ["E-501"]),
  ("More water in the rooms would also reach 100 h: 9.3 t with no deck, or 4.9 t with posts under the rooms only. Flown, it loses to the deck. Made on the Moon, it wins. It stays as the backup (E-501).", ["E-501"]),
  ("Mars keeps 50 mm of aerogel on the shell: rooms are heated three months before the last soil goes on (D-801, E-496).", ["E-496"]),
  (f"The wider beds take {X501['bed_soil_m3']['phase1']} m3 more soil in phase 1: about 14 days more with eight diggers (E-501).", ["E-501"])], w=5.2, size=6.2)
sh.hold(_rx, y - 0.12, "Soil deck on the Moon: post feet, edges, dust, setting it by robot (E-501)", "OI-601"); sh.t(_rx + 0.55, y - 0.12, "deck details", size=6, role="ref", va="center")
sh.hold(_rx + 1.75, y - 0.12, "Soil bags on the shells: holding, load on insulation, digging rate (E-484)", "OI-589"); sh.t(_rx + 2.3, y - 0.12, "bag cloth, wall stability, digging rate", size=6, role="ref", va="center")
save(sh, "D-802_Soil_cover_deck_and_beds", holdpos=(5.75, 2.4), holdw=[0.65, 3.95, 0.75], keypos=(5.75, 1.4), keycols=1, keycolw=3.0)
