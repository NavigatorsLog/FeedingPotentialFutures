# ---------------- D-404 (E-480, E-481, DR-196): hatch and crossover detail ----------------
sh = S("D-404"); head(sh, "How every room hatch and crossover hatch opens, seals and latches (Moon and Mars base). Opened by hand with one lever; closed by a spring; no motor. Worked out in E-480 (DR-196). Dimensions in m.")
_L = json.load(open("../E480/results_layout_E480.json")); _e = ["E-480"]; _x = ["E-481"]
_e8 = ["E-518"]; _VR = json.load(open("../E518/results_A1_E518.json")); _VS = _VR["sleeve"]["0.3"]; _gr = _VS["guard_radius_m"]
from matplotlib.patches import Circle as _Ci, FancyBboxPatch as _FB, Wedge as _We
sh.scale = "As noted"; _A = sh.ax; _s = 1.62                                                       # inches per metre on the two large views (1 in = 0.53 m)
def _rr(cx, y0, w, h, r, **k): _A.add_patch(_FB((cx - w / 2 + r, y0 + r), w - 2 * r, h - 2 * r, boxstyle=f"round,pad={r},rounding_size={r}", **k))
def _dm(x0, y0, x1, y1, txt, tx, ty, ha="center", rot=0, src=_e):
    _A.annotate("", xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle="<|-|>,head_length=0.3,head_width=0.1", color="#333333", lw=0.7), zorder=9); sh.t(tx, ty, txt, size=6, src=src, role="label", ha=ha, rotation=rot, va="center")
def _ld(x0, y0, x1, y1): _A.plot([x0, x1], [y0, y1], color="#555555", lw=0.5, zorder=8)
# ---- 1 elevation from the corridor
_cx, _fl = 3.45, 5.55; _ax = _fl + 1.08 * _s
sh.t(0.45, 9.95, "1  Room hatch HT-Gn-01, seen from the corridor (1 in = 0.62 m)", size=8, weight="bold", role="ref")
_A.add_patch(_Ci((_cx, _ax), 1.27 * _s, fc="#f4f6f7", ec="k", lw=1.4, zorder=3))
_rr(_cx, _fl + .005 * _s, 1.08 * _s, 2.092 * _s, .19 * _s, fc="white", ec="k", lw=1.2, zorder=4); _rr(_cx, _fl + .03 * _s, 1.02 * _s, 2.032 * _s, .16 * _s, fill=False, ec="#7f8c8d", lw=0.8, ls="--", zorder=5)
_h = _cx + .54 * _s; _u = lambda u: _h - u * _s                            # u: distance from the hinge edge of the leaf
_A.add_patch(_Ci((_u(.47), _fl + 1.56 * _s), .11 * _s, fc="#d6eaf8", ec="k", lw=0.9, zorder=6)); _A.add_patch(_Ci((_cx - .87 * _s, _fl + 1.15 * _s), _gr * _s, fc="#eaeded", ec="#566573", lw=1.4, zorder=6)); _A.add_patch(_Ci((_cx - .87 * _s, _fl + 1.15 * _s), .125 * _s, fc="none", ec="k", lw=0.8, ls="--", zorder=8))
for _i in range(-5, 6):
    _q8 = _i * .03; _l8 = math.sqrt(_gr ** 2 - _q8 ** 2); _A.plot([_cx + (-.87 + _q8) * _s] * 2, [_fl + (1.15 - _l8) * _s, _fl + (1.15 + _l8) * _s], color="#aab7b8", lw=0.35, zorder=7); _A.plot([_cx + (-.87 - _l8) * _s, _cx + (-.87 + _l8) * _s], [_fl + (1.15 + _q8) * _s] * 2, color="#aab7b8", lw=0.35, zorder=7)
