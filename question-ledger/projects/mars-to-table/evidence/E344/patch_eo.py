"""E-344: build draw_eo.py and d205_section_eo.py from Rev EN by exact, counted replacements."""
import os, shutil
os.chdir("/home/claude/m2t_research/E071")
shutil.copy("draw_en.py", "draw_eo.py"); shutil.copy("d205_section_en.py", "d205_section_eo.py")
def rep(fn, old, new, count=1):
    s = open(fn).read(); n = s.count(old); assert n == count, (fn, old[:70], n); open(fn, "w").write(s.replace(old, new))
F = "draw_eo.py"
rep(F, 'REV = "EN"', 'REV = "EO"')
rep(F, '("EN", "2026-12-09", "MDP-01 re-totalled with the E-177 commons feeder; main cable rerun (E-342, OI-439)")',
       '("EN", "2026-12-09", "MDP-01 re-totalled with the E-177 commons feeder; main cable rerun (E-342, OI-439)"), ("EO", "2026-12-09", "Panel converters, diode ORs and G1, G2 heater feeders on the bigger crop plan (E-344)")')
rep(F, 'exec(open("d205_section_en.py").read())', 'exec(open("d205_section_eo.py").read())')
rep(F, "feeders and main bus on D-205 now re-sized (E-340), with the G1 and G2 heater feeders (DR-69), panel converters, ride-through units and mass roll-up (D-205, D-210) still HOLD 155",
       "feeders, main bus, panel converters, diode ORs and the G1 and G2 heater feeders on D-205 now re-sized (E-340, E-344), with the ride-through units and mass roll-up (D-205, D-210) still HOLD 155")
D = "d205_section_eo.py"
rep(D, 'R151 = json.load(open("../E342/asdrawn_C_P10_E342.json")); C151 = R151["options"]["C_as_drawn"]; I151 = json.load(open("../E342/e151_inputs_P10_E342.json"))',
       'R151 = json.load(open("../E344/asdrawn_C_P10_E344.json")); C151 = R151["options"]["C_as_drawn"]; I151 = json.load(open("../E344/e151_inputs_P10_E344.json"))   # E-344: G1, G2 essential feeders at the E-180 freeze case')
rep(D, 'D69 = json.load(open("../E180/results_DR69.json"));',
       'D69 = json.load(open("../E180/results_DR69.json")); _R344 = json.load(open("../E344/dr69_rebuild_E344.json")); D69 = dict(D69, rows=_R344["rows_P10"], feeders=_R344["feeders_P10"]);   ')   # E-344: rows and feeders on the bigger plan; masses stay DR-69 (HOLD 155)
rep(D, '("Loads are on the bigger crop plan (DR-87, E-340). The G1 and G2 essential feeders keep their DR-69 heater ratings, which are above their bigger-plan non-lighting loads, until E-180 is rerun.", ["E-340", "DR-69"]),',
       '("Loads are on the bigger crop plan (DR-87, E-340). The G1 and G2 essential feeders and section converters carry the E-180 freeze case on the bigger plan (E-344, DR-69).", ["E-340", "E-344", "DR-69"]),')
rep(D, 'src_rows=[s179] * 5, size=6.0, rowh=0.158, title="Panel converters, one per section (DR-68, DR-69)")',
       'src_rows=[s179 + ["E-344"]] * 5, size=6.0, rowh=0.158, title="Panel converters, one per section (DR-68, DR-69, E-344)")')
print("patched")
