"""Rev GD to Rev GE (E-526, E-527): pipe routes D-303, handrails D-804, the bigger waste unit, tank levels by room, the sowing rule."""
DAY = "2026-12-30"; n = 0; src = open("draw_gd.py", encoding="utf-8").read()
def edit(s, a, b, count=1):
    global n
    assert s.count(a) == count, (a[:140], s.count(a)); n += 1; return s.replace(a, b)
def rep(a, b, count=1):
    global src; src = edit(src, a, b, count)
def sec(old, new, *e):
    s = open(old, encoding="utf-8").read()
    for a, b in e: s = edit(s, a, b)
    open(new, "w", encoding="utf-8").write(s); rep(f'exec(open("{old}").read())', f'exec(open("{new}").read())')
rep('REV = "GD"', 'REV = "GE"'); rep('date="2026-12-29"); s.checked = "E-523 AI checks;', 'date="2026-12-30"); s.checked = "E-527 AI checks;')
i = src.index('("GD", "2026-12-29", "'); j = src.index('")', i) + 2; n += 1; src = src[:j] + f', ("GE", "{DAY}", "Pipe routes D-303, handrails D-804 (E-527); waste unit sized for more straw (E-526)")' + src[j:]
rep('("D-302", "Nutrient dosing and residue transfer"),', '("D-302", "Nutrient dosing and residue transfer"), ("D-303", "Plant food pipe routes in a growth room"),'); rep('("D-803", "Floor structure and air ducts")]', '("D-803", "Floor structure and air ducts"), ("D-804", "Handrails and grips")]')
rep('exec(open("d302_section_fm_fv.py").read())', 'exec(open("d302_section_fm_fv.py").read())\nexec(open("d303_section_ge.py").read())'); rep('exec(open("d803_section_gd.py").read())', 'exec(open("d803_section_gd.py").read())\nexec(open("d804_section_ge.py").read())')
a = 'NEWH["Hooked upper rows: pull, jam, release and drip test (E-523)"] = (190, "OI-616")'; rep(a, a + '; NEWH["Plant food pipes: tube material and joints, gutter clogging, low-gravity drain test (E-527)"] = (191, "OI-618"); NEWH["Rails and grips: brackets on the shell frames, load test, holds in the rooms (E-527)"] = (192, "OI-617")')
# ---- D-301: the level by room
import re
s = open("d301_section_gd.py", encoding="utf-8").read(); m = re.search(r'"normal level about 265 L, 33[^"]*"', s); assert m
sec("d301_section_gd.py", "d301_section_ge.py", (m[0], '"level 265 L, G2 225, G3 228 (E-527)"'))
# ---- D-501: a second column for more straw (E-526, DR-213)
s = open("d501_section_fx.py", encoding="utf-8").read(); i = s.index('y = sh.table(0.45, 9.75, ["Item", "Value", "Source"], _rows'); j = s.index('\n', i); n += 1
s = s[:i] + '''_m26 = json.load(open("../E526/posthoc2_E526.json"))["mixed"]["8.8"]; _big = {0: "10.5 kg/d: 8.8 to BR-C1, 1.7 dry to TOX-C1", 4: "about 42 L", 7: f"{_m26['dryer']:.1f} kg/d water", 8: f"heat {_m26['burner_kW']:.1f} kW", 9: f"about {_m26['air_m3_h']:.1f} m3/h", 10: "70 m3/h", 12: "relief 2.1 m3/h", 14: f"half of the nitrogen in the waste ({100 * _m26['N_back']:.0f}%)"}
y = sh.table(0.45, 9.75, ["Item", "Planned growth", "Sized for, if wheat makes more straw (E-526)", "Source"], [(r[0], r[1], _big.get(k, ""), r[2]) for k, r in enumerate(_rows)], [3.0, 4.0, 3.2, 0.7], src_rows=[["E-485", "E-526"]] + [_s3 + ["E-526"]] + [_s4 + ["E-526"]] * 13, size=6.2, rowh=0.175, title="Residue loop flows (anaerobic route)")''' + s[j:]
a1 = 'vessel design pressure, nitrification rate.", _s34)]'; s2 = edit(s, a1, a1[:-1] + ', ("Measured wheat stands grow 1.4 to 2.3 times the plant we plan. Fan, relief valve, scrubber and burner are sized for 10.5 kg/d (DR-213). Straw is burned only in the ten brightest hours, so that the oxygen balance holds (E-526).", ["E-526", "DR-213"])]'); open("d501_section_ge.py", "w", encoding="utf-8").write(s2); rep('exec(open("d501_section_fx.py").read())', 'exec(open("d501_section_ge.py").read())')
# ---- D-500
rep('at 60 m3/h back in', 'at 70 m3/h back in')
# ---- D-801: levels and the sowing rule
s = open("d801_section_gd.py", encoding="utf-8").read(); i = s.index('Robots must do every step before anyone lands'); a0 = s.rindex('(', 0, i); e0 = s.index('])', i) + 1; blk = s[a0:e0 + 1]
sec("d801_section_gd.py", "d801_section_ge.py", ('to 595 L, nutrient tanks about 265 L"', 'to 595 L, nutrient tanks 225 to 265 L"'), (blk, blk + ''', ("First crops: sow wheat every 10 days, not every 7. In week 5 read how much CO2 it takes up and stop sowing at the area the grain needs; weigh the first harvest. Otherwise the CO2 store can run dry (E-526, DR-213).", ["E-526", "DR-213"])'''))
open("draw_ge.py", "w", encoding="utf-8").write(src); print("edits", n)
