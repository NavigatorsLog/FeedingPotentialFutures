"""Rev GA to Rev GB (E-510 to E-512, DR-206, DR-207): 75 mm of aerogel and half the freeze water in the Mars growth rooms, a leak budget, liner, soil bags and ducts chosen."""
DAY = "2026-12-29"; n = 0
src = open("draw_ga.py", encoding="utf-8").read()
def edit(s, a, b, count=1):
    global n
    assert s.count(a) == count, (a[:140], s.count(a)); n += 1; return s.replace(a, b)
def rep(a, b, count=1):
    global src; src = edit(src, a, b, count)
rep('REV = "GA"', 'REV = "GB"'); rep('E-507 AI checks; safety gate not yet passed (DR-25)', 'E-512 AI checks; safety gate not yet passed (DR-25)')
rep('holds corrected (E-506, E-507)")', 'holds corrected (E-506, E-507)"), ("GB", "' + DAY + '", "Mars growth rooms: 75 mm aerogel, half the freeze water, leak limit; liner, soil bags and ducts chosen (E-510 to E-512)")')
H = "Leaks past the Mars insulation: 8 W/K a room, door neck and seams (E-511)"
i = src.index('R487 = json.load(open("../E487/results_E487.json"))')
src = src[:i] + 'NEWH["' + H + '"] = (188, "OI-604")\nP510 = json.load(open("../E510/results_post_E510.json")); A510 = json.load(open("../E510/results_E510.json"))["layouts"]["a: 91 panels, 50 mm deep"]["table"]; H511 = json.load(open("../E510/results_heater_E511.json")); P512 = json.load(open("../E510/results_post_E512.json")); T512 = json.load(open("../E510/results_E512.json"))\n_m5 = lambda k: [A510[g][k] for g in ("G1", "G2", "G3", "G4")]\n' + src[i:]; n += 1
# D-340
rep('("Mars: heat to hold 10 degC per module, 50 mm aerogel (kW)", f1(MC["combustion"]["best"]["P_hold_kW_max_module"]))', '("Mars: heat to hold 10 degC per module, 75 mm aerogel (kW)", f1(H511["kW_a_room"]))')
a = src.index('        ("Mars: free cooling 20 to 10 degC before firing (h)"'); b = src.index("\n", a) + 1; src = src[:a] + '        ("Mars: burner box, as drawn for 50 mm (kW)", f1(MC["combustion"]["best"]["P_hold_kW_max_module"])),\n' + src[b:]; n += 1
rep('f1((MC["combustion"]["best"]["ch4_kg"] + MC["combustion"]["best"]["o2_kg"]) / 1e3)', 'f1(H511["gas_t"])')
rep("""("Mars: added mass with composite tanks, 4 modules (t)", f"{f1(A69['copv_best_earth_gas_t'])} to {f1(A69['copv_average_earth_gas_t'])}")""", """("Mars: added mass with composite tanks, 4 modules (t)", "{} to {}".format(*(f1(v) for v in H511["composite_t"])))""")
rep('src_rows=[["E-069", "E-485"]] * len(rows), size=6.2, title="Sizing (E-069 tank masses; current room and bigger plan, E-375)")', 'src_rows=[["E-069", "E-485"]] * 2 + [["E-511"]] * 4 + [["E-069", "E-485"]] * 2, size=6.2, title="Sizing (E-069 tank masses; Mars at 75 mm, E-511; Moon, E-375)")')
rep("""in composite tanks, about " + f"{f1(A69['copv_best_earth_gas_t'])} to {f1(A69['copv_average_earth_gas_t'])}" + " t for four modules (E-069 amendment, sourced tank masses; current room and bigger plan, E-375); the tanks""", """in composite tanks, about " + "{} to {}".format(*(f1(v) for v in H511["composite_t"])) + " t for four modules behind 75 mm of aerogel, with the leak limit of 8 W/K a room counted (E-511); the tanks""")
rep("40 times the limit; thicker aerogel adds more mass than it saves.\", [\"E-069\", \"DR-19\"])", "40 times the limit. These four comparisons are for 50 mm (E-375).\", [\"E-069\", \"DR-19\"])")
# D-400
i = src.index('  ("With no power, water tanks TK-TM-Gn (" + _w486'); j = src.index('sh.hold_label("Thermal-mass water: polyethylene panels', i)
src = src[:i] + """  ("With no power, water tanks TK-TM-Gn (" + _w486 + " t in G1 to G4 on the Moon, half on Mars) keep a room above 5 degC for " + f"{min(_p5('moon', 'settled')):.0f}" + " to " + f"{max(_p5('moon', 'settled')):.0f}" + " h under its soil on the Moon and " + f"{min(_m5('settled')):.0f}" + " to " + f"{max(_m5('settled')):.0f}" + " h on Mars; before it " + f"{min(_p5('moon', 'before_soil')):.0f}" + " to " + f"{max(_p5('moon', 'before_soil')):.0f}" + " and " + f"{min(_m5('before_soil')):.0f}" + " to " + f"{max(_m5('before_soil')):.0f}" + " h (E-507, E-510; " + """ + src[j:]; n += 1
L = src.split("\n"); k = [q for q, x in enumerate(L) if "of insulation on Mars is a planning value" in x or "insulation on Mars is a planning value" in x]; print("planning value at", k)
rep('(HOLD 179, D-801). The 50 mm of"', '(HOLD 179, D-801). On Mars"'); rep('"insulation on Mars is a planning value (HOLD 63)."', '"growth rooms carry 75 mm of insulation, the rest 50 mm (DR-206, HOLD 63)."')
rep('exec(open("d802_section_ga.py").read())', 'exec(open("d802_section_gb.py").read())'); rep('exec(open("d803_section_ga.py").read())', 'exec(open("d803_section_gb.py").read())'); rep('exec(open("d205_section_fz.py").read())', 'exec(open("d205_section_gb.py").read())')
open("draw_gb.py", "w", encoding="utf-8").write(src)
# D-802
s = open("d802_section_ga.py", encoding="utf-8").read()
s = edit(s, '"50 mm aerogel", ["DR-146"], "left")', '"75 mm aerogel", ["DR-206"], "left")')
i = s.index('y = sh.table(_rx, y - 0.42, ["Mars, unpowered room, 50 mm aerogel"'); k = s.index("\n", i)
s = s[:i] + '''y = sh.table(_rx, y - 0.42, ["Mars, no power, 75 mm aerogel, half the water", "G1", "G2", "G3", "G4"], [("Before its soil (needed 6.1)", *[f1(v) for v in _m5("before_soil")]), ("With its soil, worst case (needed 11.5)", *[f1(v) for v in _m5("settled")]), ("With its soil, middle case", *[f1(v) for v in _m5("middle")])], [2.55, 0.62, 0.62, 0.62, 0.62], src_rows=[["E-510"]] * 3, size=6.2, rowh=0.17, title="2  Mars: hours above 5 degC")''' + s[k:]; n += 1
s = edit(s, '("Mars keeps 50 mm of aerogel for now. 75 mm with half the freeze water would hold longer and weigh less: Christopher decides (E-507, OI-534).", ["E-507"])',
    '("Mars growth rooms have 75 mm of aerogel and half the freeze water: Christopher, 2026-12-29 (DR-206). The commons and the corridor keep 50 mm.", ["E-510", "DR-206"]),\n  (f"Door neck, tunnels, seams and pipes may let out at most {R511L:.0f} W/K a room. Start-up test before the soil: a room that needs more than {H511[\'startup_limit_W_K\']:.0f} W for each degree warmer than outside does not pass (E-511) [CL].", ["E-511"])')
