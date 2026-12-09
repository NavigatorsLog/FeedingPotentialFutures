"""E-349: build draw_eq.py and d205_section_eq.py from Rev EP by exact, counted replacements."""
import os, shutil
os.chdir("/home/claude/m2t_research/E071")
shutil.copy("draw_ep.py", "draw_eq.py"); shutil.copy("d205_section_ep.py", "d205_section_eq.py")
def rep(fn, old, new, count=1):
    s = open(fn).read(); n = s.count(old); assert n == count, (fn, old[:70], n); open(fn, "w").write(s.replace(old, new))
F = "draw_eq.py"
rep(F, 'REV = "EP"', 'REV = "EQ"')
rep(F, '("EP", "2026-12-09", "Ride-through units ten strings each, bays full (DR-106, E-348, OI-446)")',
       '("EP", "2026-12-09", "Ride-through units ten strings each, bays full (DR-106, E-348, OI-446)"), ("EQ", "2026-12-09", "Electrical mass re-totalled on the bigger crop plan; HOLD 155 resolved (E-349)")')
rep(F, 'exec(open("d205_section_ep.py").read())', 'exec(open("d205_section_eq.py").read())')
rep(F, "ride-through units now ten strings (DR-106, E-348), with the mass roll-up (D-205, D-210) still HOLD 155",
       "ride-through units now ten strings (DR-106, E-348) and the electrical mass re-totalled (E-349), HOLD 155 resolved")
D = "d205_section_eq.py"
rep(D, 'X182 = json.load(open("../E182/results_impl_E182.json"))', 'X182 = json.load(open("../E182/results_impl_E182.json")); E349 = json.load(open("../E349/results_E349.json"))   # E-349: electrical mass on the bigger plan')
rep(D, 'D68["added_kg"] + D69["converter_added_kg"]', 'E349["converters_added_kg_P10"]')
rep(D, '''("Panel converters, one per section, 15 units (DR-68, DR-69)", f"{D69['panel_converters_kg_new']:,.0f}", "DR-69")''',
       '''("Panel converters, one per section, 15 units (DR-68, DR-69)", f"{E349['panel_converters_kg_P10']:,.0f}", "E-349")''')
rep(D, '("Total hardware", f"{hw:,.0f}", "DR-106")', '("Total hardware", f"{hw:,.0f}", "E-349")')
rep(D, 'src_rows=[["E-159", "E-348"], ["E-160", "E-348"], s156, ["E-179", "DR-68"],', 'src_rows=[["E-159", "E-348"], ["E-160", "E-348"], s156, ["E-179", "E-344", "E-349"],')
rep(D, '''("Total now, Moon", f"{X182['moon_total_t']:.1f}"), ("Total now, Mars, with radiator cleaning (E-175)", f"{X182['mars_total_t']:.1f}")''',
       '''("Total now, Moon", f"{E349['moon_total_t']:.1f}"), ("Total now, Mars, with radiator cleaning (E-175)", f"{E349['mars_total_t']:.1f}")''')
rep(D, '["DR-63", "E-173", "DR-68"], ["E-157", "E-173", "E-175", "DR-68"]], size=6.0, rowh=0.158, title="Electrical and reactor cost (ESM, E-156 to E-175)")',
       '["E-173", "E-349"], ["E-173", "E-175", "E-349"]], size=6.0, rowh=0.158, title="Electrical and reactor cost (ESM, E-156 to E-175)")')
rep(D, 'converters stay at a commercial 1.8 kg per kW, the middle of three looks (E-159).", ["E-156", "E-158", "E-159"])',
       'converters stay at a commercial 1.8 kg per kW, the middle of three looks (E-159). Electrical lines are on the bigger crop plan (E-349); heat-rejection losses and the other ESM lines are still the earlier plan (OI-270).", ["E-156", "E-158", "E-159", "E-349"])')
s = open(D).read(); i = s.index("yt5 = sh.table(")
open(D, "w").write(s[:i] + 'resolved_new(sh, "Feeders, breakers and panels re-sized (E-150, E-151)", "(E-340, E-344, E-348, E-349): see D-205, D-210")\n' + s[i:])
print("patched")
