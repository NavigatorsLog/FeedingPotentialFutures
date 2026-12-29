"""Rev GB to Rev GC (E-517, E-518): notes that carried typed copies of room numbers now read the room tables; D-600's lights-off heat corrected; the air valve beside each hatch drawn as a balanced sleeve (D-404)."""
DAY = "2026-12-29"; n = 0; T = "../E485/tables/"
src = open("draw_gb.py", encoding="utf-8").read()
def edit(s, a, b, count=1):
    global n
    assert s.count(a) == count, (a[:140], s.count(a)); n += 1; return s.replace(a, b)
def rep(a, b, count=1):
    global src; src = edit(src, a, b, count)
rep('REV = "GB"', 'REV = "GC"'); rep('E-512 AI checks; safety gate not yet passed (DR-25)', 'E-518 AI checks; safety gate not yet passed (DR-25)')
g = 'soil bags and ducts chosen (E-510 to E-512)")'; rep(g, g + ', ("GC", "' + DAY + '", "Notes read the room tables, D-600 lights-off heat corrected (E-517); air valve drawn as a guarded sleeve, D-404 (E-518)")')
# one place for the numbers the notes quote (E-517)
i = src.index('E339 = json.load(open("../E339/results_E339.json"))')
src = src[:i] + f'''_ROOMT = lambda k: json.load(open("{T}" + k + ".json")); _G4 = ("G1", "G2", "G3", "G4"); _RP = _ROOMT("E205")["SB_DR82"]; _RC = _ROOMT("peaks_e058fmt")["peak_connected"]; _R49 = _ROOMT("E049")["rules"]["R2"]["totals"]; _RK8 = _ROOMT("E188k"); _R62 = _ROOMT("e062")   # E-517
_lh = lambda f, d=1: "{{:.{{}}f}} to {{:.{{}}f}}".format(min(f(g) for g in _G4), d, max(f(g) for g in _G4), d); _R600 = (_lh(lambda g: _R62["partB"]["modules"][g]["resid_shed_kW"]), _lh(lambda g: _R62["partB"]["modules"][g]["A"]["R2_capacity_kW"]), _lh(lambda g: _R62["partA"]["modules"][g]["nonlight_design"], 0))
_RDUCT = _ROOMT("E188")["options"]["B"]["rooms"]["G4"]["day"]["V_m3_s"] / 6; _RSH = [v["share"] for v in _RK8["K1"].values()]; _RST = max(v["start_A"] for v in _RK8["K2"].values() if "start_A" in v)
''' + src[i:]; n += 1
j = src.index("\n", src.index('E339 = json.load(open("../E339/results_E339.json"))'))
src = src[:j] + '''
_k5 = (_RP["avg_kW"] + 7.7) / (P10["connected_kW"] + 7.7); P10 = dict(P10, connected_kW=_RP["avg_kW"], growth=dict(P10["growth"], design_kW=_R49["design_kW"], target_kW=_R49["target_kW"])); _d5 = {k: P10E[k] * _k5 for k in ("chiller_kW", "fans_kW")}; P10E = dict(P10E, **_d5, design_day_kW=_RP["avg_kW"] + 7.7 + round(_d5["chiller_kW"], 1) + round(_d5["fans_kW"], 1))   # E-517: the Earth twin's load follows the room tables''' + src[j:]; n += 1
rep('running 46% to 80% of it, a start at most 220 A per feeder, bus restart about 754 A', 'running " + f"{min(_RSH):.0%} to {max(_RSH):.0%} of it, a start at most {_RST:.0f} A per feeder, bus restart about {_RK8[\'K3\'][\'drive\'][\'A\']:.0f} A" + "')
rep('leave 5.5 to 16.7 kW against 21.8 to 63.7 kW of remaining capacity (D-320, E-485). Lights off alone would leave 20 to 55 kW', 'leave " + _R600[0] + " kW against " + _R600[1] + " kW of remaining capacity (D-320, E-485). Lights off alone would leave " + _R600[2] + " kW')
rep('about 977 A at 160 V', 'about " + f"{_ROOMT(\'bus_kW\') * 1000 / 160:.0f}" + " A at 160 V')
for a, b in (("d205_section_gb.py", "d205_section_gc.py"), ("d803_section_gb.py", "d803_section_gc.py"), ("d203_403_section_fw.py", "d203_403_section_gc.py"), ("d404_section_ft.py", "d404_section_gc.py")): rep(f'exec(open("{a}").read())', f'exec(open("{b}").read())')
open("draw_gc.py", "w", encoding="utf-8").write(src)
def sec(a, b, *ed):
    s = open(a, encoding="utf-8").read()
    for x in ed: s = edit(s, *x)
    open(b, "w", encoding="utf-8").write(s)
