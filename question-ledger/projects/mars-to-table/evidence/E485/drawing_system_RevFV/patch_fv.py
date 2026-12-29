"""Rev FU to Rev FV (E-485, DR-199): every per-room table on the refitted crop plan of E-482. HOLD 173 resolved; HOLD 180 (running load per room) opened."""
import re
src = open("draw_fu.py").read(); n = 0; OLD = "Per-room light, air, water and feeder tables after wheat moves to G4 (E-482)"; NEW = "Running load of each room: two estimates differ by up to 8% (E-485)"
FLAG = 'sh.hold(11.75, 10.47, "' + OLD + '", "OI-583"); sh.t(12.32, 10.47, "per-room figures are from before 15 places of wheat moved to G4 (E-482)", size=6, role="ref", va="center", src=["E-482"])\n'
def edit(s, a, b, count=1):
    global n
    assert s.count(a) == count, (a[:120], s.count(a)); n += 1; return s.replace(a, b)
def rep(a, b, count=1):
    global src; src = edit(src, a, b, count)
T = "../E485/tables/"
MAP = {"../E340/E049_results_P10.json": "E049", "../E340/peaks_P10_e058fmt.json": "peaks_e058fmt", "../E340/e062_out_P10.json": "e062", "../E340/results_E205_P10.json": "E205", "../E340/results_E150_P10_al.json": "E150", "../E344/asdrawn_C_P10_E344.json": "E151", "../E344/e151_inputs_P10_E344.json": "E151_in", "../E344/dr69_rebuild_E344.json": "DR69",
 "../E372/water/E185/results_E185.json": "E185", "../E372/water/E185/inputs_frozen.json": "E185_in", "../E372/water/E185/posthoc_E185.json": "E185p", "../E372/water/E186/results_E186.json": "E186", "../E372/water/E186/inputs_frozen.json": "E186_in", "../E372/water/E186/posthoc_E186.json": "E186p", "../E372/water/E187/results_E187.json": "E187", "../E372/water/E187/inputs_frozen.json": "E187_in",
 "../E374/p10/E188/results_E188.json": "E188", "../E374/p10/E188/inputs_frozen.json": "E188_in", "../E374/p10/E188/knockon_results.json": "E188k", "../E366/run_P10/results_E195_P10.json": "E195", "../E366/run_P10/inputs_frozen.json": "E195_in", "../E372/e196_p10/results_E196.json": "E196", "../E369/sb_P10/E132/results_E132.json": "E132", "../E369/sb_P10/E141/results_E141.json": "E141",
 "../E370/sb_fix/E143/variants_E143.json": "E143v", "../E189/results_E189.json": "E189", "../E375/P/E069/e069_heat_out.json": "e069_heat", "../E375/P/E069/e069_explore_out.json": "e069_explore"}
def swap(s):
    for a, b in MAP.items(): s = s.replace(a, T + b + ".json")
    return s
rep('REV = "FU"', 'REV = "FV"'); rep('date="2026-12-28"); s.checked', 'date="2026-12-28"); s.checked'); rep('E-484 AI checks; safety gate not yet passed (DR-25)', 'E-485 AI checks; safety gate not yet passed (DR-25)')
rep('"Build and start-up sheet D-801; spine flies as three pieces (E-484)")', '"Build and start-up sheet D-801; spine flies as three pieces (E-484)"), ("FV", "2026-12-28", "Per-room tables on the refitted crop plan; G3 essential feeders 500 A (E-485)")')
i = src.index('E475 = json.load(open("../E475/results_E475.json"))'); src = src[:i] + f'NEWH["{NEW}"] = (180, "OI-591")\n' + src[i:]; n += 1
# HOLD 173 resolved where it was shown; the running load keeps its own hold on D-200 and D-311
RES = 'resolved_new(sh, "' + OLD + '", "(E-485, DR-199): refitted plan on 15 sheets"); sh.t(11.75, 10.47, "per-room figures: refitted crop plan (E-482, E-485)", size=6, role="ref", va="center", src=["E-485"])\n'
RUN = 'resolved_new(sh, "' + OLD + '", "(E-485, DR-199): refitted plan on 15 sheets"); sh.hold(11.75, 10.47, "' + NEW + '", "OI-591"); sh.t(12.32, 10.47, "running loads only; other per-room figures: refitted crop plan (E-482, E-485)", size=6, role="ref", va="center", src=["E-485"])\n'
for a, b in (('save(sh, "D-200_', RUN), ('save(sh, "D-310_', RES), ('save(sh, "D-410_', RES)): rep(FLAG + a, b + a)
assert FLAG not in src
def section(f, edits, flag=None):
    t = open(f).read()
    if flag: t = edit(t, FLAG, flag)
    for e in edits: t = edit(t, *e)
    g = f.replace("_ft.py", "_fv.py") if f.endswith("_ft.py") else f.replace(".py", "_fv.py"); open(g, "w").write(swap(t)); rep(f'exec(open("{f}").read())', f'exec(open("{g}").read())')
