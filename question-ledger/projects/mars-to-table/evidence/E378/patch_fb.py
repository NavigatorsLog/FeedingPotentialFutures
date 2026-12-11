"""E-378: build draw_fb.py from Rev FA by exact, counted replacements (escape-set ratios on the current room's longest route; OI-517 closed)."""
import os, shutil
os.chdir("/home/claude/m2t_research/E071")
shutil.copy("draw_fa.py", "draw_fb.py")
def rep(fn, old, new, count=1):
    s = open(fn).read(); n = s.count(old); assert n == count, (fn, old[:70], n); open(fn, "w").write(s.replace(old, new))
F = "draw_fb.py"
rep(F, 'REV = "FA"', 'REV = "FB"')
rep(F, '("FA", "2026-12-10", "Egress, refuge and freeze figures on the current room (E-376)")',
       '("FA", "2026-12-10", "Egress, refuge and freeze figures on the current room (E-376)"), ("FB", "2026-12-10", "Escape-set ratios on the current room\'s longest route (E-378)")')
rep(F, 'sh = S("D-610");', '_E73N = json.load(open("../E378/new/E073/e073_escape_gas_out.json"))["options"]["36% O2 60 min"]["cases"]; _E71N = json.load(open("../E378/new/sb/E071/e071_safety_out.json"))["escape"]   # E-378: route 23.7 min (current room)\nsh = S("D-610");')
rep(F, '("Gas is used at cabin pressure, so a 60 min set (rated at 40 L/min near sea level) lasts about 53.8 min (case A) and 45.9 min (case B) at 80 L/min: 2.24 and 1.91 times the longest route with no cylinder swap. The spine caches CYL-SP are extra margin.", ["E-073"]),',
       '("Gas is used at cabin pressure, so a 60 min set (rated at 40 L/min near sea level) lasts about " + f"{_E73N[\'A\'][\'duration_min\']:.1f}" + " min (case A) and " + f"{_E73N[\'B\'][\'duration_min\']:.1f}" + " min (case B) at 80 L/min: " + f"{_E73N[\'A\'][\'margin\']:.2f}" + " and " + f"{_E73N[\'B\'][\'margin\']:.2f}" + " times the longest route with no cylinder swap. The spine caches CYL-SP are extra margin.", ["E-073", "E-378"]),')
rep(F, "each has a 90 min filtering escape respirator for smoke (3.75 times the longest route); for oxygen-poor air, 60 min EAN36 sets last about 53.8 min at cabin pressure (2.24 times) with no swap (E-073).",
       'each has a 90 min filtering escape respirator for smoke (" + f"{_E71N[\'Filtering escape respirator 90 min\'][\'margin\']:.2f}" + " times the longest route); for oxygen-poor air, 60 min EAN36 sets last about " + f"{_E73N[\'A\'][\'duration_min\']:.1f}" + " min at cabin pressure (" + f"{_E73N[\'A\'][\'margin\']:.2f}" + " times) with no swap (E-073).')
rep(F, 'extends it to 24 h (E-071, E-376).", ["E-061", "DR-15", "E-068", "E-071"]),', 'extends it to 24 h (E-071, E-376).", ["E-061", "DR-15", "E-068", "E-071", "E-378"]),')
print("patched")
