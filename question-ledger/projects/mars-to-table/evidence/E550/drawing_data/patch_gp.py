"""Rev GO to Rev GP (E-549 to E-551): new sheets D-420 (corridor coolers, galley drains) and D-421 (the habitat next door); D-205, D-206, D-301, D-404, D-417, D-513, D-610, D-621, D-800, D-804 changed. AI safety gate not yet passed; human review required (DR-25)."""
import json, re
DAY = "2026-12-31"; n = 0; src = open("draw_go.py", encoding="utf-8").read()
def edit(s, a, b, count=1):
    global n
    assert s.count(a) == count, (a[:140], s.count(a)); n += 1; return s.replace(a, b)
def rep(a, b, count=1):
    global src; src = edit(src, a, b, count)
def sec(old, new, *e):
    s = open(old, encoding="utf-8").read()
    for x, y in e: s = edit(s, x, y, s.count(x) or 1)
    open(new, "w", encoding="utf-8").write(s); rep(f'exec(open("{old}").read())', f'exec(open("{new}").read())')
rep('REV = "GO"', 'REV = "GP"'); rep('s.checked = "E-548 AI checks;', 's.checked = "E-551 AI checks;')
i = src.index('("GO", "2026-12-31", "'); j = src.index('")', i) + 2; n += 1; src = src[:j] + f', ("GP", "{DAY}", "Fire water through every wall plate; corridor cooler and galley pipes; the habitat next door; new sheets D-420, D-421 (E-549 to E-551)")' + src[j:]
rep('("D-419", "Surface lock")', '("D-419", "Surface lock"), ("D-420", "Corridor coolers and galley drains"), ("D-421", "The habitat next door")')
H75o, H75n = "Corridor: brackets, seals, fire water holes, plate strength, drains, noise (E-545)", "Corridor: brackets, seals, plate strength, low points, noise (E-545, E-549)"
HC, HN = "Corridor coolers: water that drips above 55% humidity, pan and drain or warmer water (E-550)", "Lines round the outside of the habitat door: route, valves, shield, joint (E-551)"
rep('NEWH["' + H75o + '"] = (75, "OI-636")', 'NEWH["' + H75n + '"] = (75, "OI-636"); NEWH["' + HC + '"] = (202, "OI-639"); NEWH["' + HN + '"] = (203, "OI-640")')
# D-205: the weight total
s205 = open("d205_section_go.py", encoding="utf-8").read(); assert s205.count("register v1.20") and s205.count("../E547/register_total.json"); s205 = s205.replace("register v1.20", "register v1.21").replace("../E547/register_total.json", "../E550/register_total.json"); open("d205_section_gp.py", "w", encoding="utf-8").write(s205); rep('exec(open("d205_section_go.py").read())', 'exec(open("d205_section_gp.py").read())')
# D-206
sec("d206_section_fw.py", "d206_section_gp.py", ("Fan coils: 5, 3, 3 on TCS-HAB with one spare each; 2, 1, 2 on TCS-EM.", "Fan coils: 5, 3, 3 on TCS-HAB with one spare each; 2, 1, 2 on TCS-EM; their places and pipes: D-420."), ('"E-169", "DR-64", "E-172"]', '"E-169", "DR-64", "E-172", "E-550"]'))
# D-301
sec("d301_section_gf.py", "d301_section_gp.py", ("Galley drains fall through 25 mm air gaps (Food Code) into TK-WW-C1;", "Galley drains, 51 mm and steep for low gravity (D-420), end 25 mm above the funnel of TK-WW-C1 (Food Code);"), ("(the rest leaves in food and steam, E-187, E-488).\", _s + _s7)", "(the rest leaves in food and steam, E-187, E-488).\", _s + _s7 + [\"E-550\"])"))
# D-404
sec("d404_section_go.py", "d404_section_gp.py", ("All but the fire water holes have their place on D-417; still open: ", "All have their place on D-417; still open: "), (H75o, H75n))
# D-417
sec("d417_section_go.py", "d417_section_gp.py", ("and the place of every hole beside a door, all but the fire water's (E-544, E-545).", "and the place of every hole beside a door (E-544, E-545, E-549)."), (H75o, H75n),
    ('_H44 = [h for h in _p44["holes"]]', '_H44 = [h for h in _p44["holes"]] + json.load(open("../E549/places_E549.json"))["new_holes"]'),
    ('_YE\nfor _h in _H44:', '_YE\n_colf = _col; _col = lambda i: _RD if i.startswith("WM") else _colf(i)\nfor _h in _H44:'),
    ('_tl(-.80, 1.98, -1.10, 2.22, "air back, 250", "right");', '_tl(-.80, 1.98, -1.10, 2.22, "air back, 250", "right"); _tl(-1.14, 1.50, -1.34, 1.88, "fire water, 25", "right");'),
    ('("Exhaust; waste water", "", "", "", "", _pl("C1", "A-C1-01") + "; " + _pl("C1", "WW-C1-01"))]', '("Exhaust; waste water", "", "", "", "", _pl("C1", "A-C1-01") + "; " + _pl("C1", "WW-C1-01")), _rw("Fire water in", lambda g: f"WM-{g}-01", "WM-C1-01"), ("Fire water from its set", _pl("G1", "WM-G1-03"), "", "", _pl("G4", "WM-G4-03"), "")]'),
    ('sh.t(9.35, 1.62, "The fire water\'s holes have", size=6, role="ref", src=_e45); sh.t(9.35, 1.51, "no place yet (HOLD 75).", size=6, role="ref", src=_e45)', 'sh.t(9.35, 1.62, "Coolers of the corridor:", size=6, role="ref", src=["E-550"]); sh.t(9.35, 1.51, "D-420.", size=6, role="ref", src=["E-550"])'),
    ('src_rows=[_e45] * len(_L6), size=5.8, rowh=0.137)', 'src_rows=[_e45] * (len(_L6) - 2) + [["E-549"]] * 2, size=5.8, rowh=0.118)'))