_A.plot([_cx - 1.10 * _s] * 2, [_fl + 1.15 * _s, _fl + 1.30 * _s], color="#b7950b", lw=2.4, zorder=8, solid_capstyle="round"); _A.add_patch(_Ci((_cx - .87 * _s, _fl + 1.47 * _s), .075 * _s, fc="white", ec="k", lw=0.9, zorder=6))
_A.plot([_u(.98), _u(.98)], [_fl + 1.12 * _s, _fl + 1.77 * _s], color="#b7950b", lw=3.0, zorder=7, solid_capstyle="round"); _A.add_patch(_Ci((_u(.98), _fl + 1.12 * _s), .035 * _s, fc="k", zorder=8))
for _y in (.27, .68, 1.12, 1.55, 1.86): _A.add_patch(Rectangle((_cx - .54 * _s - .065 * _s, _fl + (_y - .035) * _s), .06 * _s, .07 * _s, fc="#aab7b8", ec="k", lw=0.6, zorder=6)); _A.add_patch(Rectangle((_h + .02 * _s, _fl + (_y + .075) * _s), .05 * _s, .05 * _s, fc="white", ec="k", lw=0.6, zorder=6))
for _y in (.38, 1.08, 1.78): _A.add_patch(Rectangle((_h + .09 * _s, _fl + (_y - .075) * _s), .04 * _s, .15 * _s, fc="#566573", ec="k", lw=0.5, zorder=6))
sh.sym("dot", _cx, _fl - 0.36, tag="HT-Gn-01", tag_pos=None) if False else None
_A.plot([_cx - 1.05 * _s, _cx + 1.05 * _s], [_fl, _fl], color="k", lw=1.6, zorder=6); sh.t(_cx + 1.0 * _s, _fl - 0.13, "corridor floor", size=6, ha="right", role="ref")
_dm(_cx - .51 * _s, _fl - 0.12, _cx + .51 * _s, _fl - 0.12, "opening 1.02", _cx, _fl - 0.24); _dm(_cx + .30 * _s, _fl + .03 * _s, _cx + .30 * _s, _fl + 2.062 * _s, "opening 2.032", _cx + .235 * _s, _fl + .62 * _s, rot=90)
_dm(_cx, _ax, _cx + 1.27 * _s * .79, _ax + 1.27 * _s * .613, "neck radius 1.27", _cx + .60 * _s, _ax + .22 * _s, ha="left")
for _tx, _ty, _px, _py, _txt, _ro in ((0.45, 9.55, _u(.98), _fl + 1.75 * _s, "lever, 0.65 long", "label"), (0.45, 9.15, _cx - .87 * _s, _fl + 1.53 * _s, "gauge, no power", "label"), (0.45, 6.2, _cx - .92 * _s, _fl + 1.04 * _s, "MPEV-Gn-01", "tag"), (0.45, 5.75, _cx - .57 * _s, _fl + .27 * _s, "5 sprung bolts", "label"), (5.35, 9.55, _u(.47), _fl + 1.66 * _s, "window 0.22", "label"), (5.35, 5.75, _h + .11 * _s, _fl + .38 * _s, "3 hinges, 0.11 out", "label"), (5.35, 5.4, _h + .045 * _s, _fl + .345 * _s, "5 fixed hooks", "label")):
    sh.t(_tx, _ty, _txt, size=6, role=_ro, src=_e, va="center", weight="bold" if _ro == "tag" else "normal"); _ld(_tx + (0.05 * len(_txt) + .1 if _tx < 2 else -.05), _ty, _px, _py)
