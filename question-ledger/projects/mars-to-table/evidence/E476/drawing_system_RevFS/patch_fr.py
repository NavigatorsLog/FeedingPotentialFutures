"""Rev FL to Rev FR in one step (rebuilt 2026-12-28 [CL], OI-575). The five original patches (FM, FN, FO, FP, FR; FQ was a
note change) were lost with the workspace. Every change here was read back from the saved sheet records of each revision,
and the result is accepted only if all 53 sheets equal the saved Rev FR records and pictures."""
import re
src = open("draw_fl.py").read(); n = 0
def rep(a, b, count=1):
    global src, n
    assert src.count(a) == count, (a[:90], src.count(a)); src = src.replace(a, b); n += 1
rep('REV = "FL"', 'REV = "FR"'); rep('MH, date="2026-12-15")', 'MH, date="2026-12-18")')
H = "Thermal-mass water: polyethylene panels under floor, no silver (DR-154); blanket test (E-401)"
rep('NEWH["Thermal-mass water placement and blanket workmanship test (E-401)"] = (167, "OI-534")', f'NEWH["{H}"] = (167, "OI-534")\nNEWH["Plant-care automation sizing: salt dissolver, room cameras, straw cutter (E-408)"] = (169, "OI-544")')
rep('sh.hold_label("Thermal-mass water placement and blanket workmanship test (E-401)", "OI-534")', f'sh.hold_label("{H}", "OI-534")')
rep('at the module end (D-340, E-069).", ["E-068", "E-069", "E-376", "E-400", "E-401"]),', 'at the module end (D-340, E-069).", ["E-068", "E-069", "E-376", "E-400", "E-401", "E-416"]),')
rep('("FL", "2026-12-15", "Night boost on D-310, HOLD 168; night entry check and monitors on D-612 (DR-138, E-406)")',
    '("FL", "2026-12-15", "Night boost on D-310, HOLD 168; night entry check and monitors on D-612 (DR-138, E-406)"), ("FM", "2026-12-16", "Plant-care automation on D-302 and D-410, HOLD 169 (DR-140, E-408)"),\n    ("FN", "2026-12-17", "Thermal-mass water under the floor, containment rules on D-400 (DR-145, E-416)"), ("FO", "2026-12-17", "Automatic gas bank changeover and inside gauges on D-340 (DR-148, E-418)"),\n    ("FP", "2026-12-18", "Heater gas-bank refill rule on D-612 (DR-150, E-420)"), ("FQ", "2026-12-18", "Thermal-mass water panels polyethylene, no silver, on D-400 (DR-154, E-423)"),\n    ("FR", "2026-12-18", "Thermal-mass water UV loop on D-300 (DR-156, E-426)")')
# D-410 (FM)
rep('    ("The upper tier carries only crops that store (potato, sweet potato, bean, peanut, wheat); salad crops and peppers stay on the lower racks.", ["E-141"]),',
    '    ("DR-140, E-408: tray cutter for wheat straw; room cameras, one walk a week (HOLD on D-302).", ["E-408"]),\n    ("The upper tier carries only crops that store (potato, sweet potato, bean, peanut, wheat); salad crops and peppers stay on the lower racks.", ["E-141"]),')
