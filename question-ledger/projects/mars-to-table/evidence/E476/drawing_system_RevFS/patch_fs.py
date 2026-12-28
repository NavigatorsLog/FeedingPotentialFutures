"""Rev FR to Rev FS (E-476, DR-194): escape times at the drawn sizes on D-611 and D-400, the DR-93 rule in place of the
3 minute rule, level 2 for every credited function on D-610, current route margins, and the check named in every title block."""
src = open("draw_fr.py").read(); n = 0
def rep(a, b, count=1):
    global src, n
    assert src.count(a) == count, (a[:100], src.count(a)); src = src.replace(a, b); n += 1
rep('REV = "FR"', 'REV = "FS"'); rep('MH, date="2026-12-18")', 'MH, date="2026-12-28")')
rep('s.checked = "E-245 auto check; safety gate not yet passed (DR-25)"', 's.checked = "E-476 AI checks; safety gate not yet passed (DR-25)"')
A, B = "Openings through floor and ceiling for air in a leak, 0.045 m2 or more per vessel (E-475)", "What crew do in a leak too fast to reach a breathing set: mask or hatch first (E-475)"
rep('= (169, "OI-544")', f'= (169, "OI-544")\nNEWH["{A}"] = (170, "OI-574"); NEWH["{B}"] = (171, "OI-573")\nE475 = json.load(open("../E475/results_E475.json")); T475 = {{k: v["text"] for k, v in E475["times"].items()}}')
rep('("FR", "2026-12-18", "Thermal-mass water UV loop on D-300 (DR-156, E-426)")', '("FR", "2026-12-18", "Thermal-mass water UV loop on D-300 (DR-156, E-426)"), ("FS", "2026-12-28", "Escape times at drawn sizes, DR-93 rule, safety levels: D-611, D-400, D-610 (E-476)")')
# ---- D-611
rep('("", "leave when the panel reserve time falls to 2 min, never later than 3 min after the alarm"),', '("", "at the 0.5 kPa pressure-fall alarm: put on EAN36 sets, leave, and shut the hatch behind you (DR-93); do not wait for the reserve time to run down"),')
rep('("Escape gas", "EAN36 sets are for smoke, CO2 and low O2 in a pressurized cabin, not for depressurization escape at suit pressures: isolate and leave")', '("Escape gas", "EAN36 sets are for smoke, CO2, low O2 and leaving a leaking room (DR-93). They are not pressure suits: they buy time to leave, never time to stay or search")')
rep('_b, [2.0, 8.4], src_rows=[["E-080"]] + [["E-074"]] * 9 +', '_b, [2.0, 8.4], src_rows=[["E-080"]] + [["E-074"]] * 6 + [["DR-93", "E-475"]] * 2 + [["E-074"]] +')
i = src.index('_d = [("25 mm hole", "70", "6"), ("100 mm hole", "4.5", "22")]'); j = src.index('_c = [("Mill", "inerted with CO2')
src = src[:i] + '''_V = E475  # E-476: every time below is read from the E-475 result file
_tr = [(lab, T475[f"{d}mm_growth_room"], T475[f"{d}mm_commons"], T475[f"{d}mm_system"], T475[f"{d}mm_segment"] + tail) for lab, d, tail in (("10 mm hole (spine design, OH-06)", 10, ": sets on at the alarm"), ("25 mm hole", 25, ": leave at once"), ("100 mm hole (beyond design)", 100, ": leave at once"))]
_tr.append(("Rule (DR-93)", "at the 0.5 kPa fall alarm,", "put on EAN36 sets, leave,", "and shut the hatch behind you;", "no set: out before 100 mmHg"))
y = sh.table(0.45, y - 0.45, ["Hole", "Growth room, 520 to 743 m3", "Commons C1, 488 to 697 m3", "Whole base, hatches open, 2,732 to 3,903 m3", "Spine segment, 78 m3"], _tr, [2.05, 1.85, 1.85, 2.6, 2.05], src_rows=[["E-475"]] * 3 + [["DR-93"]], size=6.2, rowh=0.175, title="Minutes to the 100 mmHg escape floor (inspired O2, 34% O2; range over hole shape, heat transfer and air volume; Rev FS)")
''' + src[j:]; n += 1
rep('at least 10 m from any shell, axes end-on (planning); gauges read at a monthly pressure-decay check")', 'at least 10 m from any shell, axes end-on (planning); gauges read and logged once a sol (DR-150), pressure-decay check monthly")')
rep('  ("Planning estimates (not sourced requirements): maximum design pressure, depressurization times, mill inert limit margin. They hold until the tests and the structural design close them.", ["E-074"]),',
    '  ("Planning estimates (not sourced requirements): maximum design pressure, depressurization times, mill inert limit margin. They hold until the tests and the structural design close them.", ["E-074"]),\n  ("Escape times (E-475): the larger air volume is the vessel as drawn on D-400, the smaller takes off 30% for equipment, a planning rule nobody has measured. Air under the floor and above the ceiling only counts if it can reach the room ("  + sh.hold_label("' + A + '", "OI-574") + ").", ["E-475"]),\n  ("A 100 mm hole can empty a room before crew reach the sets at the exit. What to do then is not decided (" + sh.hold_label("' + B + '", "OI-573") + "). No escape has been drilled (DV-162).", ["E-475"]),')
