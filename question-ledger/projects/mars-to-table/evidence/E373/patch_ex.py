"""E-373: build draw_ex.py from Rev EW by exact, counted replacements (HOLD 158: residue loop on the bigger crop plan)."""
import os, shutil
os.chdir("/home/claude/m2t_research/E071")
shutil.copy("draw_ew.py", "draw_ex.py"); shutil.copy("d501_section_eb.py", "d501_section_ex.py")
def rep(fn, old, new, count=1):
    s = open(fn).read(); n = s.count(old); assert n == count, (fn, old[:70], n); open(fn, "w").write(s.replace(old, new))
F = "draw_ex.py"
rep(F, 'REV = "EW"', 'REV = "EX"')
rep(F, '("EW", "2026-12-10", "Water and galley sheets on the bigger plan; HOLD 154 and HOLD 157 resolved (E-372)")',
       '("EW", "2026-12-10", "Water and galley sheets on the bigger plan; HOLD 154 and HOLD 157 resolved (E-372)"), ("EX", "2026-12-10", "Residue loop sheets on the bigger plan; HOLD 158 resolved (E-373)")')
rep(F, 'exec(open("d501_section_eb.py").read())', 'exec(open("d501_section_ex.py").read())')
rep("d501_section_ex.py", '"../E194/results_E194.json"', '"../E373/p10/E194/results_E194.json"'); rep("d501_section_ex.py", '"../E193/results_E193.json"', '"../E373/p10/E193/results_E193.json"')
rep(F, 'EARLIER_MARK = {"D-311": _H152, "D-500": _H158, "D-501": _H158, ', 'EARLIER_MARK = {"D-311": _H152, ')
rep(F, "residue loop (D-500, D-501) HOLD 158;", "residue loop (D-500, D-501) now re-sized, HOLD 158 resolved (E-373);")
rep(F, '''rows = [("BR-C1 working volume (m3)", "2.75", "E-049"), ("Residue loop power (kW)", "1.29", "E-049"), ("Mushroom room power (kW)", "0.36", "E-049"),
        ("Residue, all modules (kg/d dry)", f1(6.88), "C-253"), ("Straw and bran to MUSH-C1 (kg/d dry)", f1(4.65), "C-257")]''',
'''_E49X = json.load(open("../E340/E049_results_P10.json"))["rules"]; _R186X = json.load(open("../E372/water/E186/results_E186.json"))   # E-373: bigger crop plan
resolved_new(sh, _H158, "(E-373): bigger crop plan, see D-500 and D-501")
rows = [("BR-C1 working volume (m3)", "2.75", "E-049"), ("Residue loop power (kW)", f2(_E49X["R3"]["zones"]["residue_loop"]["kW"]), "E-340"), ("Mushroom room power (kW)", f2(_E49X["R5"]["mushroom_nominal"]["kW"]), "E-340"),
        ("Residue, all modules (kg/d dry)", f2(_R186X["C1"]["total"]), "E-372"), ("Straw and bran to MUSH-C1 (kg/d dry)", f2(_E49X["R5"]["straw_bran_dry_kg_d"]), "E-340")]''')
rep(F, 'src_rows=[["E-049"], ["E-049"], ["E-049"], ["C-253"], ["C-257"]], size=6.2, title="Commons process schedule")',
       'src_rows=[["E-049"], ["E-340"], ["E-340"], ["E-372"], ["E-340"]], size=6.2, title="Commons process schedule, bigger crop plan (E-373)")')
rep(F, '("Straw and bran to MUSH-C1 (dry), earlier plan until HOLD 158", f1(4.65), "C-257")],', '("Straw and bran to MUSH-C1 (dry)", f2(json.load(open("../E340/E049_results_P10.json"))["rules"]["R5"]["straw_bran_dry_kg_d"]), "E-340")],')
rep(F, 'src_rows=[["E-185", "E-372"]] * 5 + [["E-187", "E-372"]] + [["E-186", "E-372"]] + [["C-257"]], size=6.2,', 'src_rows=[["E-185", "E-372"]] * 5 + [["E-187", "E-372"]] + [["E-186", "E-372"]] + [["E-340"]], size=6.2,')
print("patched")