sh.t(0.45, 6.07, "air valve, bore 0.25,", size=6, role="label", src=_e, va="center"); sh.t(0.45, 5.94, "behind a wire guard", size=6, role="label", src=_e8, va="center"); sh.t(0.45, 9.42, "one on each face", size=6, role="ref", va="center")
sh.sym("box", _cx, _fl + .22 * _s, tag="SBA-Gn-01", tag_pos=None, w=0.72, h=0.17, label="SBA-Gn-01"); sh.t(_cx, _fl + .07 * _s, "jack, on the latch edge", size=6, ha="center", role="ref", in_symbol=True)
sh.sym("instrument", 5.75, 8.75, tag="PDT-Gn-138", letters="PDT", loop="138"); sh.t(5.35, 8.42, "display, both faces", size=6, va="center", role="ref")
# ---- 2 plan at lever height
_k = 1.05; _px, _py = 8.6, 5.62; _P = lambda x, z: (_px + x * _k, _py + z * _k)   # x across the opening, z from the corridor centre line into the room
sh.t(6.55, 9.95, "2  Plan through the neck at lever height (1 in = 0.95 m)", size=8, weight="bold", role="ref")
_z0, _pl = 0.0, _L["door_plane_m"]; _rs2 = _L["ramp"]["starts_at_m"]; _re2 = _L["ramp"]["ends_at_m"]
for _sg in (-1, 1):
    _A.plot([_P(_sg * 1.27, 1.16)[0]] * 2, [_P(0, 1.72)[1], _P(0, 2.62)[1]], color="k", lw=2.0, zorder=5); _A.plot([_P(_sg * 1.27, 0)[0], _P(_sg * 1.5, 0)[0]], [_P(0, 1.72)[1]] * 2, color="k", lw=2.0, zorder=5)
    _A.add_patch(Rectangle(_P(-1.27 if _sg < 0 else .51, _pl - .03), .76 * _k, .03 * _k, fc="k", zorder=6)); _A.plot([_P(_sg * .5, 0)[0]] * 2, [_P(0, _rs2)[1], _P(0, _re2)[1]], color="#1e8449", lw=0.9, zorder=5)
