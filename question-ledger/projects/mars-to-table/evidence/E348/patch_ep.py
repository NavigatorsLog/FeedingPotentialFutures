"""E-348: build draw_ep.py and d205_section_ep.py from Rev EO by exact, counted replacements."""
import os, shutil
os.chdir("/home/claude/m2t_research/E071")
shutil.copy("draw_eo.py", "draw_ep.py"); shutil.copy("d205_section_eo.py", "d205_section_ep.py")
def rep(fn, old, new, count=1):
    s = open(fn).read(); n = s.count(old); assert n == count, (fn, old[:70], n); open(fn, "w").write(s.replace(old, new))
F = "draw_ep.py"
rep(F, 'REV = "EO"', 'REV = "EP"')
rep(F, '("EO", "2026-12-09", "Panel converters, diode ORs and G1, G2 heater feeders on the bigger crop plan (E-344)")',
       '("EO", "2026-12-09", "Panel converters, diode ORs and G1, G2 heater feeders on the bigger crop plan (E-344)"), ("EP", "2026-12-09", "Ride-through units ten strings each, bays full (DR-106, E-348, OI-446)")')
rep(F, 'exec(open("d205_section_eo.py").read())', 'exec(open("d205_section_ep.py").read())')
rep(F, "with the ride-through units and mass roll-up (D-205, D-210) still HOLD 155",
       "ride-through units now ten strings (DR-106, E-348), with the mass roll-up (D-205, D-210) still HOLD 155")
rep(F, '_D63 = json.load(open("../E161/results_DR63.json"))', '_D63 = json.load(open("../E348/results_DR106.json"))   # E-348: ten strings (DR-106)')
rep(F, "each able to carry the whole bus alone (DR-60, DR-63): {_D63['strings']} strings", "each able to carry the whole bus alone (DR-60, DR-106): {_D63['strings']} strings")
rep(F, '_B = json.load(open("../E160/rerun_dr63/results_E160.json"))', '_B = json.load(open("../E348/results_E160_n10.json"))   # E-348: E-160 script unchanged, ten strings, 156.4 kW')
rep(F, '["Bays EB-01, EB-02 (DR-63)", "Value"]', '["Bays EB-01, EB-02 (DR-106)", "Value"]')
rep(F, 'src_rows=[["E-160", "DR-63"]] * 6, size=6.0, rowh=0.15)', 'src_rows=[["E-160", "E-348"]] * 6, size=6.0, rowh=0.15)')
D = "d205_section_ep.py"
rep(D, 'D63 = json.load(open("../E161/results_DR63.json"));', 'D63 = json.load(open("../E348/results_DR106.json"));')
rep(D, 'R160 = json.load(open("../E160/rerun_dr63/results_E160.json"));', 'R160 = json.load(open("../E348/results_E160_n10.json"));')
rep(D, '("Ride-through battery packs (2, nine strings, DR-63; ISS packaging)", f"{bat:,.0f}", "DR-63")', '("Ride-through battery packs (2, ten strings, DR-106; ISS packaging)", f"{bat:,.0f}", "DR-106")')
rep(D, 'src_rows=[["E-159", "DR-63"], ["E-160", "DR-63"], s156,', 'src_rows=[["E-159", "E-348"], ["E-160", "E-348"], s156,')
rep(D, '("Total hardware", f"{hw:,.0f}", "DR-63")', '("Total hardware", f"{hw:,.0f}", "DR-106")')
print("patched")
