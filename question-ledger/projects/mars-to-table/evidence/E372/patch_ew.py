"""E-372: build draw_ew.py from Rev EV by exact, counted replacements (HOLD 154 and HOLD 157 resolved: water, drain-down and galley sheets on the bigger crop plan; DR-116, DR-118)."""
import os, shutil
os.chdir("/home/claude/m2t_research/E071")
shutil.copy("draw_ev.py", "draw_ew.py")
for a, b in (("d301_section_eb.py", "d301_section_ew.py"), ("d302_section_eb.py", "d302_section_ew.py"), ("d510_512_section_eg.py", "d510_512_section_ew.py"), ("d321_section_et.py", "d321_section_ew.py")): shutil.copy(a, b)
def rep(fn, old, new, count=1):
    s = open(fn).read(); n = s.count(old); assert n == count, (fn, old[:70], n); open(fn, "w").write(s.replace(old, new))
F = "draw_ew.py"; W = "../E372/water"
rep(F, 'REV = "EV"', 'REV = "EW"')
rep(F, '("EV", "2026-12-10", "Harvest sheets on the bigger crop plan; HOLD 156 resolved (E-369, E-370, DR-117)")',
       '("EV", "2026-12-10", "Harvest sheets on the bigger crop plan; HOLD 156 resolved (E-369, E-370, DR-117)"), ("EW", "2026-12-10", "Water and galley sheets on the bigger plan; HOLD 154 and HOLD 157 resolved (E-372)")')
for a, b in (("d301_section_eb.py", "d301_section_ew.py"), ("d302_section_eb.py", "d302_section_ew.py"), ("d510_512_section_eg.py", "d510_512_section_ew.py"), ("d321_section_et.py", "d321_section_ew.py")):
    rep(F, f'exec(open("{a}").read())', f'exec(open("{b}").read())')
S1 = "d301_section_ew.py"
rep(S1, '"../E185/results_E185.json"', f'"{W}/E185/results_E185.json"'); rep(S1, '"../E185/posthoc_E185.json"', f'"{W}/E185/posthoc_E185.json"'); rep(S1, '"../E185/inputs_frozen.json"', f'"{W}/E185/inputs_frozen.json"')
rep(S1, '"../E187/results_E187.json"', f'"{W}/E187/results_E187.json"'); rep(S1, '"../E187/inputs_frozen.json"', f'"{W}/E187/inputs_frozen.json"')
S2 = "d302_section_ew.py"
rep(S2, '"../E186/results_E186.json"', f'"{W}/E186/results_E186.json"'); rep(S2, '"../E186/posthoc_E186.json"', f'"{W}/E186/posthoc_E186.json"'); rep(S2, '"../E186/inputs_frozen.json"', f'"{W}/E186/inputs_frozen.json"')
S5 = "d510_512_section_ew.py"
rep(S5, '"../E148/food_process_model_v4.json"', '"../E372/p10p/model.json"'); rep(S5, '"../E148/results_E148_model.json"', '"../E372/p10p/results_model.json"'); rep(S5, '"../E148/sens_E146_on_v4.json"', '"../E372/p10p/timing.json"')
rep("d321_section_ew.py", '"../E196/results_E196.json"', '"../E372/e196_p10/results_E196.json"')
# D-300: module schedule and balance on the bigger plan; HOLD 154 shown resolved; the straw row stays on the earlier plan, labelled where it sits (HOLD 158)
rep(F, '''rows = []; src = []
for g in G:
    m = MOD[g]; rows.append((g, f0(m["transp_kg_d"]), f0(m["transp_kg_d"] * .98), f1(m["transp_kg_d"] * .02), f1(m["lit_area_m2"]))); src.append(["E-049", "C-253"])
rows.append(("Total", f0(TOT["transp_kg_d"]), f0(TOT["transp_kg_d"] * .98), f0(TOT["transp_kg_d"] * .02), f1(TOT["lit_area_m2"]))); src.append(["C-253"])''',
'''rows = []; src = []; _E49P = json.load(open("../E340/E049_results_P10.json"))["rules"]["R2"]; _MP = {m["name"]: m for m in _E49P["modules"]}; _TP = _E49P["totals"]   # E-372: bigger crop plan (E-340)
for g in G:
    m = _MP[g]; rows.append((g, f0(m["transp_kg_d"]), f0(m["transp_kg_d"] * .98), f1(m["transp_kg_d"] * .02), f1(m["lit_area_m2"]))); src.append(["E-340", "C-253"])
rows.append(("Total", f0(_TP["transp_kg_d"]), f0(_TP["transp_kg_d"] * .98), f0(_TP["transp_kg_d"] * .02), f1(_TP["lit_area_m2"]))); src.append(["E-340", "C-253"])
_R185 = json.load(open("''' + W + '''/E185/results_E185.json")); _I185 = json.load(open("''' + W + '''/E185/inputs_frozen.json")); _R186 = json.load(open("''' + W + '''/E186/results_E186.json"))''')
rep(F, '_h154 = sh.hold_label("Room water, condensate and drain-down re-sized (E-185, E-187, E-196)", "OI-262")', 'resolved_new(sh, _H154, "(E-371, E-372, DR-116, DR-118): bigger crop plan, see D-300 to D-302 and D-321")')
rep(F, 'title=f"Module water schedule, earlier plan ({_h154}; * rests on {_hc})")', 'title=f"Module water schedule, bigger crop plan (E-340, E-372; * rests on {_hc})")')
rep(F, '''[("Water leaving as transpiration (to air, all modules)", "2,337", "C-253"), ("Condensate returned to its own room's tank*", "2,290", "C-253"), ("Net make-up drawn from habitat for growth*", "60", "C-253"),
     ("  covers condensate loss*", "47", "C-253"), ("  covers water leaving in harvested food", "13", "C-253"),''',
'''[("Water leaving as transpiration (to air, all modules)", f"{_R185['C1']['transp']:,.0f}", "E-372"), ("Condensate returned to its own room's tank*", f"{_R185['C1']['cond']:,.0f}", "E-372"), ("Net make-up drawn from habitat for growth*", f"{_R185['C1']['makeup']:.0f}", "E-372"),
     ("  covers condensate loss*", f"{_R185['C1']['makeup'] - _I185['food_water_total_kg_d']:.0f}", "E-372"), ("  covers water leaving in harvested food", f"{_I185['food_water_total_kg_d']:.0f}", "E-372"),''')