_A.plot([_P(-1.5, 0)[0], _P(1.5, 0)[0]], [_P(0, 0)[1]] * 2, color="#922b21", lw=0.8, ls="-.", zorder=5); sh.t(_P(-1.5, 0)[0], _P(0, 0)[1] + 0.07, "corridor centre line", size=6, role="ref")
_A.add_patch(Rectangle(_P(-.54, _pl - .061 - .0), 1.08 * _k, .061 * _k, fc="#d5dbdb", ec="k", lw=0.9, zorder=7))                                    # shut
_A.add_patch(Rectangle(_P(.65 - .061, _pl - .061 - 1.19), .061 * _k, 1.08 * _k, fc="white", ec="k", lw=0.9, ls="--", zorder=7)); _A.add_patch(_Ci(_P(.65, _pl - .061), .022 * _k, fc="k", zorder=8))   # open 90 degrees
_A.add_patch(_We(_P(.65, _pl - .061), 1.19 * _k, 180, 270, width=0.001, ec="#7f8c8d", fc="none", lw=0.7, ls=":", zorder=6))
sh.t(*_P(.72, .95), "open, 90 degrees", size=6, role="ref"); sh.t(*_P(-1.2, _pl + .08), "shut", size=6, role="ref"); sh.t(*_P(-.45, .5), "CORRIDOR", size=6.5, weight="bold", ha="center", role="ref"); sh.t(*_P(0, 3.72), "ROOM", size=6.5, weight="bold", ha="center", role="ref")
for _i in range(6): _A.plot([_P(-.5, 0)[0], _P(.5, 0)[0]], [_P(0, _rs2 + (_re2 - _rs2) * _i / 5)[1]] * 2, color="#1e8449", lw=0.5, zorder=5)
sh.t(*_P(0, (_rs2 + _re2) / 2 + .1), "ramp down 1 in 8", size=6, ha="center", va="center", role="label", src=_e, bbox=dict(fc="white", ec="none", pad=0.6))
_dm(*_P(-1.38, 0), *_P(-1.38, _pl), f"{f3(_pl)}", _P(-1.48, 0)[0], _P(0, _pl / 2 - .25)[1], rot=90); _dm(*_P(.62, _rs2), *_P(.62, _re2), f"{f2(_L['ramp']['length_m'])}", _P(.72, 0)[0], _P(0, (_rs2 + _re2) / 2)[1], rot=90)
_dm(*_P(-.51, _pl + .30), *_P(.51, _pl + .30), "1.02", *_P(0, _pl + .40))
sh.t(6.55, _P(0, 0)[1] - 0.17, f"With the door open, {f2(_L['set_back']['way_past_m'])} m of corridor stays clear. The room floor is {f3(_L['ramp']['rise_m'])} m below the corridor floor.", size=6, role="label", src=_e)
sh.hold(6.55, _P(0, 0)[1] - 0.36, "Hatch mock-up, corridor openings and seal: tests, pressure-vessel check (E-480)", "OI-580"); sh.t(7.05, _P(0, 0)[1] - 0.36, "mock-up, corridor openings and seal", size=6, role="ref", va="center")
# ---- 3 crossover
_ox, _oy = 1.5, 2.75; _q = 0.9
sh.t(0.45, 4.62, "3  Crossover hatch, seen from the room (1 in = 1.1 m)", size=8, weight="bold", role="ref")
_L531 = json.load(open("../E531/results_E531.json")); _B5 = _L531["best"]; _x5 = ["E-531"]
for _i in (-1, 1): _A.add_patch(Rectangle((_ox + _i * .50 * _q - .035 * _q, _oy + .02), .07 * _q, 1.78 * _q, fc="#d5d8dc", ec="#7f8c8d", lw=0.6, zorder=2))
_rr(_ox, _oy + .27 * _q, .90 * _q, 1.36 * _q, .32 * _q, fc="#f4f6f7", ec="k", lw=1.3, zorder=3); _rr(_ox, _oy + .34 * _q, .76 * _q, 1.22 * _q, .25 * _q, fc="white", ec="k", lw=1.1, zorder=4); sh.t(_ox + .56 * _q, _oy + 1.72 * _q, "shell rib", size=6, role="ref")
_A.plot([_ox + .30 * _q] * 2, [_oy + .85 * _q, _oy + 1.25 * _q], color="#b7950b", lw=2.4, zorder=7); _A.plot([_ox - 1.0 * _q, _ox + 1.0 * _q], [_oy] * 2, color="k", lw=1.4, zorder=5); sh.t(_ox - 1.0 * _q, _oy - 0.12, "room floor", size=6, role="ref")
_dm(_ox - .38 * _q, _oy + .50 * _q, _ox + .38 * _q, _oy + .50 * _q, "0.76", _ox + .06 * _q, _oy + .60 * _q, src=_x); _dm(_ox - .30 * _q, _oy + .34 * _q, _ox - .30 * _q, _oy + 1.56 * _q, "1.22", _ox - .19 * _q, _oy + .95 * _q, rot=90, src=_x)
_yx = sh.table(2.95, 4.36, ["Tunnel", "Hatches", "Joins", "Centre, past mid room (m)"], [("XO-01", "HT-XO-01A, -01B", "C1 and G2", f"{_B5['XO-01']['local']['C1']:.1f} in C1; {_B5['XO-01']['local']['G2']:.1f} in G2"), ("XO-02", "HT-XO-02A, -02B", "G2 and G4", f"{_B5['XO-02']['local']['G2']:.1f} in both"), ("XO-03", "HT-XO-03A, -03B", "G1 and G3", f"{_B5['XO-03']['local']['G1']:.1f} in both")], [0.62, 1.15, 0.85, 1.6], src_rows=[_x5] * 3, size=6.2, rowh=0.17, title="Where the crossovers go (E-481, moved in E-531)")
notes(sh, 2.95, _yx - 0.22, [("Each sits midway between two shell ribs, 1.0 m apart, 20 mm clear of both. Tunnel 0.90 x 1.36 m outside, 3 mm skin, ribbed. The places used before put a rib through all six openings (E-531).", _x5), ("For escape only: normally shut, hand lever each side, open into the room, 0.76 x 1.22 m clear. A crew member in a breathing set passes; a stretcher does not.", _x), ("Beside each one, two outer rack bays are left out, floor to 2.0 m kept clear. The four places lost at each end are made up by four bays at the far end of every growth room, beside the cooling coil (E-482).", ["E-481", "E-482"])], title="Crossover notes", w=4.3, size=6.0)
# ---- 4 section through the air valve (E-518)
_vx, _vy, _w = 8.35, 2.95, 1 / 0.20                                           # inches per metre; axis across, corridor left, room right
_Vx = lambda x: _vx + x * _w; _Vy = lambda y: _vy + y * _w
def _vb(x, y, w, h, fc, ec="k", lw=0.7, z=5, **k): _A.add_patch(Rectangle((_Vx(x), _Vy(y)), w * _w, h * _w, fc=fc, ec=ec, lw=lw, zorder=z, **k))
sh.t(6.55, 4.62, "4  Air valve MPEV-Gn-01, section, drawn shut (1 in = 0.20 m)", size=8, weight="bold", role="ref")
_b, _h = _VS["bore_m"], _VS["port_height_m"]; _rp, _cp = _VS["room_side_proud_m"], _VS["corridor_side_proud_m"]
for _sg in (-1, 1):
    _vb(-.030, _b / 2 if _sg > 0 else -.235, .030, .235 - _b / 2, "#424949")                                          # fixed plate
    _vb(0, _sg * (_b / 2 + .004) - .004, _h, .008, "white", lw=0.5, ls=":")                                          # cage, with the ports
    _vb(.001, _sg * (_b / 2 + .0145) - .0035, _h, .007, "#f1c40f", lw=0.8, z=7)                                      # sleeve over the ports
    _vb(_h + .012, _sg * (_b / 2 + .0145) - .0035, _h, .007, "none", ec="#b7950b", lw=0.6, ls="--", z=6)               # where it parks when open
    _A.annotate("", xy=(_Vx(_h + .030), _Vy(_sg * (_b / 2 + .0145))), xytext=(_Vx(_h - .012), _Vy(_sg * (_b / 2 + .0145))), arrowprops=dict(arrowstyle="-|>", color="#922b21", lw=1.0), zorder=9)
    _A.plot([_Vx(0), _Vx(_rp)], [_Vy(_sg * _gr)] * 2, color="#7f8c8d", lw=1.6, ls=(0, (1.2, .8)), zorder=6); _A.plot([_Vx(-.030), _Vx(-.030 - _cp)], [_Vy(_sg * _gr)] * 2, color="#7f8c8d", lw=1.6, ls=(0, (1.2, .8)), zorder=6)
