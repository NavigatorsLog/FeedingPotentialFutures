# ---------------- D-803 (E-502 to E-504, DR-203): floor structure and air ducts ----------------
sh = S("D-803"); sh.scale = "1 in = 1.4 m (A)"; head(sh, "What holds the floor, racks and tanks up in a room, and where the air ducts run. Drawn for G4, which has the largest ducts; the frame is the same in every growth room and in the commons. Dimensions in m.")
R503 = json.load(open("../E503/results_E503.json")); R503A = json.load(open("../E503/results_E503_A3.json")); _F = R503["floor_layouts"]["two posts"]; _B = R503["base_t"]; _T3 = R503["R3"]
_A = sh.ax; _K = 1 / 1.4; _cx, _cy = 3.42, 6.72; _BM, _DU, _WT, _RK = "#34495e", "#d6dbdf", "#aed6f1", "#e9f7ef"
_rc, _ax = 3.70, 1.275; _hf = math.sqrt(_rc ** 2 - _ax ** 2); _Y = lambda y: _cy + (y - _ax) * _K; _X = lambda x: _cx + x * _K            # y above the floor
_A.add_patch(_Cs((_cx, _cy), 3.85 * _K, fc="#fbfcfc", ec="k", lw=1.6, zorder=2)); _A.add_patch(_Cs((_cx, _cy), _rc * _K, fill=False, ec="#7f8c8d", lw=0.7, zorder=3))
def _bx(x, y, w, h, fc, ec="k", lw=0.6, z=5): _A.add_patch(Rectangle((_X(x - w / 2), _Y(y)), w * _K, h * _K, fc=fc, ec=ec, lw=lw, zorder=z))
_A.plot([_X(-_hf), _X(_hf)], [_Y(0)] * 2, color="k", lw=1.0, zorder=6)[0].set_gid("section")
_bx(0, -0.15, 2 * _hf - 0.02, 0.12, _BM, lw=0.4)
_yp = _ax - math.sqrt(_rc ** 2 - 1.075 ** 2)
for _s in (-1, 1): _bx(_s * 1.075, _yp + 0.02, 0.06, -0.15 - _yp - 0.02, _BM, lw=0.4); _bx(_s * 1.075, _yp + 0.02, 0.16, 0.03, _BM, lw=0.3)
for _j in range(-3, 4): _bx(_j * 0.62, -0.41, 0.56, 0.10, _WT, lw=0.4)
for _a0, _b0 in _RKE: _bx((_a0 + _b0) / 2, 0, _b0 - _a0, 2.25, _RK, ec="#1e8449")
for _a0, _b0 in _RKE[1:5]: _bx((_a0 + _b0) / 2, 2.70, _b0 - _a0, 1.77 if abs(_a0 + _b0) < 2 else 1.10, _RK, ec="#1e8449")   # E-519
_ws, _cut = 0.96, 0.30; _hs = (1.93 / 2 + _cut ** 2 / 2) / _ws; _tp = 2.80 + _hs - _ax; _xs = min(math.sqrt(3.62 ** 2 - (_tp - _cut) ** 2), math.sqrt(3.62 ** 2 - _tp ** 2) + _cut)
for _s in (-1, 1): _A.add_patch(_Ps([(_X(_s * (_xs - _ws)), _Y(2.80)), (_X(_s * _xs), _Y(2.80)), (_X(_s * _xs), _Y(2.80 + _hs - _cut)), (_X(_s * (_xs - _cut)), _Y(2.80 + _hs)), (_X(_s * (_xs - _ws)), _Y(2.80 + _hs))], closed=True, fc=_DU, ec="k", lw=0.8, zorder=6))
_bx(0, 2.80, 0.96, 1.93 / 0.96, _DU, lw=0.8, z=6)
sh.t(_X(0), _Y(3.85), "air back", size=6, ha="center", role="ref", zorder=9); [sh.t(_X(_s * (_xs - 0.50)), _Y(3.22), "air in", size=6, ha="center", role="ref", zorder=9) for _s in (-1, 1)]
[sh.t(_X(_x), _Y(1.1), "rack", size=5.5, ha="center", rotation=90, role="ref", zorder=9) for _x in (-3.02, -1.4075, -0.8025, 0.8025, 1.4075, 3.02)]
def _dm(x0, x1, y, txt, src): _A.annotate("", xy=(x1, y), xytext=(x0, y), arrowprops=dict(arrowstyle="<|-|>,head_length=0.35,head_width=0.12", color="#333333", lw=0.7), zorder=8); sh.t((x0 + x1) / 2, y + 0.05, txt, size=6, src=src, role="label", ha="center", zorder=9, bbox=dict(fc="white", ec="none", pad=0.6))
_dm(_X(-1.075), _X(1.075), _Y(-1.05), "2.15 between posts", ["E-503"]); _dm(_X(-3.85), _X(3.85), _Y(-2.95), "vessel 7.70 outside", ["E-113"])
sh.t(_X(0), _Y(-0.62), "freeze-water panels", size=6, ha="center", role="ref", zorder=9); sh.t(_X(0), _Y(-1.62), "tanks and pumps", size=6, ha="center", role="ref", zorder=9)
_A.plot([_X(-2.55), _X(-2.55)], [_Y(-0.15), _Y(-0.70)], color="#333333", lw=0.6, zorder=8); sh.t(_X(-2.55), _Y(-0.86), "beam", size=6, ha="center", role="ref", zorder=9)
_A.plot([_X(1.10), _X(1.72)], [_Y(-1.45)] * 2, color="#333333", lw=0.6, zorder=8); sh.t(_X(1.76), _Y(-1.49), "post", size=6, role="ref", zorder=9)
sh.t(_cx, _cy + 4.12 * _K, "Section A: room G4 at a ring frame, looking to the far end", size=7.5, weight="bold", ha="center", role="ref")
# ---- openings (E-507): slots along both walls with skirts, a grating in the walkway; arrows show still gas with no power
_wx = 3.36; _A.add_patch(Rectangle((_X(-0.30), _Y(-0.035)), 0.60 * _K, 0.07 * _K, fc="white", ec="k", lw=0.5, hatch="||||", zorder=7))
for _s in (-1, 1):
    _A.add_patch(Rectangle((_X(_s * _wx - 0.075), _Y(-0.035)), 0.15 * _K, 0.07 * _K, fc="white", ec="k", lw=0.5, zorder=7))
    _sk = [(_X(_s * math.sqrt(3.57 ** 2 - (_yy - _ax) ** 2)), _Y(_yy)) for _yy in [-0.17 - 1.33 * i / 14 for i in range(15)]]; _A.plot([p[0] for p in _sk], [p[1] for p in _sk], color="#b9770e", lw=1.4, zorder=6)
    _A.annotate("", xy=(_X(_s * 2.52), _Y(-1.62)), xytext=(_X(_s * 3.05), _Y(-1.02)), arrowprops=dict(arrowstyle="-|>,head_length=0.35,head_width=0.14", color="#2471a3", lw=1.0), zorder=8)
