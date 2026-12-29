"""Rev FW to Rev FX (E-489, E-490): safety feeders sized, nutrient and condensate tanks sized, commons condensate path, freeze hold at the tank's normal level, whole-base mass."""
DAY = "2026-12-29"; n = 0
src = open("draw_fw.py", encoding="utf-8").read()
def edit(s, a, b, count=1):
    global n
    assert s.count(a) == count, (a[:140], s.count(a)); n += 1; return s.replace(a, b)
def rep(a, b, count=1):
    global src; src = edit(src, a, b, count)
rep('REV = "FW"', 'REV = "FX"'); rep('E-488 AI checks; safety gate not yet passed (DR-25)', 'E-490 AI checks; safety gate not yet passed (DR-25)')
rep('the last review findings closed (E-486 to E-488)")', 'the last review findings closed (E-486 to E-488)"), ("FX", "' + DAY + '", "Safety feeders and nutrient tanks sized; commons condensate; whole-base mass (E-489, E-490)")')
H2 = "Commons fan coil condensate path and moisture duty (E-487)"; H3 = "Nutrient, condensate and recovered-nutrient tank and pump sizes (E-488)"; H4 = "Safety feeders E-EM, E-SYSA, E-SYSB and ride-through breakers: loads, sizes and trips (E-488)"
rep('R488 = json.load(open("../E488/results_E488.json"))', 'R488 = json.load(open("../E488/results_E488.json")); R489 = json.load(open("../E489/results_E489.json")); R490 = json.load(open("../E490/results_E490.json")); P490 = json.load(open("../E490/results_post_mars.json"))')
# D-300 note 8
rep('Nutrient and condensate tank and pump sizes: " + sh.hold_label("' + H3 + '", "OI-595") + ".', 'Nutrient and condensate tanks: D-301 (E-490).')
i = src.index('save(sh, "D-300_'); src = src[:i] + 'resolved_new(sh, "' + H3 + '", "(E-490): TK-NS-Gn 0.80 m3, TK-CD-Gn 0.12 m3, TK-RN-C1 0.19 m3; see D-301")\n' + src[i:]; n += 1
# D-210
rep('sh.hold(4.75, 3.28, "' + H4 + '", "OI-596", ha="left"); sh.t(3.4, 3.28, "safety feeder sizes", size=6, va="center", role="ref")', 'resolved_new(sh, "' + H4 + '", "(E-490): 15 and 20 A on 4 AWG, RT breakers 1,600 A; see D-205"); sh.t(3.4, 3.28, "safety feeder sizes: D-205 (E-490)", size=6, va="center", role="ref")')
# D-200 commons fan coil
rep('"Normal also: ML-C1, FN-C1-03"', '"Normal: ML-C1, FN-C1-03, FCU-C1"')
# D-610 IR-09
rep('about 16 kW at the cooking peak and 5 kW on average', 'about 17 kW at the cooking peak and 5 kW on average (E-490)')
# D-400: hold at the nutrient tank's normal level
rep('_h401m = [v["moon_h"] for v in _R401.values()]; _h401a = [v["mars_h"] for v in _R401.values()]', '_h401m = [x for g in ("G1", "G2", "G3", "G4") for x in P490[g]["moon_h"]]; _h401a = [x for g in ("G1", "G2", "G3", "G4") for x in P490[g]["mars_h"]]')
for a, b in (("d301_section_ew_fw.py", "d301_section_ew_fx.py"), ("d205_section_fw.py", "d205_section_fx.py"), ("d501_section_fw.py", "d501_section_fx.py")): rep(f'exec(open("{a}").read())', f'exec(open("{b}").read())')
rep('Habitat supplies W-SP-01 water, 231', 'Habitat supplies W-SP-01, 231'); rep('L/d of galley water (201 until HOLD 146 clears); states its biocide', 'L/d galley water (201 until HOLD 146 clears), 83 kg/d C1 condensate; states biocide')
# D-300: the commons condensate line, drawn into the wastewater sump
i = src.index('sh.offsheet(7.95, 7.4, "D-310", "CD-Gn-01"'); src = src[:i] + 'sh.offsheet(10.52, 6.86, "D-501", "CD-C1-01", direction="left", text="from FCU-C1"); sh.line("CD", [(9.9, 6.86), (9.2, 6.86), (9.2, 6.66)], "CD-C1-01", label_pos=(9.56, 6.7))\n' + src[i:]; n += 1
rep('save(sh, "D-210_Essential_buses_one_line", holdpos=(0.45, 2.15), holdw=[0.6, 4.4, 0.7], keypos=(6.0, 2.15)', 'save(sh, "D-210_Essential_buses_one_line", holdpos=(0.45, 2.15), holdw=[0.6, 4.1, 0.7], keypos=(6.05, 2.15)')
rep(' t in G1 / G2 / G3 / G4, DR-134) bring each room to 50 L/m2, so Moon insulation holds above 5 degC for ', ' t in G1 to G4) and the room tanks (D-301) give about 46 L/m2: the Moon holds above 5 degC for '); rep(' h and Mars 50 mm aerogel ', ' h, Mars with 50 mm aerogel ')
rep(' h (E-068, E-376, E-486; " + sh.hold_label("Thermal-mass water', ' h (E-486, E-490; " + sh.hold_label("Thermal-mass water'); rep("the sized shells alone are {f1(V['shell_kg_m3'][0])} to {f1(V['shell_kg_m3'][1])} kg/m3 (DR-40, E-121)", "the sized shells alone are 9.9 to 12.3 kg/m3 (DR-40, E-489)"); rep('exec(open("d801_section_fu.py").read())', 'exec(open("d801_section_fx.py").read())')
open("draw_fx.py", "w", encoding="utf-8").write(src)
def sec(a, b, *eds):
    s = open(a, encoding="utf-8").read()
    for x, y in eds: s = edit(s, x, y)
    open(b, "w", encoding="utf-8").write(s)