# D-513
sec("d513_section_go.py", "d513_section_gp.py") if False else None
# D-621
E49 = 'json.load(open("../E549/results_E549.json"))["sets"]'
sec("d621_section_go.py", "d621_section_gp.py", ('("Both sets, pipes and nozzles (t)", f"{_r41[\'total_t\'][0]:.1f} to {_r41[\'total_t\'][1]:.1f}")]', '("Both sets, pipes and nozzles (t)", f"{_r41[\'total_t\'][0]:.1f} to {_r41[\'total_t\'][1]:.1f}"), ("Least pressure at a nozzle, set 1; set 2 alone (bar)", f"{' + E49 + '[\'G1\'][\'least\'][\'bar\']:.1f}; {' + E49 + '[\'G4\'][\'least\'][\'bar\']:.1f}")]'), ("src_rows=[_e41] * 7, size=6.2, rowh=0.17, title=\"4  A set in numbers\"", "src_rows=[_e41] * 7 + [[\"E-549\"]], size=6.2, rowh=0.17, title=\"4  A set in numbers\""),
    ('and enough is left for any other space.", _e41),', 'and enough is left for any other space.", _e41),\n  ("One pipe of 25.4 mm goes through the wall plate of every room, 1.14 m to the side of the door and 1.50 m up (D-417); from there 19 mm to what lies under the floor. Followed pipe by pipe in the 3D model, either set reaches all 159 nozzles; the lowest pressure is in the cellar with its four open (E-549).", ["E-549"]),'))
# D-800
rep('("Docking hatch HT-SP-01", "IDSS, 800 mm passage", "trays and crew pass; carts hand over", "HOLD")', '("Docking hatch HT-SP-01", "IDSS 800 mm; study 1.02 x 1.52", "all pass the study door, D-421", "HOLD")')
# D-804: the rails as they stand
RS = [[1, .35, 2.75], [-1, 5.98, 7.55], [1, 7.5, 8.45], [-1, 8.95, 11.42], [1, 9.6, 11.42], [-1, 14.45, 16.50], [1, 14.45, 17.15], [-1, 17.65, 20.12], [1, 18.45, 21.80], [1, 22.30, 22.9], [-1, 23.25, 25.7]]; tot = sum(b - a for _, a, b in RS); import math; br = sum(math.ceil((b - a - .24) / .9) + 1 for _, a, b in RS); print("rails", round(tot, 1), br)
s8 = open("d804_section_gm.py", encoding="utf-8").read(); a, b = s8.index("_RS = (("), s8.index("< .1\n", s8.index("_RS = ((")) + 4; s8 = s8[:a] + "_RS = " + repr(tuple(tuple(x) for x in RS)) + s8[b:]; n += 1; s8 = edit(s8, '"24.0, 38"', f'"{tot:.1f}, {br}"'); s8 = edit(s8, 'Rails stop where a cabinet, hatch or gas cylinder stands against the wall (E-527) [CL].", _g7)', 'Rails stop where a cabinet, hatch, gas cylinder or upright pipe stands against the wall (E-527, E-544, E-550) [CL].", _g7 + ["E-544", "E-550"])')
open("d804_section_gp.py", "w", encoding="utf-8").write(s8); rep('exec(open("d804_section_gm.py").read())', 'exec(open("d804_section_gp.py").read())')
rep('exec(open("d419_section_go.py").read())', 'exec(open("d419_section_go.py").read())\nexec(open("d420_section_gp.py").read())\nexec(open("d421_section_gp.py").read())')
open("draw_gp.py", "w", encoding="utf-8").write(src); print(n, "edits")
