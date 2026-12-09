"""E-340: build draw_em.py and its D-205, D-206 sections from Rev EL by exact, counted replacements."""
import os
os.chdir("/home/claude/m2t_research/E071")
import shutil
shutil.copy("draw_el.py", "draw_em.py"); shutil.copy("d205_section_cy.py", "d205_section_em.py"); shutil.copy("d206_section_eb.py", "d206_section_em.py")
def rep(fn, old, new, count=1):
    s = open(fn).read(); n = s.count(old)
    assert n == count, (fn, old[:70], n)
    open(fn, "w").write(s.replace(old, new))
F = "draw_em.py"
rep(F, 'REV = "EL"', 'REV = "EM"')
anchor = '    PKM[_g] = dict(PKM[_g]); PKM[_g]["peak_design"] = A62[_g]["peak_design"]\n'
rep(F, anchor, anchor + '''# E-340: bigger crop plan (DR-87) values for the power sheets; thermal, air and water sheets keep the earlier basis (HOLDs 152 to 154)
E49P = json.load(open("../E340/E049_results_P10.json"))["rules"]; MODP = {m["name"]: dict(m) for m in E49P["R2"]["modules"]}; TOTP = E49P["R2"]["totals"]; R3P = E49P["R3"]
PKP = json.load(open("../E340/peaks_P10_e058fmt.json")); PKMP = {_g: dict(_v) for _g, _v in PKP["peaks"].items()}; A62P = json.load(open("../E340/e062_out_P10.json"))["partA"]["modules"]
for _g in G:
    MODP[_g]["design_kW"] = A62P[_g]["design_kW"]; MODP[_g]["target_kW"] = A62P[_g]["target_kW"]; PKMP[_g]["peak_design"] = A62P[_g]["peak_design"]
CROPSP = {g: ", ".join(c.replace("_", " ") for c in MODP[g]["crops"]) for g in G}; E205P = json.load(open("../E340/results_E205_P10.json"))
_P9 = (MOD, PKM, PK, TOT, R3, CROPS)
def _p10():
    global MOD, PKM, PK, TOT, R3, CROPS; MOD, PKM, PK, TOT, R3, CROPS = MODP, PKMP, PKP, TOTP, R3P, CROPSP
def _p9():
    global MOD, PKM, PK, TOT, R3, CROPS; MOD, PKM, PK, TOT, R3, CROPS = _P9
''')
rep(F, 'sh = S("D-100");', '_p10()   # E-340: D-100, D-200 and D-210 on the bigger crop plan\nsh = S("D-100");')
rep(F, 'sh = S("D-300");', '_p9()   # E-340: back to the earlier basis for the thermal, air and water sheets\nsh = S("D-300");')
rep(F, 'rows = []; src = []\nfor g in G:\n    m = MOD[g]; rows.append((g, f1(m["design_kW"]), f1(PKM[g]["peak_design"]), f1(m["transp_kg_d"]',
       'rows = []; src = []; _p10()   # E-340: D-310 module table on the bigger crop plan\nfor g in G:\n    m = MOD[g]; rows.append((g, f1(m["design_kW"]), f1(PKM[g]["peak_design"]), f1(m["transp_kg_d"]')
rep(F, 'rows.append(("Total", f1(TOT["design_kW"]), f1(PK["total_peak_design"]), f1(TOT["transp_kg_d"] * 2.45e3 / 86400), f0(TOT["transp_kg_d"]), f2(TOT["o2_kg_d"]))); src.append(["E-049", "E-058", "E-062"])',
       'rows.append(("Total", f1(TOT["design_kW"]), f1(PK["total_peak_design"]), f1(TOT["transp_kg_d"] * 2.45e3 / 86400), f0(TOT["transp_kg_d"]), f2(TOT["o2_kg_d"]))); src.append(["E-049", "E-058", "E-062"]); _p9()')