sec("d301_section_ew_fw.py", "d301_section_ew_fx.py", ('"fill held at most 85%"', '"0.80 m3 gross (E-490)"'), ('"overflow lip above it"', '"normal level about 265 L, 33%"'),
    ('sh.t(3.0, 6.25, ', 'sh.t(3.0, 6.1, "keeps 2 h of daytime use;", size=6, ha="center", role="ref", in_symbol=True); sh.t(3.0, 5.96, "room for all that drains back", size=6, ha="center", role="ref", in_symbol=True); sh.t(3.0, 6.25, '),
    ('("Reserve water", f"', '("TK-CD-Gn; TK-RN-C1; P-NS-Gn", "0.12 m3; 0.19 m3; 4.4 to 8.3 L/s by room (E-490)"),\n       ("Reserve water", f"'))
_x = open("d301_section_ew_fx.py", encoding="utf-8").read(); _x = edit(_x, "sh.table(11.0, yr - 0.45,", "sh.table(11.0, yr - 0.39,", 3); _x = edit(_x, "src_rows=[_s] * 6 + [_s7] * 5 + [_s] * (len(_sp) - 11)", "src_rows=[_s] * 5 + [['E-490']] + [_s] + [_s7] * 5 + [_s] * (len(_sp) - 12)"); open("d301_section_ew_fx.py", "w", encoding="utf-8").write(_x)
_f = 'rows5 = [(k, f"{v[\'kW\']:g}", f"{v[\'A\']:g}", str(v["breaker"]), v["wire"], f"{v.get(\'drop_pct\', 0):.2f}" if "drop_pct" in v else "") for k, v in R490["feeders"].items()]\n'
sec("d205_section_fw.py", "d205_section_fx.py", ('save(sh, "D-205_Feeder_and_breaker_schedule"', _f + 'sh.table(10.75, 9.8, ["Safety feeders (E-490; board loads HOLD 22)", "kW", "A", "Breaker (A)", "Conductor", "Drop (%)"], [(r[0].replace("CB-ESB-17 feed (E-SYSA-02, E-SYSB-02)", "E-SYSA-02, E-SYSB-02 (CB-ESB-17)"),) + r[1:] for r in rows5], [2.45, 0.45, 0.5, 0.7, 1.15, 0.6], src_rows=[["E-490"]] * len(rows5), size=6.0, rowh=0.158, title=None)\nsave(sh, "D-205_Feeder_and_breaker_schedule"'),
    ('("Total now, Moon", f"{E349[\'moon_total_t\']:.1f}"), ("Total now, Mars, with radiator cleaning (E-175)", f"{E349[\'mars_total_t\']:.1f}")]', '("Sum of these lines, Moon / Mars", f"{E349[\'moon_total_t\']:.1f} / {E349[\'mars_total_t\']:.1f}"), ("Whole base, all weighed lines, Moon (E-489)", "{:.0f} to {:.0f}".format(*R489["totals"]["moon"]["total_t"])), ("Whole base, all weighed lines, Mars (E-489)", "{:.0f} to {:.0f}".format(*R489["totals"]["mars"]["total_t"]))]'),
    ('the other ESM lines are still the earlier plan (OI-270).', 'the other ESM lines are still the earlier plan; the whole-base lines add what had been left out; gear not weighed up yet is not in them (E-489, OI-599).'),
    ('["E-173", "E-349"], ["E-173", "E-175", "E-349"]]', '["E-173", "E-175", "E-349"], ["E-489"], ["E-489"]]'))
s = open("d501_section_fw.py", encoding="utf-8").read(); i = s.index('sh.hold(5.5, 1.78, "' + H2); j = s.index(';', i); k = s.index('sh.t(6.0, 1.78,', j); m = s.index('\n', k)
s = s[:i] + 'resolved_new(sh, "' + H2 + '", "(E-490): to TK-WW-C1 through an air gap; coil 17.1 kW"); sh.t(5.5, 1.78, "to TK-WW-C1 through an air gap (D-300), at most 10 kg/h; not to the crops (E-490)", size=6, va="center", role="ref", src=["E-490"])' + s[m:]
s = edit(s, '"16 kW at the cooking peak"', '"17 kW at the cooking peak"'); open("d501_section_fx.py", "w", encoding="utf-8").write(s); n += 1
sec("d801_section_fu.py", "d801_section_fx.py", ('"tanks 80 to 85% full (560 to 595 L)"', '"reserve tank 560 to 595 L, nutrient tanks about 265 L"'))
print("edits", n)
