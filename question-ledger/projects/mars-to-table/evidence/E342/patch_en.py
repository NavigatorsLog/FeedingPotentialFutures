"""E-342: build draw_en.py and d205_section_en.py from Rev EM by exact, counted replacements."""
import os, shutil
os.chdir("/home/claude/m2t_research/E071")
shutil.copy("draw_em.py", "draw_en.py"); shutil.copy("d205_section_em.py", "d205_section_en.py")
def rep(fn, old, new, count=1):
    s = open(fn).read(); n = s.count(old); assert n == count, (fn, old[:70], n); open(fn, "w").write(s.replace(old, new))
F = "draw_en.py"
rep(F, 'REV = "EM"', 'REV = "EN"')
rep(F, '("EM", "2026-12-08", "Power chain on the bigger crop plan: module table, peaks, load schedule, feeders; HOLD 151 resolved (E-340)")',
       '("EM", "2026-12-08", "Power chain on the bigger crop plan: module table, peaks, load schedule, feeders; HOLD 151 resolved (E-340)"), ("EN", "2026-12-09", "MDP-01 re-totalled with the E-177 commons feeder; main cable rerun (E-342, OI-439)")')
rep(F, 'exec(open("d205_section_em.py").read())', 'exec(open("d205_section_en.py").read())')
D = "d205_section_en.py"
rep(D, 'R151 = json.load(open("../E340/asdrawn_C_P10.json")); C151 = R151["options"]["C_as_drawn"]; I151 = json.load(open("../E340/e151_inputs_P10.json"))   # E-340: bigger crop plan',
       'R151 = json.load(open("../E342/asdrawn_C_P10_E342.json")); C151 = R151["options"]["C_as_drawn"]; I151 = json.load(open("../E342/e151_inputs_P10_E342.json"))   # E-340 bigger crop plan; E-342 main load re-totalled')
rep(D, 'M = F150["MDP01"]; wp = C151["R1"]["worst_path"]', 'M = json.load(open("../E342/results_E342_v2.json"))["P10"]["retotal"]; wp = C151["R1"]["worst_path"]   # E-342 (OI-439): E-150 total with the E-177 commons feeder')
rep(D, '[3.6, 1.2], src_rows=[s150, s150, s150, s151, s151, s151, s151], size=6.0, rowh=0.158, title="Buses and totals")',
       '[3.6, 1.2], src_rows=[s150 + ["E-177", "E-342"]] * 3 + [s151, s151, s151, s151], size=6.0, rowh=0.158, title="Buses and totals (MDP-01 with the E-177 commons feeder, E-342)")')
print("patched")
rep(F, 'REV, MH, date="2026-12-08")', 'REV, MH, date="2026-12-09")')
print("patched date")