# ---- D-610
rep('EG = json.load(open("e073_escape_gas_out.json"))', 'EG = json.load(open("../E378/new/E073/e073_escape_gas_out.json"))')
rep('margin at least 1.5 on the 24.0 min route)"', 'margin at least 1.5 on the 23.7 min route, D-700)"')
rep('src_rows=[["E-073"]] * 4, size=6.2, rowh=0.175, title="Escape breathing gas', 'src_rows=[["E-073", "E-378"]] * 4, size=6.2, rowh=0.175, title="Escape breathing gas')
rep('("Catastrophic: SF-01, SF-02, SF-04, SF-14, SF-20, SF-21, SF-25, SF-35, SF-36, SF-38 to SF-41, SF-44, SF-45", "integrity level 2 equivalent", "0.001 to 0.01", "6 months"),',
    '("Catastrophic: SF-01, SF-02, SF-04, SF-07, SF-14, SF-19 to SF-21, SF-25, SF-26, SF-28, SF-35, SF-36, SF-38 to SF-42, SF-44 to SF-46", "integrity level 2 equivalent", "0.001 to 0.01", "6 months"),\n      ("Catastrophic, by relay outside SIS-01: SF-09 (arc fault), SF-10 (ground fault), SF-24 (controller watchdog)", "integrity level 2 equivalent", "0.001 to 0.01", "6 months"),')
rep('_i, [5.0, 1.8, 1.6, 1.2], src_rows=[["E-073"]] * 3,', '_i, [5.75, 1.6, 1.6, 0.85], src_rows=[["E-073", "E-476"]] * 2 + [["E-073"]] * 2,')
rep('Targets follow hazard severity; verification by failure-rate analysis is held with the set points.", ["E-073"]),', 'Targets follow hazard severity: every function D-600 credits as an engineered leg against a catastrophic hazard is level 2 (Rev FS, E-476). These are targets; verification by failure-rate analysis is held with the set points.", ["E-073", "E-476"]),')
# ---- D-400
rep('(about 3.8 min to the crew O2 limit, E-134)', '(1.0 to 3.2 min to the escape floor, E-475)')
rep('f1(GR["cyl_len"]), f2(GR["head_depth"])', 'f2(GR["cyl_len"]), f3(GR["head_depth"])'); rep('f1(CM["cyl_len"]), f2(CM["head_depth"])', 'f2(CM["cyl_len"]), f3(CM["head_depth"])')
rep('f1(SPN["len"]), f2(SPN["D"] / 4), f2(SPN["len"] + SPN["D"] / 4)', 'f2(SPN["len"]), f3(SPN["D"] / 4), f2(SPN["len"] + SPN["D"] / 4)')
rep("f1 = lambda v: f\"{v:,.1f}\"", "f3 = lambda v: f\"{v:,.3f}\"; f1 = lambda v: f\"{v:,.1f}\"")
rep('title="Vessel schedule (diameters outside; volumes inside the wall)"', 'title="Vessel schedule (diameters outside; volumes inside the skin, note 3)"')
rep('("Pressurized volume, vessels (m3)", f0(V["vessel_total_m3"]), "E-117")', '("Pressurized volume, vessels (m3)", f0(V["vessel_total_m3"]), "E-333")'); rep('src_rows=[["E-049"], ["E-128"], ["E-034", "E-049"],', 'src_rows=[["E-049"], ["E-333"], ["E-034", "E-049"],')
rep('(DR-40, E-121). Volumes are inside the wall. The crown', '(DR-40, E-121). Volumes are inside the 0.03 m skin; the spine leaves out its end cap (5 m3). The crown')
rep('["E-113", "E-117", "E-121"]),', '["E-113", "E-117", "E-121", "E-333"]),')
rep('f"cylinder {f1(GR[\'cyl_len\'])} m"', 'f"cylinder {f2(GR[\'cyl_len\'])} m"')
rep('it holds the hatch within 1.0 kPa against the 100 mm design hole,', 'it holds the hatch within 1.0 kPa against a 100 mm hole,')
rep('"D-611", "E-077", "E-134"])], w=5.6, size=6.0)', '"D-611", "E-077", "E-475"])], w=5.6, size=6.0)')
rep('Ducts and cable trays run over and beside the upper tier (DR-46)." + (', 'Ducts and cable trays run over and beside the upper tier (DR-46). Openings to the room: " + sh.hold_label("' + A + '", "OI-574") + "." + (')
rep('(f"Baseline volume charge, {f0(V[\'p9_basis_m3\'])} m3 at 9.16 kg/m3 (t)"', '(f"Already in the baseline: {f0(V[\'p9_basis_m3\'])} m3 at 9.16 kg/m3 (t)"')
rep('sh.t(CX + 0.1, fy - 0.3, "underfloor: tanks TK-NS-Gn,", size=6, role="ref"); sh.t(CX + 0.1, fy - 0.43, "TK-CD-Gn, pumps", size=6, role="ref")',
    'sh.t(CX + 0.1, fy - 0.3, "underfloor: tanks TK-NS-Gn,", size=6, role="ref"); sh.t(CX + 0.1, fy - 0.43, "TK-CD-Gn, pumps", size=6, role="ref")\nfor _k in range(4): sh.ax.add_patch(Rectangle((CX - 1.04 + _k * 0.21, fy - 0.40), 0.19, 0.016, fc="#aed6f1", ec="#1f4e79", lw=0.5, zorder=6))   # E-476: water panels 0.5 m wide, schematic\nsh.t(CX - 0.62, fy - 0.53, "TK-TM-Gn", size=6, ha="center", weight="bold", role="tag"); sh.t(CX - 0.62, fy - 0.65, "water panels", size=6, ha="center", role="ref", src=["E-423"])')
open("draw_fs.py", "w").write(src); print("replacements", n)
