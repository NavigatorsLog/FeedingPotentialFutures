"""Rev GL to Rev GM (E-541): fire water worked out: new sheet D-621; D-513, D-514, D-620, D-805, D-804, D-400 follow it."""
DAY = "2026-12-31"; n = 0; src = open("draw_gl.py", encoding="utf-8").read()
def edit(s, a, b, count=1):
    global n
    assert s.count(a) == count, (a[:140], s.count(a)); n += 1; return s.replace(a, b)
def rep(a, b, count=1):
    global src; src = edit(src, a, b, count)
def sec(old, new, *e):
    s = open(old, encoding="utf-8").read()
    for x, y in e: s = edit(s, x, y, s.count(x) or 1)
    open(new, "w", encoding="utf-8").write(s); rep(f'exec(open("{old}").read())', f'exec(open("{new}").read())')
rep('REV = "GL"', 'REV = "GM"'); rep('s.checked = "E-540 AI checks;', 's.checked = "E-541 AI checks;')
i = src.index('("GL", "2026-12-30", "'); j = src.index('")', i) + 2; n += 1; src = src[:j] + f', ("GM", "{DAY}", "Fire water worked out: high pressure, two sets under G1 and G4, pipes, 159 nozzles (E-541); new sheet D-621")' + src[j:]
rep('("D-620", "Fire, pressure and explosion protection")', '("D-620", "Fire, pressure and explosion protection"), ("D-621", "Fire water: sets, pipes and nozzles")')
OLD = "Fire water: rate, time, place of the second set and a fire engineer's review (E-538)"; NEW = "Fire water: fire test in our air, nozzles, minutes, heat at the nozzles, fire review (E-541)"
rep('NEWH["Fire water: rate, time, place of the second set and a fire engineer\'s review (E-538)"] = (198, "OI-632")', 'NEWH["' + NEW + '"] = (198, "OI-632")')
rep('REV, MH, date="2026-12-30")', 'REV, MH, date="2026-12-31")')
# D-620
rep('"from TK-WM-1 and TK-WM-2 (D-514), two check valves", size=6, ha="left", role="ref", src=["E-538"]', '"from TK-WM-1 and TK-WM-2 (D-621), two check valves", size=6, ha="left", role="ref", src=["E-541"]')
rep('"and TK-WM-2, D-514", size=6, ha="left", va="bottom", role="ref", src=["E-538"]', '"and TK-WM-2, D-621", size=6, ha="left", va="bottom", role="ref", src=["E-541"]')
rep('Two shared sets of stored-pressure bottles feed them (D-514). Heat-released', 'Two shared sets of bottles, water driven by pressed air, feed them (D-621). Heat-released'); 
# D-400
rep('sh.t(CX + 0.1, fy - 0.43, "TK-CD-Gn, pumps", size=6, role="ref")', 'sh.t(CX + 0.1, fy - 0.43, "TK-CD-Gn, pumps; TK-WM", size=6, role="ref"); sh.t(CX + 0.1, fy - 0.56, "in G1 and G4 (D-621)", size=6, role="ref")')
# D-513: no bottles in the cellar
sec("d513_section_gl.py", "d513_section_gm.py", ('_bx(_o2, [1.25, 1.75, -4.4, -1.6], "#d7e6f2", 0.8, z=5); _lb(_o2, [1.25, 1.75, -4.4, -1.6], "mist bottles\\nTK-WM-1")', 'pass'), ('("Mist water", "D-514")', '("Mist water", "D-621")'),
    ("The mist water is half of a shared supply for the whole base (D-514).\", [\"E-538\"]", "The mist water comes from two sets under G1 and G4 (D-621).\", [\"E-538\", \"E-541\"]"))