s = edit(s, "# ---- filling order\n", '# ---- filling order\nR511L = json.load(open("../E510/results_E511.json"))["limit_new"][0][0]\n')
s = edit(s, 'Rooms stand 1.0 m apart, so two neighbours share one wall (E-484).", ["E-484"])', 'Rooms stand 1.0 m apart, so two neighbours share one wall (E-484). Bags are 1.0 x 0.5 x 0.5 m, 375 kg, woven aramid; the base takes about " + f"{P512[\'bag\'][\'count\']:,}" + " (E-512) [CL].", ["E-484", "E-512"])')
s = edit(s, 'sh.t(_rx + 2.3, y - 0.12, "bag cloth, wall stability, digging rate", size=6, role="ref", va="center")', 'sh.t(_rx + 2.3, y - 0.12, "bags: wall stability, sun, digging", size=6, role="ref", va="center"); sh.hold(_rx + 3.95, y - 0.12, "' + H + '", "OI-604"); sh.t(_rx + 4.5, y - 0.12, "heat leaks", size=6, role="ref", va="center")')
i = s.index("def _bagarc("); k = s.index("def _room("); s = s[:i] + """def _bagarc(cx, r0, th, a0, a1, n):                                                                 # E-512: one course of bags 0.5 thick, 1.0 long round the top
    for i in range(n):
        b0, b1 = a0 + (a1 - a0) * i / n + 0.006, a0 + (a1 - a0) * (i + 1) / n - 0.006; ts = [b0 + (b1 - b0) * j / 9 for j in range(10)]
        _A.add_patch(_Ps([_pt(cx, r0 + 0.02, t) for t in ts] + [_pt(cx, r0 + th, t) for t in ts[::-1]], closed=True, fc=_SOIL, ec="#8a7660", lw=0.6, zorder=4))
def _wall(cx, sg, xin, yg, ytop):
    n = 8; dy = (ytop - yg) / n
    for i in range(n): _A.add_patch(Rectangle((cx + (sg * xin if sg > 0 else -(xin + 0.5)) * _K, _cy + (yg + i * dy + 0.015) * _K), 0.5 * _K, (dy - 0.03) * _K, fc=_SOIL, ec="#8a7660", lw=0.6, zorder=4))
""" + s[k:]; n += 1
s = edit(s, "off = 0.215 if moon else 0.05;", "off = 0.215 if moon else 0.075;"); s = edit(s, "(_R + 0.05) * _K, 0, 360, width=0.05 * _K", "(_R + 0.075) * _K, 0, 360, width=0.075 * _K"); s = edit(s, "-math.pi / 2, math.pi / 2, 22)", "-math.pi / 2, math.pi / 2, 13)"); s = edit(s, "_pt(_xr, _R + 0.03, -0.35)", "_pt(_xr, _R + 0.04, -0.35)")
i = s.index("for _i in range(4): _A.add_patch(_Fb("); k = s.index("\n", i); s = s[:i] + "_bt = [(_ox + 0.01 * _kx, _oy + 0.226 * _kx), (_x1 - 0.01 * _kx, _oy + 0.226 * _kx)] + [(_x1 - (0.01 + 0.1325 * _j) * _kx, _oy + (0.35 + (0.008 if _j % 2 else -0.004)) * _kx) for _j in range(9)]; _A.add_patch(_Ps(_bt, closed=True, fc=_SOIL, ec='#8a7660', lw=0.7, zorder=4))" + s[k:]; n += 1
s = edit(s, '"soil bags", size=6.5', '"soil bag, 1.0 long and 0.5 thick (cut)", size=6.5'); s = edit(s, "_ox + 0.405 * _kx, _oy + 0.29 * _kx", "_ox + 0.54 * _kx, _oy + 0.285 * _kx")
open("d802_section_gb.py", "w", encoding="utf-8").write(s)
# D-803
s = open("d803_section_ga.py", encoding="utf-8").read()
s = edit(s, '("Freeze-water panels hang between beams, 91 to a room. Before, they lay where the posts must go (E-504).", ["E-504"])', '("Freeze-water panels, 91 to a room, hang between beams. They are 100 mm deep on the Moon and 50 mm on Mars, with half the water (E-504, E-510).", ["E-504", "E-510"])')
s = edit(s, "0.13 off the liner and notched", "0.13 off the frames and notched")
s = edit(s, "Water panels, the floor's underside and the liner have a dull finish that gives off 85% or more of a black surface's heat. Worn down to 60% it fails on Mars before the soil (E-507).\", [\"E-507\"])", "Water panels, the floor's underside and the shell below it have a dull finish that gives off 85% or more of a black surface's heat (E-507). Liner panels sit only above the floor: pressed aluminium, 0.5 mm where people pass, 0.4 mm behind racks (E-512) [CL].\", [\"E-507\", \"E-512\"])")
s = edit(s, "it clears them by 0.20 (E-502) [CL].\", [\"E-502\", \"D-311\"])", "it clears them by 0.20 (E-502). Ducts are aluminium, 0.64 mm (E-512) [CL].\", [\"E-502\", \"D-311\", \"E-512\"])")
open("d803_section_gb.py", "w", encoding="utf-8").write(s)
# D-205
s = open("d205_section_fz.py", encoding="utf-8").read()
s = edit(s, "(E-489 to E-505)", "(E-489 to E-512)", 2); s = edit(s, 'json.load(open("../E505/results_E505.json"))["new_base_t"]["Moon"]', 'json.load(open("../E510/results_post_E512.json"))["base_t"]["Moon"]'); s = edit(s, 'json.load(open("../E505/results_E505.json"))["new_base_t"]["Mars"]', 'json.load(open("../E510/results_post_E512.json"))["base_t"]["Mars"]')
open("d205_section_gb.py", "w", encoding="utf-8").write(s); print("edits", n)
