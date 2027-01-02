"""Rev GZ to Rev HA (E-569): new sheet D-430 (way under the floor of a growth room, heater and freeze safety inside); D-340 (sizes of the inside loop), D-320 (tank sizes), D-321 (where the nitrogen leaves), D-418, D-514 (lamps under the floor), D-803 (89 water panels, two covers); D-205 register v1.31. AI safety gate not yet passed; human review required (DR-25)."""
import json, re
DAY = "2027-01-02"; n = 0; src = open("draw_gz.py", encoding="utf-8").read()
def edit(s, a, b, count=1):
    global n
    assert s.count(a) == count, (a[:140], s.count(a)); n += 1; return s.replace(a, b)
def rep(a, b, count=1):
    global src; src = edit(src, a, b, count)
def sec(old, new, edits):
    s = open(old, encoding="utf-8").read()
    for a, b in edits: s = edit(s, a, b)
    open(new, "w", encoding="utf-8").write(s); rep(f'exec(open("{old}").read())', f'exec(open("{new}").read())')
rep('REV = "GZ"', 'REV = "HA"'); rep('s.checked = "E-568 AI checks;', 's.checked = "E-569 AI checks;')
i = src.index('("GZ", "2027-01-02", "'); j = src.index('")', i) + 2; n += 1; src = src[:j] + f', ("HA", "{DAY}", "Growth rooms: two stairs under the floor and the safety things that were in no picture, new sheet D-430: warm panels, drain tanks, small safety tanks, valves, handles; D-205, D-320, D-321, D-340, D-418, D-514, D-803 follow (E-569)")' + src[j:]
rep('("D-429", "Cables, sensors and lamps of the commons")', '("D-429", "Cables, sensors and lamps of the commons"), ("D-430", "Way under the growth room floor")')
k = 'NEWH["Commons: makers and trial of sensors, lamps and sockets; safety boards and signal cables between rooms (E-567)"] = (210, "OI-652");'; rep(k, k + ' NEWH["Growth rooms: trial of way down, warm panels and freeze valves; the rest of the missing things (E-569)"] = (211, "OI-655");')
s5 = open("d205_section_gz.py", encoding="utf-8").read(); s5 = edit(s5, "register v1.30", "register v1.31", s5.count("register v1.30")); s5 = edit(s5, "../E568/register_total.json", "../E569/register_total.json", s5.count("../E568/register_total.json")); open("d205_section_ha.py", "w", encoding="utf-8").write(s5); rep('exec(open("d205_section_gz.py").read())', 'exec(open("d205_section_ha.py").read())')
# D-340: the loop inside the room has sizes now
rep('y = sh.table(11.0, 10.0, ["Item", "Value"], rows, [4.1, 1.2], src_rows=[["E-069", "E-485"]] * 2 + [["E-511"]] * 4','y = sh.table(11.0, 10.26, ["Item", "Value"], rows, [4.1, 1.2], src_rows=[["E-069", "E-485"]] * 2 + [["E-511"]] * 4')
rep('yn = notes(sh, 11.0, y - 0.35, [\n  ("Heat comes from methane burned in stored oxygen;','yn = notes(sh, 11.0, y - 0.24, [\n  ("Heat comes from methane burned in stored oxygen;')
rep('sh.t(7.15, 4.32, "RP-Gn sits at tray level, above HX-HL-Gn: thermosiphon, no pump.", size=6, role="ref")', 'sh.t(7.15, 4.32, "RP-Gn: two panels behind the wall racks; thermosiphon, no pump (D-430).", size=6, role="ref")')
rep('("Moon: methane and oxygen meet the limit with margin; both gases are carried from Earth.", ["E-069"]),', '("Moon: methane and oxygen meet the limit with margin; both gases are carried from Earth.", ["E-069"]),\n  ("Inside the room (E-569, D-430): two panels, each 11.0 x 0.72 m on Mars, a quarter of that on the Moon; 74 L of 50% glycol. By a sum it runs by weight alone; HOLD 56 stays. CMB-Gn is at the shell, or it would freeze.", ["E-569"]),')
# D-320: sizes of the small tanks
k = 'discharge to closed catch tank TK-CT-Gn, not the room.'; rep(k, k + ' TK-CW-Gn 12 L (needs 7 to 10: swelling, 3% spare before LS trips, gas cushion 120 to 225 kPa), TK-CT-Gn 19 L, emptied by hand; places: D-430 (E-569).')
sec("d321_section_gv.py", "d321_section_ha.py", [('"vent outlet, return-air inlet")', '"vent outlet, under the floor")'), ("so the outlet sits at the room's return-air inlet, at least 1.7 m from any work or walk position (E-243).", "so the outlet lies under the floor, 2.5 m to the side of the middle and 2 m from the lane, at least 1.7 m from any work or walk position (E-243, D-430; until E-569 it was put at the air inlet of the cooler, where people walk past).")])
sec("d803_section_gt.py", "d803_section_ha.py", [('("Freeze-water panels, 91 to a room, hang between beams.', '("Freeze-water panels, 89 to a room, hang between beams; two more made room for covers 0.66 x 0.94 in the aisle, 4 m before and 5 m behind the middle, each over a stair to the space below (D-430, E-569).')])
sec("d514_section_gy.py", "d514_section_ha.py", [("107 escape lamps 38 W;", "131 escape lamps 46 W;")])
sec("d418_section_gy.py", "d418_section_ha.py", [('sh.t(_kx, _ky - .53,', 'sh.t(_kx, _ky - 1.52, "Six more lamps hang under the floor of each\\ngrowth room, over its two lanes (D-430).", size=6, va="top", role="ref", src=["E-569"]); sh.t(_kx, _ky - .53,')])
i = src.index('exec(open("d429_section_gy.py").read())'); n += 1; j = i + len('exec(open("d429_section_gy.py").read())'); src = src[:j] + '\nexec(open("d430_section_ha.py").read())' + src[j:]
open("draw_ha.py", "w", encoding="utf-8").write(src); print(n, "edits")
