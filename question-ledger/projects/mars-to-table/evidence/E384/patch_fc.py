"""Rev FC (E-384, DR-124): battery mode after loss of both sources on D-210; HOLD 165 for its contactors and logic."""
src = open("draw_fb.py").read(); n = 0
def rep(a, b, count=1):
    global src, n
    assert src.count(a) == count, (a[:80], src.count(a)); src = src.replace(a, b); n += 1
rep('REV = "FB"', 'REV = "FC"')
rep('NEWHOLDS = {}\n', 'NEWHOLDS = {}\nNEWH["Battery mode switching and control logic (DR-124)"] = (165, "OI-521")   # E-384\n_E383 = json.load(open("../E383/results_E383.json"))["cases"]   # E-384: DR-124 battery mode figures\n')
rep('  ("K-HTR-Gn is the SIS-01 contactor after each panel diode OR, for HTR-Gn and HTT-Gn.',
    '  (f"Battery mode (DR-124): with MDP-01 and BKP-HAB both lost, CTL-Gn stops the fans and coolant pumps and keeps room heat off until 12 degC; nutrient pumps run {_E383[\'mars_worst\'][\'O1_12\'][\'pumps_run_h\']:.1f} h on Mars, not {_E383[\'mars_worst\'][\'O0\'][\'pumps_run_h\']:.1f} h (E-383).", ["E-383"]),\n  ("K-HTR-Gn is the SIS-01 contactor after each panel diode OR, for HTR-Gn and HTT-Gn.')
rep('sh.t(9.45, 3.28, "ride-through", size=6, role="ref", va="center");',
    'sh.t(6.75, 3.28, "battery mode", size=6, role="ref", va="center"); sh.hold(7.5, 3.28, "Battery mode switching and control logic (DR-124)", "OI-521")\nsh.t(9.45, 3.28, "ride-through", size=6, role="ref", va="center");')
rep('date="2026-12-10")', 'date="2026-12-11")')
rep('("FB", "2026-12-10", "Escape-set ratios on the current room\'s longest route (E-378)")]', '("FB", "2026-12-10", "Escape-set ratios on the current room\'s longest route (E-378)"), ("FC", "2026-12-11", "Battery mode after loss of both sources on D-210; HOLD 165 (DR-124, E-384)")]')
open("draw_fc.py", "w").write(src); print("replacements", n)