section("d205_section_eu_ft.py", [('s150 = ["E-150", "E-340"]; s151 = ["E-151", "E-340"]', 's150 = ["E-150", "E-485"]; s151 = ["E-151", "E-485"]'), ('src_rows=[s179 + ["E-344"]] * 5', 'src_rows=[s179 + ["E-485"]] * 5'), ('(DR-68, DR-69, E-344)"', '(DR-68, DR-69, E-485)"'),
    ('Loads are on the bigger crop plan (DR-87, E-340). The G1 and G2 essential feeders and section converters carry the E-180 freeze case on the bigger plan (E-344, DR-69).", ["E-340", "E-344", "DR-69"])', 'Loads are on the refitted crop plan (DR-87, E-482, E-485). The G1 and G2 essential feeders and section converters carry the E-180 freeze case (DR-69).", ["E-482", "E-485", "DR-69"])')], RES)
section("d302_section_fm_ft.py", [('_s6 = ["E-186"]; _s6d = ["E-186", "DR-72"]', '_s6 = ["E-186", "E-485"]; _s6d = ["E-186", "DR-72", "E-485"]'),
    ('These ranges are on the earlier crop basis; on the DR-87 plan E-217 gives about 1.1 to 2.2 t over 500 d (IR-14, D-610), to be re-sized with HOLD 154 (R-06).', 'The range is on the refitted crop plan (E-485). E-217 made a separate, higher estimate, 1.1 to 2.2 t over 500 d (IR-14, D-610).')], RES)
section("d311_section_ey_ft.py", [('_s8 = ["E-188"]; _s8d = ["E-188", "DR-73"]', '_s8 = ["E-188", "E-485"]; _s8d = ["E-188", "DR-73", "E-485"]'), ('_s9 = ["E-189"]', '_s9 = ["E-189", "E-485"]'),
    ('f"Air flow is set by the heat: the coil', 'f"Air flow is set by the heat, except in G1, where the fans run a little faster to keep 0.20 m/s over the plants (E-482). The coil'),
    ('keypos=(0.45, 1.15), keycols=3, keycolw=3.4)', 'holdpos=(11.0, 3.45), holdw=[0.6, 4.3, 0.7], keypos=(0.45, 1.15), keycols=3, keycolw=3.4)')], RUN)
