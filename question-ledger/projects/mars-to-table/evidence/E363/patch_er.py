"""E-363: build draw_er.py from Rev EQ by exact, counted replacements."""
import os, shutil
os.chdir("/home/claude/m2t_research/E071")
shutil.copy("draw_eq.py", "draw_er.py"); shutil.copy("d205_section_eq.py", "d205_section_er.py")
def rep(fn, old, new, count=1):
    s = open(fn).read(); n = s.count(old); assert n == count, (fn, old[:70], n); open(fn, "w").write(s.replace(old, new))
F = "draw_er.py"
rep(F, 'REV = "EQ"', 'REV = "ER"')
rep(F, 'REV, MH, date="2026-12-09")', 'REV, MH, date="2026-12-10")')
rep(F, 'exec(open("d205_section_eq.py").read())', 'exec(open("d205_section_er.py").read())')
rep(F, '("EQ", "2026-12-09", "Electrical mass re-totalled on the bigger crop plan; HOLD 155 resolved (E-349)")',
       '("EQ", "2026-12-09", "Electrical mass re-totalled on the bigger crop plan; HOLD 155 resolved (E-349)"), ("ER", "2026-12-10", "Earlier-plan O2 note fixed; D-300 water marked earlier plan (E-363)")')
# D-310: the note now matches the sheet's own table (bigger crop plan, E-340)
rep(F, '("Crop O2 14.76 kg/d exceeds crew use 13.4 kg/d by 1.36 kg/d in the light (to ECLSS-HAB, IR-01), but the food system is short about 4.7 kg/d over the whole day (IR-10). Rising O2 adds fire risk, greater at case A (E-057).", ["E-049", "C-120", "E-057"])',
       '("Crop O2 " + f2(TOTP["o2_kg_d"]) + " kg/d exceeds crew use 13.4 kg/d; the light surplus (peak 0.036 kg/h) goes to ECLSS-HAB (IR-01), but over the day the food system is short about 4.7 kg/d (IR-10). Rising O2 adds fire risk, most at case A (E-057).", ["E-340", "C-120", "E-217", "E-057"])')
# D-100: label what 0.036 kg/h is (OI-495)
rep(F, "G1 and G3 light from six in the morning, G2 and G4 twelve hours later, each crop for its own photoperiod; hourly O2 surplus about 0.036 kg/h (IR-01), habitat supply peak about 0.50 kg/h (IR-10), with the bigger crop plan (E-217).",
       "G1 and G3 light from 06:00, G2 and G4 from 18:00, each crop for its own photoperiod; peak O2 to remove, net of crew and residue, about 0.036 kg/h (IR-01); habitat supply peak about 0.50 kg/h (IR-10); bigger crop plan (E-217).")
# D-300: mark the schedule as the earlier crop plan where it is read (HOLD 154)
rep(F, 'title=f"Module water schedule (rounded; * rests on {_hc})")',
       'title=f"Module water schedule, earlier plan ({_h154}; * rests on {_hc})")')
rep(F, '_hc = sh.hold_label("Condensate recovery fraction (D-300 uses the C-253 planning value until measured)", "OI-84")',
       '_hc = sh.hold_label("Condensate recovery fraction (D-300 uses the C-253 planning value until measured)", "OI-84"); _h154 = sh.hold_label("Room water, condensate and drain-down re-sized (E-185, E-187, E-196)", "OI-262")')
print("patched")