_A.annotate("", xy=(_X(0), _Y(0.62)), xytext=(_X(0), _Y(0.08)), arrowprops=dict(arrowstyle="-|>,head_length=0.35,head_width=0.14", color="#c0392b", lw=1.0), zorder=8)
sh.t(_X(0), _Y(0.72), "warm gas up", size=5.5, ha="center", role="ref", zorder=9); sh.t(_X(-1.72), _Y(-1.52), "cold gas", size=5.5, ha="center", role="ref", zorder=9); sh.t(_X(-1.72), _Y(-1.70), "down", size=5.5, ha="center", role="ref", zorder=9)
_A.plot([_X(2.38), _X(2.78)], [_Y(-0.86), _Y(-0.92)], color="#333333", lw=0.6, zorder=8); sh.t(_X(2.34), _Y(-0.90), "skirt", size=6, ha="right", role="ref", zorder=9)
# ---- plan B: far half of a room
_P = 1 / 2.1; _px, _py = 8.62, 4.62; _U = lambda x: _px + x * _P; _W = lambda z: _py + z * _P; _hd = 1.925 * math.sqrt(1 - (_ax / 3.85) ** 2)
_el = [(_U(_hf * math.cos(t)), _W(6.833 + _hd * math.sin(t))) for t in [math.pi * i / 40 for i in range(41)]]
_A.add_patch(_Ps([(_U(-_hf), _W(0)), (_U(_hf), _W(0))] + _el, closed=True, fc="#fbfcfc", ec="k", lw=1.2, zorder=2))
for _i in range(7):
    _z = _i + 0.5; _hb = 0.045 if _i in (1, 6) else 0.025; _A.add_patch(Rectangle((_U(-_hf), _W(_z) - _hb * _P), 2 * _hf * _P, 2 * _hb * _P, fc=_BM, ec="none", zorder=5))
    for _s in (-1, 1): _A.add_patch(Rectangle((_U(_s * 1.075) - 0.05, _W(_z) - 0.05), 0.10, 0.10, fc="white", ec=_BM, lw=1.2, zorder=6))
    if _i < 6: [_A.add_patch(Rectangle((_U(_j * 0.62 - 0.28), _W(_z + 0.07)), 0.56 * _P, 0.86 * _P, fc=_WT, ec="none", alpha=0.55, zorder=3)) for _j in range(-3, 4) if (_i, _j) != (4, 0)]
    if _i == 4: _A.add_patch(Rectangle((_U(-0.33), _W(_z + 0.03)), 0.66 * _P, 0.94 * _P, fc="#fff3c4", ec="#c79a00", lw=0.6, zorder=4))