section("d321_section_ew_ft.py", [('_s5 = ["E-195", "E-366"]', '_s5 = ["E-195", "E-485"]')], RES)
section("d301_section_ew.py", [('_s = ["E-185"]; _sd = ["E-185", "DR-71"]', '_s = ["E-185", "E-485"]; _sd = ["E-185", "DR-71", "E-485"]'), ('would add 2,290 kg/d, about 40 times crew use.', 'would add 2,461 kg/d, about 43 times crew use.'), ('9.4 d at 98% recovery, about 2 d at 90% (HOLD 36)', '8.8 d at 98% recovery, about 2.1 d at 90% (HOLD 36)'), ('sh.t(1.95, 8.7, "3 mm bore", size=6, ha="center", va="top"', 'sh.t(1.5, 8.7, "3 mm bore", size=6, ha="center", va="top"')])
rep('sh.t(_mid + 5.63 * _PS, _ycx + _Rm * _PS + 0.05, "XO", size=6, ha="center", weight="bold"', 'sh.t(_mid + 5.63 * _PS, _ycx + _Rm * _PS + 0.02, "XO", size=6, ha="center", weight="bold"')
# source labels of the tables that changed
rep('f0(m["transp_kg_d"]), f2(m["o2_kg_d"]))); src.append(["E-049", "E-058", "E-062"])', 'f0(m["transp_kg_d"]), f2(m["o2_kg_d"]))); src.append(["E-049", "E-058", "E-062", "E-485"])')
rep('f1(m["target_kW"]))); src.append(["E-049", "E-058", "E-062"])', 'f1(m["target_kW"]))); src.append(["E-049", "E-058", "E-062", "E-485"])')
rep('f1(m["lit_area_m2"]))); src.append(["E-340", "C-253"])', 'f1(m["lit_area_m2"]))); src.append(["E-485", "C-253"])')
rep('f2(m["o2_kg_d"]))); src.append(["E-049", "E-057", "E-058", "E-062"])', 'f2(m["o2_kg_d"]))); src.append(["E-049", "E-057", "E-058", "E-062", "E-485"])')
rep('src.append(["E-340", "E-062", "E-366"])', 'src.append(["E-485", "E-062"])'); rep('src_rows=[["E-062", "E-340"]] * 4', 'src_rows=[["E-062", "E-485"]] * 4')
rep('src_rows=[["E-132", "E-369"]] * 4', 'src_rows=[["E-132", "E-485"]] * 4'); rep('title="Workload per room (screen E-132; bigger crop plan, E-369)"', 'title="Workload per room (E-132; trays on the racks, E-485)"')
rep('src_rows=[["E-141", "E-369"]] * 4', 'src_rows=[["E-141", "E-485"]] * 4'); rep('title="Upper tier blocks and tray elevators (E-141, E-369)"', 'title="Upper tier blocks and tray elevators (E-141, E-485)"')
rep('src_rows=[["E-143", "E-370"]] * 3 + [["E-132", "E-369"]]', 'src_rows=[["E-143", "E-485"]] * 3 + [["E-132", "E-485"]]'); rep('(catalog masses, E-143; bigger crop plan, E-370)', '(catalog masses, E-143; per lit crop area, E-485)')
rep('src_rows=[["E-069", "E-375"]] * len(rows', 'src_rows=[["E-069", "E-485"]] * len(rows')
# hand-typed notes brought up to date
rep('The radiator, about 767 to 1,390 m2, was scaled from E-060 at the earlier 297.5 kW peak and is not yet rescaled.', 'The radiator, about 813 to 1,473 m2, is E-060 scaled to this peak (E-485).')
rep('("Bigger crop plan (DR-87): lighting 127.1 kW, design 283.4 kW (E-213); this table stays on the earlier basis until re-sized (D-005).", ["E-213"])', '("The module table is on the crop plan of DR-87 as refitted to the racks (E-482, E-485).", ["DR-87", "E-482", "E-485"])')
rep('running 45% to 80% of it, a start at most 197 A per feeder, bus restart about 720 A (relay 1,600 A), all heaters at once 9.3% of one-out plant;', 'running 46% to 80% of it, a start at most 220 A per feeder, bus restart about 754 A (relay 1,600 A), all heaters at once 9.9% of one-out plant;')
rep('would be about 702 A on one feeder (E-063 figure, corrected in E-064).", ["E-063", "E-064", "E-150", "E-340"])', 'would be about 796 A on one feeder (E-485).", ["E-063", "E-064", "E-150", "E-485"])')
rep('leave 5.7 to 15.7 kW against 22.4 to 60.2 kW of remaining capacity (D-320, E-195)', 'leave 5.5 to 16.7 kW against 21.8 to 63.7 kW of remaining capacity (D-320, E-485)')
src = swap(src); left = [x for x in re.findall(r"\.\./E(?:340|344|366|369|372|374)/[^\"']+\.json", src) if x in MAP]; assert not left, left
open("draw_fv.py", "w").write(src); print("edits", n)