rep(F, 'title="Heat and gas schedule (design; size HX-Gn and CW on peak)"', 'title="Heat and gas schedule, bigger crop plan (E-340); HX-Gn and CW still sized on the earlier plan, see D-321"')
rep(F, "(\"Interface requirement on the habitat thermal loop TCS-HAB: accept the food system's 297.5 kW peak heat with the DR-82 light schedule, not 316.7 kW as if every room were lit at once (radiator about 767 to 1,390 m2, scaled from E-060; E-058, E-205).",
       "(f\"Interface requirement on the habitat thermal loop TCS-HAB: accept the food system's {f1(E205P['SB_DR82']['peak_kW'])} kW peak heat with the DR-82 light schedule, not {f1(PK['peak_connected'])} kW as if every room were lit at once (E-058, E-205, E-340). The radiator, about 767 to 1,390 m2, was scaled from E-060 at the earlier 297.5 kW peak and is not yet rescaled.")
rep(F, '"E-060", "C-253", "E-064", "E-058", "E-205"]),', '"E-060", "C-253", "E-064", "E-058", "E-205", "E-340"]),')
rep(F, 'sh.hold(10.9, 8.86, "Module table, peaks and panel loads re-sized for the bigger crop plan (E-049, E-058, E-062)", "OI-262", ha="right")',
       'resolved_new(sh, "Module table, peaks and panel loads re-sized for the bigger crop plan (E-049, E-058, E-062)", "(E-340): module table, peaks and panel loads on the bigger crop plan, see D-100, D-200 and D-310")')
rep(F, "module table and peaks (D-100, D-200) HOLD 151", "module table, peaks and panel loads (D-100, D-200, D-310) now re-sized, HOLD 151 resolved (E-340)")
rep(F, "feeders and panels (D-200, D-205) HOLD 155", "feeders and main bus on D-205 now re-sized (E-340), with the G1 and G2 heater feeders (DR-69), panel converters, ride-through units and mass roll-up (D-205, D-210) still HOLD 155")
rep(F, '("EL", "2026-12-08", "Earth twin loads and cooling on the bigger crop plan; HOLD 164 resolved (E-339)")',
       '("EL", "2026-12-08", "Earth twin loads and cooling on the bigger crop plan; HOLD 164 resolved (E-339)"), ("EM", "2026-12-08", "Power chain on the bigger crop plan: module table, peaks, load schedule, feeders; HOLD 151 resolved (E-340)")')
rep(F, 'exec(open("d205_section_cy.py").read()); exec(open("d206_section_eb.py").read())', 'exec(open("d205_section_em.py").read()); exec(open("d206_section_em.py").read())')
D = "d205_section_em.py"
rep(D, 'R151 = json.load(open("../E151/asdrawn_C.json")); C151 = R151["options"]["C_as_drawn"]; I151 = json.load(open("../E151/asdrawn/inputs_frozen.json"))',
       'R151 = json.load(open("../E340/asdrawn_C_P10.json")); C151 = R151["options"]["C_as_drawn"]; I151 = json.load(open("../E340/e151_inputs_P10.json"))   # E-340: bigger crop plan')
rep(D, 'F150 = json.load(open("../E150/sens_al160.json")); s150 = ["E-150"]; s151 = ["E-151"]', 'F150 = json.load(open("../E340/results_E150_P10_al.json")); s150 = ["E-150", "E-340"]; s151 = ["E-151", "E-340"]')
rep(D, 'R177 = json.load(open("../E177/results_E177.json"))["R2"]', 'R177 = json.load(open("../E340/results_E177_P10.json"))["R2"]')
print("patched")
rep(D, 'yn = notes(sh, 9.6, yt - 0.3, [\n', 'yn = notes(sh, 9.6, yt - 0.3, [\n    ("Loads are on the bigger crop plan (DR-87, E-340). The G1 and G2 essential feeders keep their DR-69 heater ratings, which are above their bigger-plan non-lighting loads, until E-180 is rerun.", ["E-340", "DR-69"]),\n')
rep("d206_section_em.py", 'title="Layouts checked (E-151 layout comparison; the later D-205 schedule gives 1,214.6 kg of aluminium for C)"',
    'title=f"Layouts checked (E-151 comparison, earlier crop plan; D-205 now gives {f1(AL_KG)} kg of aluminium for C)"')
print("patched 2")
rep(F, '"(E-340): module table, peaks and panel loads on the bigger crop plan, see D-100, D-200 and D-310")', '"(E-340): see D-100, D-200, D-310")')
rep(F, 'title="Heat and gas schedule, bigger crop plan (E-340); HX-Gn and CW still sized on the earlier plan, see D-321"', 'title="Heat and gas, bigger crop plan (E-340); HX-Gn, CW: D-321"')
print("patched 3")