_E62 = json.load(open("../E562/endbeam_E562.json")); _hw = {r["beam"]: r["half_width_m"] for r in _E62["rows"]}   # E-562: two beams under the floor of the rounded end
for (_bn, _hh), _z in zip(sorted(_hw.items()), (7.5, 8.4)):
    _A.add_patch(Rectangle((_U(-_hh), _W(_z) - 0.025 * _P), 2 * _hh * _P, 0.05 * _P, fc=_BM, ec="none", zorder=5)); [_A.add_patch(Rectangle((_U(_s * 1.075) - 0.05, _W(_z) - 0.05), 0.10, 0.10, fc="white", ec=_BM, lw=1.2, zorder=6)) for _s in (-1, 1)]
sh.t(_U(_hf) + 0.22, _W(7.95), "0.9", size=6, src=["E-562"], role="label", va="center"); _A.annotate("", xy=(_U(_hf) + 0.16, _W(8.4)), xytext=(_U(_hf) + 0.16, _W(7.5)), arrowprops=dict(arrowstyle="<|-|>,head_length=0.35,head_width=0.12", color="#333333", lw=0.7), zorder=8)
for _x in (-3.30, -1.105, 1.105, 3.30): _A.plot([_U(_x)] * 2, [_W(0), _W(6.35)], color="#1e8449", lw=1.8, zorder=7)   # E-519: rack feet only under the back posts
_A.add_patch(Rectangle((_U(-0.30), _W(0)), 0.60 * _P, 3.35 * _P, fc="none", ec="#c0392b", lw=1.0, ls=(0, (3, 2)), zorder=8)); [_A.add_patch(Rectangle((_U(_s * 3.36 - 0.075), _W(0)), 0.15 * _P, 6.83 * _P, fc="#fdebd0", ec="#b9770e", lw=0.5, zorder=6)) for _s in (-1, 1)]
_A.add_patch(_Cs((_U(-0.5), _W(1.9)), 0.45 * _P, fc="#d5f5e3", ec="k", lw=0.8, zorder=7)); _A.add_patch(_Cs((_U(-0.65), _W(2.75)), 0.30 * _P, fc="#d6eaf8", ec="k", lw=0.8, zorder=7))
_A.plot([_U(-3.85), _U(3.85)], [_W(0)] * 2, color="k", lw=0.9, ls=(0, (6, 2, 1, 2)), zorder=6); sh.t(_U(0), _W(-0.36), "middle joint of the room", size=6, ha="center", role="ref")
sh.sym("box", _U(-0.5), _W(1.9), tag="TK-NS-Gn", tag_pos=None, w=0.02, h=0.02, ref=True, allow_text_over=True); sh.sym("box", _U(-0.65), _W(2.75), tag="TK-CD-Gn", tag_pos=None, w=0.02, h=0.02, ref=True, allow_text_over=True)
sh.t(_U(0.12), _W(1.86), "TK-NS-Gn", size=6, role="tag", zorder=9, bbox=dict(fc="white", ec="none", pad=0.5)); sh.t(_U(0.12), _W(2.68), "TK-CD-Gn", size=6, role="tag", zorder=9, bbox=dict(fc="white", ec="none", pad=0.5))
_A.annotate("", xy=(_U(_hf) + 0.16, _W(4.5)), xytext=(_U(_hf) + 0.16, _W(3.5)), arrowprops=dict(arrowstyle="<|-|>,head_length=0.35,head_width=0.12", color="#333333", lw=0.7), zorder=8); sh.t(_U(_hf) + 0.22, _W(4.0), "1.0", size=6, src=["E-113"], role="label", va="center")
sh.t(_U(0.42), _W(3.12), "grating", size=6, role="ref", zorder=9, bbox=dict(fc="white", ec="none", pad=0.5)); sh.t(_U(-3.62), _W(5.6), "slot", size=6, ha="right", role="ref", zorder=9)
sh.t(_px, _W(9.05), "Plan B: under the floor, far half of a room (1 in = 2.1 m)", size=7.5, weight="bold", ha="center", role="ref")
sh.t(_px, 4.06, "In each rounded end the same beam stands twice, 1.0 and 1.9 past the last frame, on two posts each.", size=6, ha="center", src=["E-562"], role="note")
sh.t(_px, 3.92, f"At twice the load it reaches {max(r['MPa_at_twice_the_load'] for r in _E62['rows'] if r['posts']):.0f} of 241 MPa (E-562).", size=6, ha="center", src=["E-562"], role="note")
# ---- detail C: the beam, and a track under a rack foot
_kx = 9.0; _ox, _oy = 1.25, 1.62; _t = 0.0035
for _y0, _h0 in ((0, _t), (0.12 - _t, _t)): _A.add_patch(Rectangle((_ox, _oy + _y0 * _kx), 0.05 * _kx, _h0 * _kx, fc="#85929e", ec="k", lw=0.5, zorder=4))
_A.add_patch(Rectangle((_ox + (0.025 - _t / 2) * _kx, _oy + _t * _kx), _t * _kx, (0.12 - 2 * _t) * _kx, fc="#85929e", ec="k", lw=0.5, zorder=4)); _A.add_patch(Rectangle((_ox - 0.055 * _kx, _oy - 0.045 * _kx), 0.16 * _kx, 0.0, fc="none", ec="none"))
_A.add_patch(Rectangle((_ox - 0.005 * _kx, _oy - 0.047 * _kx), 0.06 * _kx, 0.045 * _kx, fc="white", ec=_BM, lw=1.3, zorder=4)); _A.add_patch(Rectangle((_ox - 0.06 * _kx, _oy + 0.12 * _kx), 0.17 * _kx, 0.026 * _kx, fc="#f4ecf7", ec="k", lw=0.5, zorder=4))
sh.t(_ox - 0.75, _oy + 0.165 * _kx, "Detail C: beam, post and panel (1 in = 0.11 m)", size=7, weight="bold", role="ref")
_b = _F["beam_mm"]; _pm = _F["post_mm"]
sh.t(_ox + 1.12, _oy + 0.128 * _kx, "honeycomb panel 26 mm thick, two 0.5 mm aluminium faces", size=6, src=["E-503"], role="label"); sh.t(_ox + 0.62, _oy + 0.06 * _kx, f"beam {_b[0]:.0f} x {_b[1]:.0f} mm, flanges {_b[2]:.0f} mm, web {_b[3]:.1f} mm, 1.0 apart", size=6, src=["E-503"], role="label"); sh.t(_ox + 0.62, _oy - 0.03 * _kx, f"post: square tube {_pm[0]:.0f} x {_pm[0]:.0f} x {_pm[1]:.0f} mm, 2.12 tall", size=6, src=["E-503"], role="label")
# ---- tables
_rx = 11.45; _ld = _F["loads_kN"]; _r = lambda v, d=1: "{:.{d}f} to {:.{d}f}".format(*v, d=d)
y = sh.table(_rx, 9.75, ["Load on one beam (1.0 m of room)", "kN"], [("Arriving at Mars, dry, 4 g pressing on the floor", f1(_ld["arrive mixed"])), ("Earth twin, wet, 1 g", f1(_ld["Earth mixed"])), ("Launch, dry, 2 g across", f1(_ld["down2g mixed"])), ("Living on Mars, wet", f1(_ld["Mars mixed"])), ("Living on the Moon, wet", f1(_ld["Moon mixed"]))], [4.0, 1.03], src_rows=[["E-503"]] * 5, size=6.2, rowh=0.17, title="1  What the floor carries")
y = sh.table(_rx, y - 0.42, ["Structure beside the shells, whole base", "Mass (t)"], [("Floors: panels, tracks, beams and posts", _r(_B["floors"])), ("Rack frames", _r(_B["rack frames"])), ("Ten doors and their frames", _r([_B["ten doors"][i] + _B["ten door frames"][i] for i in (0, 1)])), ("Five necks, and metal round the holes", _r([_B["five necks"][i] + _B["metal round ten holes"][i] for i in (0, 1)])), ("Bolted joints round the vessels", _r(_B["bolted joints, five rooms and the corridor"])), ("Three escape tunnels, six hatches", _r(_B["escape tunnels, six hatches"])), ("Sum", _r(R503["sum_t"])), ("High end with 25% for parts not thought of", f1(R503["sum_with_25pct_t"][1])), ("Room the 52 t charge left for it (DR-44)", _r(_T3["room_left_t"]))], [4.0, 1.03], src_rows=[["E-503"]] * 8 + [["E-489"]], size=6.2, rowh=0.17, title="2  What it weighs")
y = notes(sh, _rx, y - 0.35, [
  (f"Twice every load stays under the yield of aluminium 6061-T6 and under buckling. In use on Mars the floor sags {_F['sag_Mars_mm']:.1f} mm, limit 6.7. It is a springy floor, about {_F['hz_Mars']:.0f} beats a second.", ["E-503"]),
  ("The Earth twin at 1 g and the arrival at Mars size the beam together. The room must ride with its floor facing the pressed side of the ship (E-503) [CL].", ["E-503"]),
  (f"At launch the racks lean along the room, so the four beams under the ends of the rack runs have {R503A['end_beam_mm'][2]:.0f} mm flanges and their posts a {R503A['end_post_mm'][1]:.1f} mm wall (E-503). With posts only at the backs of the racks 4 mm would do; 5 mm is kept, and four rooms of racks weigh 0.09 t less than in the table (E-519).", ["E-503", "E-519"]),
  ("Without posts a beam weighs three times as much; four posts save nothing (E-503).", ["E-503"]),
  ("Freeze-water panels, 89 to a room, hang between beams; two more made room for covers 0.66 x 0.94 in the aisle, 4 m before and 5 m behind the middle, each over a stair to the space below (D-430, E-569). They are 100 mm deep on the Moon and 50 mm on Mars, with half the water (E-504, E-510).", ["E-504", "E-510"]),
  (f"Openings let still gas carry heat up from the water with no power: a slot 0.15 wide along each wall (4.1 m2 in all) with a sheet skirt 1.5 deep, 0.13 off the frames and notched at the stock tanks, and a grating 0.6 x 6.7 in the walkway (4.0 m2). They still do with half of every opening blocked (E-507) [CL]; the outer rack feet cover 30% of the slots (E-519).", ["E-507", "E-519"]),
  ("Water panels, the floor's underside and the shell below it have a dull finish that gives off 85% or more of a black surface's heat (E-507). Liner panels sit only above the floor: pressed aluminium, 0.5 mm where people pass, 0.4 mm behind racks (E-512) [CL].", ["E-507", "E-512"]),
  ("Posts pass through the spill tray in sealed collars. A gangway about 1.1 wide stays free beside the tanks (E-504).", ["E-504"]),
  ("G4's ducts are the largest, " + f"{_RDUCT:.2f}" + " m2 each way (D-311). With the outer corner cut off a duct clears the upper racks by 0.14 (E-519). Ducts are aluminium 5052-H32, 0.64 mm (E-512, D-805). In the commons, ribs and beams stand at 4.25, 5.0 and 6.0 past mid room, to clear escape door XO-01 (E-531) [CL]. Under the digester, at 0.5, 1.5 and 2.5, a post stands 2.58 left of the middle and the beams are 100 x 80 x 5 mm (E-537, D-513).", ["E-519", "D-311", "E-512", "E-537"]),
  ("These masses replace the flat charge of 13.4 kg/m3 on the vessels, as DR-44 asks (DR-203).", ["DR-203"])], w=5.2, size=6.2)
sh.hold(_rx, y - 0.12, "Floor, racks, door frames: review, flight shaking, ride in the ship (E-503)", "OI-598"); sh.t(_rx + 0.55, y - 0.12, "review, flight shaking, ship", size=6, role="ref", va="center")
sh.hold(_rx + 2.35, y - 0.12, "Floor openings and finish: fans on, smoke, spills, litter, wear (E-507)", "OI-603"); sh.t(_rx + 2.90, y - 0.12, "openings with fans on, smoke, spills", size=6, role="ref", va="center")
save(sh, "D-803_Floor_structure_and_air_ducts", holdpos=(5.75, 2.75), holdw=[0.65, 3.95, 0.75], keypos=(5.75, 1.6), keycols=1, keycolw=3.0)
