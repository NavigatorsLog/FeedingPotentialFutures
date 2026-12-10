"""E-370: build draw_ev.py from Rev EU by exact, counted replacements (DR-117: harvest sheets on the bigger crop plan; HOLD 156 resolved)."""
import os, shutil
os.chdir("/home/claude/m2t_research/E071")
shutil.copy("draw_eu.py", "draw_ev.py")
def rep(fn, old, new, count=1):
    s = open(fn).read(); n = s.count(old); assert n == count, (fn, old[:70], n); open(fn, "w").write(s.replace(old, new))
F = "draw_ev.py"
rep(F, 'REV = "EU"', 'REV = "EV"')
rep(F, '("EU", "2026-12-10", "Emergency loop TCS-EM on the bigger crop plan (E-368, DR-116)")',
       '("EU", "2026-12-10", "Emergency loop TCS-EM on the bigger crop plan (E-368, DR-116)"), ("EV", "2026-12-10", "Harvest sheets on the bigger crop plan; HOLD 156 resolved (E-369, E-370, DR-117)")')
# every harvest read goes to the bigger-plan runs (E-369 sandbox; E-143 with its two inputs corrected, E-370)
rep(F, '"../E132/results_E132.json"', '"../E369/sb_P10/E132/results_E132.json"', 2)
rep(F, '"../E132/results_E132_A1.json"', '"../E369/sb_P10/E132/results_E132_A1.json"')
rep(F, '"../E141/results_E141.json"', '"../E369/sb_P10/E141/results_E141.json"')
rep(F, '"../E143/variants_E143.json"', '"../E370/sb_fix/E143/variants_E143.json"')
rep(F, '"../E143/harvest_model_v3.json"', '"../E370/harvest_model_v4.json"')
# D-410 is no longer on the earlier plan
rep(F, '"D-410": _H156, ', '')
rep(F, "harvest cells (D-410) HOLD 156;", "harvest cells (D-410 to D-414) now re-sized, HOLD 156 resolved (E-369, E-370, DR-117);")
rep(F, 'resolved_hold(sh, "Tier block schedule and elevator duty", "OI-234", "(E-141); block table on D-410")',
       'resolved_hold(sh, "Tier block schedule and elevator duty", "OI-234", "(E-141); block table on D-410"); resolved_new(sh, _H156, "(E-369, E-370, DR-117): bigger crop plan, see D-410 to D-414")')
# sources and titles on the D-410 tables
rep(F, 'src_rows=[s132] * 4, size=6.2, rowh=0.17, title="Workload per room (screen E-132)")', 'src_rows=[["E-132", "E-369"]] * 4, size=6.2, rowh=0.17, title="Workload per room (screen E-132; bigger crop plan, E-369)")')
rep(F, 'src_rows=[["E-141"]] * 4, size=6, rowh=0.15, title="Upper tier blocks and tray elevators (E-141)")', 'src_rows=[["E-141", "E-369"]] * 4, size=6, rowh=0.15, title="Upper tier blocks and tray elevators (E-141, E-369)")')
rep(F, 'src_rows=[["E-143"]] * 3 + [s132], size=6.2, rowh=0.17, title="Variants against hand work (catalog masses, E-143)")', 'src_rows=[["E-143", "E-370"]] * 3 + [["E-132", "E-369"]], size=6.2, rowh=0.17, title="Variants against hand work (catalog masses, E-143; bigger crop plan, E-370)")')
print("patched")