rep(F, '''("Residue SOL-Gn-01, all modules combined (dry)", f1(6.88), "C-253"), ("Straw and bran to MUSH-C1 (dry)", f1(4.65), "C-257")],''',
       '''("Residue SOL-Gn-01, all modules combined (dry)", f1(_R186["C1"]["total"]), "E-372"), ("Straw and bran to MUSH-C1 (dry), earlier plan until HOLD 158", f1(4.65), "C-257")],''')
rep(F, 'src_rows=[["C-253"]] * 5 + [["E-187"]] + [["C-253"]] + [["C-257"]], size=6.2, title=f"Water and solids balance (daily means; * rests on {_hc})")',
       'src_rows=[["E-185", "E-372"]] * 5 + [["E-187", "E-372"]] + [["E-186", "E-372"]] + [["C-257"]], size=6.2, title=f"Water and solids balance, bigger crop plan (daily means; * rests on {_hc})")')
rep(F, "json.load(open('../E187/results_E187.json'))['K5']['galley_supply_kg_d']", "json.load(open('" + W + "/E187/results_E187.json'))['K5']['galley_supply_kg_d']")
# sheet marks and package note
rep(F, 'EARLIER_MARK = {"D-311": _H152, "D-300": _H154, "D-301": _H154, "D-302": _H154, "D-510": _H157, ', 'EARLIER_MARK = {"D-311": _H152, ')
rep(F, "water, drain-down and nutrient stocks (D-300, D-301, D-302) HOLD 154;", "water, drain-down and nutrient stocks (D-300, D-301, D-302, D-321) now re-sized, HOLD 154 resolved (E-371, E-372, DR-118);")
rep(F, "galley timing (D-510) HOLD 157;", "galley timing (D-510 to D-512) now re-sized, HOLD 157 resolved (E-372);")
print("patched")
rep("d510_512_section_ew.py", 'sh = S("D-510"); sh.scale = "Plan 1 in = 0.5 m"', 'sh = S("D-510"); sh.scale = "Plan 1 in = 0.5 m"; resolved_new(sh, _H157, "(E-372): bigger crop plan menu, portion-weighted, see D-510 to D-512")')
print("patched D-510")