_vb(_h, -_b / 2 - .008, .010, _b + .016, "#aab7b8"); _A.plot([_Vx(_rp)] * 2, [_Vy(-_gr), _Vy(_gr)], color="#7f8c8d", lw=1.6, ls=(0, (1.2, .8)), zorder=6); _A.plot([_Vx(-.030 - _cp)] * 2, [_Vy(-_gr), _Vy(_gr)], color="#7f8c8d", lw=1.6, ls=(0, (1.2, .8)), zorder=6)
_dm(_Vx(-.012), _Vy(-_b / 2), _Vx(-.012), _Vy(_b / 2), "", 0, 0); sh.t(_Vx(.012), _Vy(0), f"bore {f2(_b)}", size=6, src=_e8, role="label", va="center", ha="center", rotation=90)
sh.t(_Vx(-.085), _Vy(-.262), "CORRIDOR", size=6, weight="bold", ha="right", role="ref"); sh.t(_Vx(.060), _Vy(-.262), "ROOM", size=6, weight="bold", role="ref")
for _tx, _ty, _px, _py, _txt in ((9.62, 4.18, _h * .55, _b / 2 + .018, "sleeve, slides 75 mm"), (9.62, 3.80, _rp, .150, "wire guard, 10 mm holes"), (9.62, 3.35, _h + .010, .070, "fixed end, takes the load"), (9.62, 2.50, _h * .5, -_b / 2 - .004, "ports round the cage"), (9.62, 2.12, -.004, -.215, "fixed plate")):
    sh.t(_tx, _ty, _txt, size=6, role="label", src=_e8, va="center"); _ld(_tx - .05, _ty, _Vx(_px), _Vy(_py))