sec("d205_section_gb.py", "d205_section_gc.py", ('M = json.load(open("../E342/results_E342_v2.json"))["P10"]["retotal"]', 'M = _ROOMT("E342")'))
sec("d803_section_gb.py", "d803_section_gc.py", ("""("G4's ducts are the largest, 1.93 m2 each way (D-311).""", """("G4's ducts are the largest, " + f"{_RDUCT:.2f}" + " m2 each way (D-311)."""))
sec("d203_403_section_fw.py", "d203_403_section_gc.py", ('"291.0 to 296.1", "E-485"', 'f"{_RP[\'avg_kW\'] + 2.6:.1f} to {_RP[\'avg_kW\'] + 7.7:.1f}", "E-485"'), ('"325.2 / 344.4", "E-485"', 'f"{_RP[\'peak_kW\'] + 10:.1f} / {_RC + 10:.1f}", "E-485"'))
# D-404: the valve (E-518)
V = '''_e8 = ["E-518"]; _VR = json.load(open("../E518/results_A1_E518.json")); _VS = _VR["sleeve"]["0.3"]; _gr = _VS["guard_radius_m"]
'''
DET = '''# ---- 4 section through the air valve (E-518)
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
'''
s = open("d404_section_ft.py", encoding="utf-8").read()
s = edit(s, "from matplotlib.patches import Circle as _Ci", V + "from matplotlib.patches import Circle as _Ci")
s = edit(s, '_A.add_patch(_Ci((_cx - .87 * _s, _fl + 1.15 * _s), .125 * _s, fc="#fdebd0", ec="k", lw=1.0, zorder=6))', '''_A.add_patch(_Ci((_cx - .87 * _s, _fl + 1.15 * _s), _gr * _s, fc="#eaeded", ec="#566573", lw=1.4, zorder=6)); _A.add_patch(_Ci((_cx - .87 * _s, _fl + 1.15 * _s), .125 * _s, fc="none", ec="k", lw=0.8, ls="--", zorder=8))
for _i in range(-5, 6):
    _q8 = _i * .03; _l8 = math.sqrt(_gr ** 2 - _q8 ** 2); _A.plot([_cx + (-.87 + _q8) * _s] * 2, [_fl + (1.15 - _l8) * _s, _fl + (1.15 + _l8) * _s], color="#aab7b8", lw=0.35, zorder=7); _A.plot([_cx + (-.87 - _l8) * _s, _cx + (-.87 + _l8) * _s], [_fl + (1.15 + _q8) * _s] * 2, color="#aab7b8", lw=0.35, zorder=7)
_A.plot([_cx - 1.10 * _s] * 2, [_fl + 1.15 * _s, _fl + 1.30 * _s], color="#b7950b", lw=2.4, zorder=8, solid_capstyle="round")''')
s = edit(s, 'sh.t(0.45, 6.07, "valve, bore 0.25", size=6, role="label", src=_e, va="center")', 'sh.t(0.45, 6.07, "air valve, bore 0.25,", size=6, role="label", src=_e, va="center"); sh.t(0.45, 5.94, "behind a wire guard", size=6, role="label", src=_e8, va="center")')
s = edit(s, '("MPEV-Gn-01 closes when released. It is opened only to leave or to rescue, and the segment hatches are shut behind (D-611, SF-35).", ["E-084", "E-480"])', '("MPEV-Gn-01 is a sleeve that slides over ports, so air pressure does not push it along (view 4). A cam on the lever moves it; let go and a spring shuts it. A yellow arm on each face shows it: flat is shut, pointing at you is open. It is opened only to leave or to rescue, and the segment hatches are shut behind (D-611, SF-35).", ["E-084", "E-480", "E-518"]), ("The gauge reads 5 kPa each way, for judging when the door will move, and must survive 66 kPa. PDT-Gn-138 shows the full range.", _e8)')
s = edit(s, "# ---- tables, right", DET + "# ---- tables, right")
open("d404_section_gc.py", "w", encoding="utf-8").write(s); print("edits", n)