rep('an Earth bench test proves the first, not the second.", ["E-141"])], title="Notes", w=5.5, size=6.2)', 'an Earth bench test proves the first, not the second.", ["E-141"])], title="Notes", w=5.5, size=6.0)')
# D-340 (FO): add note 9 after the Rev Z note
i = src.index('  ("Rev Z (E-078): on the thermostat call'); j = src.index('\nsave(sh, "D-340_Power_free_heater_PID"'); blk = src[i:j]
m = re.search(r'\]\)\](, title="Notes")?(, w=[0-9.]+)?(, size=[0-9.]+)?\)\s*$', blk); assert m, blk[-200:]
src = src[:i] + blk[:m.start()] + ']),\n  ("Rev FO (DR-148, E-418): each gas switches automatically from bank A to bank B with a reserve-in-use signal, and the bank gauges are read inside the room.", ["E-418"])]' + blk[m.start() + 3:] + src[j:]; n += 1
# D-300 (FR): thermal-mass water loop
rep('save(sh, "D-300_Water_nutrient_condensate_PID"', '''# Rev FR (DR-156, E-426): thermal-mass water loop, typical room
bnd(sh, 3.9, 0.45, 10.9, 1.62); sh.t(4.0, 1.5, "Thermal-mass water loop, typical Gn (DR-156, E-426)", size=7, weight="bold", role="ref", src=["E-426"])
sh.sym("tank", 4.6, 0.95, tag="TK-TM-Gn", tag_pos=None, w=0.7, h=0.36); sh.t(4.6, 0.95, "TK-TM-Gn", size=6, ha="center", va="center", weight="bold", role="tag", in_symbol=True); sh.t(4.6, 0.6, "panels under floor (D-400)", size=6, ha="center", role="ref", src=["E-423"])
sh.sym("filter", 5.7, 0.95, tag="F-TM-Gn", tag_pos=None); sh.t(5.7, 1.12, "F-TM-Gn", size=6, ha="center", va="bottom", weight="bold", role="tag")
sh.sym("pump", 6.5, 0.95, tag="P-TM-Gn", tag_pos=None); sh.t(6.5, 0.72, "P-TM-Gn", size=6, ha="center", va="top", weight="bold", role="tag")
sh.sym("box", 7.42, 0.95, tag="UV-TM-Gn", tag_pos=None, w=0.34, h=0.2, label="UV"); sh.t(7.42, 0.79, "UV-TM-Gn", size=6, ha="center", va="top", weight="bold", role="tag")
sh.line("W", [(4.95, 0.95), (5.6, 0.95)], unlabeled_ok=True, arrow=False); sh.line("W", [(5.8, 0.95), (6.34, 0.95)], unlabeled_ok=True, arrow=False); sh.line("W", [(6.66, 0.95), (7.25, 0.95)], unlabeled_ok=True, arrow=False)
sh.line("W", [(7.59, 0.95), (8.1, 0.95), (8.1, 1.3), (4.6, 1.3), (4.6, 1.13)], unlabeled_ok=True); sh.t(8.15, 0.95, "SP-TM-Gn sample", size=6, role="ref", va="center")
sh.t(8.3, 1.3, "UV-C LED, no mercury; dose 40 mJ/cm2 or more", size=6, role="ref", src=["E-426"]); sh.t(8.3, 1.15, "once-a-day turnover, about 30 W per room", size=6, role="ref", src=["E-426"])
sh.t(8.95, 0.78, "monthly composite sample (E-423)", size=6, role="ref", src=["E-423"]); sh.t(8.95, 0.63, "first load shed in battery mode", size=6, role="ref", src=["E-426"])
save(sh, "D-300_Water_nutrient_condensate_PID"''')
rep('exec(open("d302_section_ew.py").read())', 'exec(open("d302_section_fm.py").read())'); rep('exec(open("d612_section_fl.py").read())', 'exec(open("d612_section_fp.py").read())')
open("draw_fr.py", "w").write(src)
a = open("d302_section_ew.py").read(); x = 'Wetted parts in contact with acid C: fluoropolymer.", _s6)], w=10.2, size=6.2)\nsave(sh, "D-302_Nutrient_dosing_and_residue_transfer", keypos'; assert a.count(x) == 1
a = a.replace(x, 'Wetted parts in contact with acid C: fluoropolymer.", _s6),\n    ("DR-140, E-408: an automatic dissolver makes stocks A and B from dry salts; crew load salts, clean its filter and keep a weekly hand EC cross-check (a failed sensor once overdosed a test greenhouse). " + sh.hold_label("Plant-care automation sizing: salt dissolver, room cameras, straw cutter (E-408)", "OI-544") + ".", ["E-408"])], w=10.2, size=6.2)\nsave(sh, "D-302_Nutrient_dosing_and_residue_transfer", holdpos=(11.0, 3.2), holdw=[0.6, 4.2, 0.7], keypos')
open("d302_section_fm.py", "w").write(a)
a = open("d612_section_fl.py").read(); x = 'with the night boost running for up to 4 (D-310).", ["E-405", "E-406"])], w=15.5, size=6.3)'; assert a.count(x) == 1
a = a.replace(x, 'with the night boost running for up to 4 (D-310).", ["E-405", "E-406"]),\n    ("Heater gas banks (DR-148, DR-150, E-418): when a heater\'s changeover shows reserve in use, the empty bank is refilled within the same sol; every bank gauge is read and logged once a sol, and a bank below its refill mark is refilled that sol, so both banks are never empty together.", ["E-418"])], w=15.5, size=6.3)')
open("d612_section_fp.py", "w").write(a); print("replacements", n + 2)