_yv = sh.table(0.45, 2.02, ["Air valve (E-518, hand calculations)", "Worked out", "Limit"], [
    ("Pressure left on the door, 100 mm hole, both guards on (kPa)", f"{_VS['kPa']:.2f}", "0.93"), ("Lever work it takes at 17 kPa, before seals (J)", f"{_VS['work_J_17']:.1f}", f"{_VR['half_J']:.1f}"),
    ("The same at 56.5 kPa, seals counted (J)", f"{_VS['with_seals_100_J_56.5']:.1f}", f"{_VR['left_J']:.1f}"), ("Most the seals may press (N per metre)", "", f"{_VS['seal_limit_N_per_m'] // 10 * 10:.0f}"),
    ("Pull on a hand laid on the guard, worst (N)", f"{_VS['hand_N']['56.5']:.0f}", "110"), ("A single round disc instead, at 17 kPa: twist, as a share of all the lever has left", f"up to {_VR['single disc']['times_over'] / 2:.0f} times", "half")], [3.55, 0.95, 0.75], src_rows=[_e8] * 6, size=6.2, rowh=0.165, title="Why a sleeve and not a disc")
# ---- tables, right
y = sh.table(11.0, 9.95, ["What the lever does", "Swing", "What happens"], [("1. Look, squeeze the grip", "0", "gauge read; grip frees the lever"), ("2. First part of the swing", "0 to 60 degrees", "valve opens, five bolts draw back"), ("3. Second part", "60 to 160 degrees", "jack pushes the edge out 110 mm"), ("4. Pull the bar", "", "door swings into the corridor"), ("5. Let go", "", "spring shuts it, bolts snap home")], [1.75, 1.2, 2.4], src_rows=[_e] * 5, size=6.2, rowh=0.17, title="Opening it, in order (E-480)")
y = sh.table(11.0, y - 0.42, ["Force, time or load", "Worked out", "Limit"], [("Lever, everyday (N)", "37", "58"), ("Lever, leaving a leaking room, 56.5 kPa (N)", "47", "58"), ("Lever, leaving a leaking room, 66.2 kPa (N)", "55", "58"), ("Air pressing on the door in that leak (N)", "about 2,100", ""), ("Time to pass, ordinary and leak (s, estimates)", "27 and 42", "60"), ("Reverse load on bolts and hooks (kN)", "165", ""), ("Closer spring (N m)", "12", ""), ("Door mass (kg)", "about 84", "")], [3.1, 1.25, 1.0], src_rows=[_e] * 8, size=6.2, rowh=0.165, title="Forces (hand calculations, assumed friction)")
yn = notes(sh, 11.0, y - 0.3, [
  ("The door is a hinged plug on the corridor side: corridor air seats it if the room leaks. If the corridor leaks, five bolts and five fixed hooks hold it shut.", _e),
  ("MPEV-Gn-01 is a sleeve that slides over ports, so air pressure does not push it along (view 4). A cam on the lever moves it; let go and a spring shuts it. A yellow arm on each face shows it: flat is shut, pointing at you is open. It is opened only to leave or to rescue, and the segment hatches are shut behind (D-611, SF-35).", ["E-084", "E-480", "E-518"]), ("The gauge reads 5 kPa each way, for judging when the door will move, and must survive 66 kPa. PDT-Gn-138 shows the full range.", _e8),
  ("Spine hatches HT-SP-01 to HT-SP-04, HT-SL-01 of the surface lock (D-419) and the Lookout hatch HT-LK-01 use the same lever, valve, bolts and closer. HT-SP-01 also has a release that lets it swing shut after the crew-clear delay (D-610).", _e),
  ("Electricity runs only displays, alarms and that release. With no power every hatch still opens.", _e),
  ("Sizes and forces come from calculation. A person must push a full-size mock-up before anyone relies on them. Each room neck cuts a 2.54 m hole in a corridor tube 3.44 m across, twice as a facing pair, so a pressure-vessel engineer must design the reinforcement (OI-581).", _e),
  ("Service crossings: every pipe, duct and cable crosses the neck beside the door through a double-seal fitting with an inside isolation valve (D-620). All but the fire water holes have their place on D-417; still open: " + sh.hold_label("Corridor: brackets, seals, fire water holes, plate strength, drains, noise (E-545)", "OI-636") + ".", ["E-074", "E-545"])], w=5.55, size=6.3)
save(sh, "D-404_Hatch_and_crossover_detail", holdpos=(11.2, 2.75), holdw=[0.6, 4.1, 0.7], keypos=(6.6, 3.3), keycols=1, keycolw=3.0)