# D-514: section 5 keeps the reason for two shared sets and points to D-621
s = open("d514_section_gl.py", encoding="utf-8").read()
s = edit(s, '"TK-WM-1\\ncellar"', '"TK-WM-1\\nunder G1"'); s = edit(s, '"TK-WM-2\\nfar end"', '"TK-WM-2\\nunder G4"'); s = edit(s, 'sh.t(9.05, 6.12, "5  Fire water for the whole base: two shared sets"', 'sh.t(9.05, 6.12, "5  Fire water for the whole base: two shared sets, drawn on D-621"')
a = s.index('_sp = [("One growth room", "growth room")'); b = s.index('notes(sh, 13.65, 4.62,')
s = s[:a] + '''_q41 = json.load(open("../E541/results_E541_A4.json")); _l41 = lambda n: f"{20 * _q41['spaces'][n]['L_min_each']:.0f}"
_y = sh.table(9.05, 4.57, ["Two nozzles for 10 minutes", "Water (L)"], [("One growth room", _l41("growth room, between the racks")), ("Commons floor", _l41("commons floor")), ("Cellar", _l41("cellar")), ("One piece of the corridor", _l41("corridor piece")), ("One set holds", str(_q41["R3"]["set_L"])), ("Two sets, pipes and nozzles (t)", f"{_q41['total_t'][0]:.1f} to {_q41['total_t'][1]:.1f}"), ("A bottle in every space, E-538 (t)", f"{_m0['A']['t']:.1f} to {_m1['A']['t']:.1f}")], [2.75, 1.0], src_rows=[["E-541"]] * 6 + [_e8], size=6.2, rowh=0.17, title="How much water")
''' + s[b:]
s = edit(s, '("0.9 to 5 L a m2 a minute, both tested in ordinary air. Nobody has tested our air.", _e8)', '("E-538 chose two shared sets by weight, but reckoned with low pressure. Its drops would be too coarse (E-541), so bottles and pipes became heavier.", ["E-538", "E-541"])')
s = edit(s, OLD, NEW); n += 1
open("d514_section_gm.py", "w", encoding="utf-8").write(s); rep('exec(open("d514_section_gl.py").read())', 'exec(open("d514_section_gm.py").read())\nexec(open("d621_section_gm.py").read())')
# D-805
import re
f5 = re.search(r'exec\(open\("(d805_section_g.\.py)"\)', src)[1]; f4 = re.search(r'exec\(open\("(d804_section_g.\.py)"\)', src)[1]
sec(f5, "d805_section_gm.py", ("""("PI-14", "Fire mist", f"{_tb}, {_wl9('PI-14')}\"""", """("PI-14", "Fire mist (E-541)", f"{_tb}, 1.24 to 1.65\""""), ('("TK-11", "Mist bottles (maker)", "stored pressure", "316L valve")', '("TK-11", "Mist bottles: water 100, air 300 bar", "steel, or liner and wrap", "316L valve")'), ("Many lengths and all gas pressures are planning values (E-529) [CL].\", _g9)", "Many lengths and all gas pressures are planning values (E-529) [CL]. Fire mist pipes grew by 0.26 t since (E-541).\", _g9 + [\"E-541\"])"))
s = open("d805_section_gm.py", encoding="utf-8").read()
print("805 register mentions", re.findall(r"register v1\.\d+", s), re.findall(r"\.\./E5\d+/register_total\.json", s))
s4 = open(f4, encoding="utf-8").read(); print("804", re.findall(r'\("Rail in all \(m\), brackets"[^)]*\)', s4))
f2_ = re.search(r'exec\(open\("(d205_section_g.\.py)"\)', src)[1]; s2 = open(f2_, encoding="utf-8").read(); s2 = edit(s2, "register v1.17", "register v1.18", 2); s2 = edit(s2, "../E539/register_total.json", "../E541/register_total.json", 2); open("d205_section_gm.py", "w", encoding="utf-8").write(s2); rep(f'exec(open("{f2_}").read())', 'exec(open("d205_section_gm.py").read())')
s4 = edit(s4, re.search(r'\("Rail in all \(m\), brackets"[^)]*\)', s4)[0], '("Rail in all (m), brackets", "", "24.0, 38")'); open("d804_section_gm.py", "w", encoding="utf-8").write(s4); rep(f'exec(open("{f4}").read())', 'exec(open("d804_section_gm.py").read())')
open("draw_gm.py", "w", encoding="utf-8").write(src); print(n, "edits")
