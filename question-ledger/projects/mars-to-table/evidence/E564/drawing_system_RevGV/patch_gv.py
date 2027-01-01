"""Rev GU to Rev GV (E-564): new sheet D-427 (cooling water of the lamps); D-311 (jet in place of the mixing valve, hold closed), D-320, D-321, D-807, D-205 changed. AI safety gate not yet passed; human review required (DR-25)."""
import json, re
DAY = "2027-01-01"; n = 0; src = open("draw_gu.py", encoding="utf-8").read()
def edit(s, a, b, count=1):
    global n
    assert s.count(a) == count, (a[:140], s.count(a)); n += 1; return s.replace(a, b)
def rep(a, b, count=1):
    global src; src = edit(src, a, b, count)
rep('REV = "GU"', 'REV = "GV"'); rep('s.checked = "E-563 AI checks;', 's.checked = "E-564 AI checks;')
i = src.index('("GU", "2027-01-01", "'); j = src.index('")', i) + 2; n += 1; src = src[:j] + f', ("GV", "{DAY}", "Cooling water of the lamps, new sheet D-427: all lamps cooled, jets in place of mixing valves, pipes laid in all four rooms; D-311, D-320, D-321, D-807 follow (E-564)")' + src[j:]
rep('("D-426", "How a person reaches high things in a growth room")', '("D-426", "How a person reaches high things in a growth room"), ("D-427", "Cooling water of the lamps")')
CP = "Growth rooms: cooling pipes of the lamps, CW-Gn-15 to CW-Gn-18, not laid yet (E-563)"; NEW = "Growth rooms: trial of jet, self-acting valve and one cooled lamp; makers; nitrogen push through the lamp pipes (E-564)"
k = f'NEWH["{CP}"] = (207, "OI-645");'; rep(k, k + f' NEWH["{NEW}"] = (208, "OI-647");')
rep('exec(open("d426_section_gu.py").read())', 'exec(open("d426_section_gu.py").read())\nexec(open("d427_section_gv.py").read())')
# D-311: the branch as it works now
s = open("d311_section_gu.py", encoding="utf-8").read(); s = edit(s, f'sh.hold(8.20, 7.90, "{CP}", "OI-645")', f'resolved_new(sh, "{CP}", "(E-564): laid in all four rooms, see D-427")')
s = edit(s, 'sh.line("CW", [(1.3, 8.6), (2.7, 8.6)], "CW-Gn-15", label_pos=(2.0, 8.65))', 'sh.line("CW", [(1.3, 8.6), (1.84, 8.6)], "CW-Gn-15", show_label=False); sh.line("CW", [(2.06, 8.6), (2.62, 8.6)], "CW-Gn-15", show_label=False)')
s = edit(s, 'sh.sym("control_valve", 2.81, 8.6, tag="TCV-Gn-119", tag_pos=None); sh.t(2.81, 9.05, "TCV-Gn-119", size=6, weight="bold", ha="center", role="tag"); sh.t(2.6, 8.3, "mixing", size=6, ha="right", va="center", role="ref")', 'sh.sym("control_valve", 1.95, 8.6, tag="TCV-Gn-119", tag_pos=None); sh.t(1.95, 9.05, "TCV-Gn-119", size=6, weight="bold", ha="center", role="tag"); sh.t(1.95, 8.40, "self-acting", size=6, ha="center", va="center", role="ref"); _pj = __import__("matplotlib.patches", fromlist=["Polygon"]).Polygon; sh.ax.add_patch(_pj([(2.62, 8.52), (2.62, 8.68), (2.95, 8.62), (2.95, 8.58)], fc="#fff", ec="k", lw=.8, zorder=7)); sh.ax.add_patch(_pj([(2.70, 8.74), (2.70, 8.46), (3.00, 8.54), (3.18, 8.54), (3.45, 8.48), (3.45, 8.72), (3.18, 8.66), (3.00, 8.66)], fc="#eef1f4", ec="k", lw=.9, zorder=5)); sh.t(3.07, 8.80, "jet", size=6, weight="bold", ha="center", role="ref", src=["E-564"])')
s = edit(s, 'sh.line("CW", [(2.92, 8.6), (4.4, 8.6)], "CW-Gn-15", show_label=False)', 'sh.line("CW", [(3.45, 8.6), (4.4, 8.6)], "CW-Gn-15", label_pos=(3.95, 8.44))')
s = edit(s, 'sh.t(5.6, 8.66, "HX-Gn-L cold plates"', 'sh.t(5.6, 8.66, "HX-Gn-L cold bars"'); s = edit(s, '"on half the LED-Gn fixtures"', '"A: lamps at the hatch end, B: the rest"')
s = edit(s, 'sh.line("CW", [(2.81, 7.6), (2.81, 8.49)], "CW-Gn-16", show_label=False)', 'sh.line("CW", [(2.81, 7.6), (2.81, 8.47)], "CW-Gn-16", show_label=False)'); s = edit(s, '"return mixed in"', '"return drawn in"')
s = edit(s, '; sh.line("SIG", [(6.2, 6.4), (6.6, 6.4), (6.6, 7.1), (3.2, 7.1), (3.2, 8.82), (2.92, 8.82)], arrow=False)', '; sh.t(6.3, 6.4, "watches and warns; the valve needs no signal (E-564)", size=6, va="center", role="ref", src=["E-564"])')
s = edit(s, '("Heat path (DR-73): cold plates take 30% of LED power straight into the room\'s coolant half loops;', '("Heat path (DR-73): cold plates take 30% of LED power straight into the room\'s coolant half loops (32 to 45% by E-564, with a bar behind every lamp: D-427);'); s = edit(s, '("Cold-plate coolant", "19 degC or warmer at TT-Gn-120")', '("Cold-plate coolant", "19 degC or warmer at TT-Gn-120, or shut (D-427)")')
open("d311_section_gv.py", "w", encoding="utf-8").write(s); rep('exec(open("d311_section_gu.py").read())', 'exec(open("d311_section_gv.py").read())')
# D-320, D-321, D-807, D-205
rep('held at 19 degC or warmer by a mixing valve (D-311, E-188).', 'held at 19 degC or warmer by a jet and a self-acting valve (D-427, E-564).')
s = open("d321_section_ew_fv.py", encoding="utf-8").read(); s = edit(s, "The LED cold plates stay at 19 degC or warmer through their mixing valve (D-311).", "The LED cold plates stay at 19 degC or warmer through a jet with a self-acting valve; its nozzle takes 16% of the flow and 0.05 to 0.13 kW a room (D-427, E-564).")
open("d321_section_gv.py", "w", encoding="utf-8").write(s); rep('exec(open("d321_section_ew_fv.py").read())', 'exec(open("d321_section_gv.py").read())')
s = open("d807_section_gk.py", encoding="utf-8").read(); s = edit(s, '("J13", "Lamp cold plates", "13")', '("J13", "Lamp cold plates: now unions, D-427", "13")'); open("d807_section_gv.py", "w", encoding="utf-8").write(s); rep('exec(open("d807_section_gk.py").read())', 'exec(open("d807_section_gv.py").read())')
s5 = open("d205_section_gu.py", encoding="utf-8").read(); s5 = edit(s5, "register v1.26", "register v1.27", s5.count("register v1.26")); s5 = edit(s5, "../E563/register_total.json", "../E564/register_total.json", s5.count("../E563/register_total.json")); open("d205_section_gv.py", "w", encoding="utf-8").write(s5); rep('exec(open("d205_section_gu.py").read())', 'exec(open("d205_section_gv.py").read())')
open("draw_gv.py", "w", encoding="utf-8").write(src); print(n, "edits")
