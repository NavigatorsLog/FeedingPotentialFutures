"""E-366: build draw_et.py from Rev ES by exact, counted replacements (HOLD 153: D-320, D-321 on the bigger crop plan)."""
import os, shutil
os.chdir("/home/claude/m2t_research/E071")
shutil.copy("draw_es.py", "draw_et.py"); shutil.copy("d205_section_es.py", "d205_section_et.py"); shutil.copy("d321_section_ea.py", "d321_section_et.py")
def rep(fn, old, new, count=1):
    s = open(fn).read(); n = s.count(old); assert n == count, (fn, old[:70], n); open(fn, "w").write(s.replace(old, new))
F = "draw_et.py"; D = "d321_section_et.py"
rep(F, 'REV = "ES"', 'REV = "ET"')
rep(F, 'exec(open("d205_section_es.py").read())', 'exec(open("d205_section_et.py").read())')
rep(F, 'exec(open("d321_section_ea.py").read())', 'exec(open("d321_section_et.py").read())')
rep(F, '("ES", "2026-12-10", "Earlier-plan sheets marked; D-200 notes re-sized; O2 balance on D-610 (E-365)")',
       '("ES", "2026-12-10", "Earlier-plan sheets marked; D-200 notes re-sized; O2 balance on D-610 (E-365)"), ("ET", "2026-12-10", "Coolant loops re-sized on the bigger crop plan; HOLD 153 resolved (E-366)")')
# D-320 and D-321 are no longer on the earlier plan
rep(F, '"D-320": _H153, "D-321": _H153, ', '')
# D-005 package note
rep(F, "coolant loops, G4 first (D-320, D-321) HOLD 153;", "coolant loops (D-320, D-321) now re-sized, HOLD 153 resolved (E-366);")
# D-320 module table and notes on the bigger plan (E-340 partA and partB)
rep(F, '''rows = []; src = []
for g in G:
    m = MOD[g]; b = B62[g]; rows.append((g, f1(m["design_kW"]), f1(PKM[g]["peak_design"]), f1(PKM[g]["peak_design"] / 2), f1(b["resid_shed_kW"]))); src.append(["E-049", "E-058", "E-062"])
rows.append(("Total", f1(TOT["design_kW"]), f1(PK["total_peak_design"]), f1(PK["total_peak_design"] / 2), "")); src.append(["E-049", "E-058"])''',
'''rows = []; src = []; _E62P = json.load(open("../E340/e062_out_P10.json")); _A2, _B2 = _E62P["partA"]["modules"], _E62P["partB"]["modules"]   # E-366: bigger crop plan (E-340)
for g in G:
    a = _A2[g]; b = _B2[g]; rows.append((g, f1(a["design_kW"]), f1(a["peak_design"]), f1(a["peak_design"] / 2), f1(b["resid_shed_kW"]))); src.append(["E-340", "E-062", "E-366"])
rows.append(("Total", f1(_E62P["partA"]["totals"]["design"]), f1(_E62P["partA"]["totals"]["peak"]), f1(_E62P["partA"]["totals"]["peak"] / 2), "")); src.append(["E-340", "E-366"])
resolved_new(sh, "Coolant loops, pumps and exchangers re-sized, G4 first (E-195)", "(E-366): water passes on the bigger crop plan, see D-320, D-321")
_rng = lambda d, k, f=1.0: f"{min(v[k] * f for v in d.values()):.1f} to {max(v[k] * f for v in d.values()):.1f}"''')
rep(F, 'What is left, 5.7 to 15.7 kW, is well inside the 21.8 to 56.1 kW the other half loop carries (E-062). With lights off only, 20 to 55 kW of non-lighting heat would stay on,',
       'What is left, " + _rng(_B2, "resid_shed_kW") + " kW, is well inside the " + _rng(_A2, "peak_design", 0.5) + " kW the other half loop carries (E-062, E-340). With lights off only, " + _rng(_A2, "nonlight_design") + " kW of non-lighting heat would stay on,')
rep(F, 'load shed is what makes one loop enough.", ["E-062"]),', 'load shed is what makes one loop enough.", ["E-062", "E-340"]),')
# D-321 from the bigger-plan re-run
rep(D, 'R195 = json.load(open("../E195/results_E195.json")); I195 = json.load(open("../E195/inputs_frozen.json")); _s5 = ["E-195"]',
       'R195 = json.load(open("../E366/run_P10/results_E195_P10.json")); I195 = json.load(open("../E366/run_P10/inputs_frozen.json")); _s5 = ["E-195", "E-366"]   # E-366: bigger crop plan')
rep(D, 'sized per half loop: liquid, temperatures, pump flow and head, interface exchanger (E-195).")', 'sized per half loop on the bigger crop plan: liquid, temperatures, pump flow and head, interface exchanger (E-195, E-366).")')
rep(D, 'missed the pump rule narrowly (about 2.0% on G1, on planning viscosity)', 'missed the pump rule narrowly (about " + f"{100 * R195[\'fluids\'][\'PG35\'][\'by_module\'][\'G1\'][\'pump_frac\']:.1f}" + "% on G1, on planning viscosity)')
rep(D, 'The habitat loop must carry about 312 kW at peak from G1 to G4, about 12.4 kg/s at a 6 K rise (interface D-100).',
       'The habitat loop must carry about " + f"{R195[\'hab_total_kW\']:.0f}" + " kW at peak from G1 to G4 with every light on, about " + f"{R195[\'hab_total_flow_kg_s\']:.1f}" + " kg/s at a 6 K rise (interface D-100).')
rep(D, 'The eight pumps add about 4 kW at peak.', 'The eight pumps add about " + f"{2 * sum(R195[\'fluids\'][\'W\'][\'by_module\'][g][\'pump_kW\'] for g in G):.1f}" + " kW at peak.')
print("patched")
