"""Rev GT to Rev GU (E-563): new sheet D-426 (how a person reaches the high things of a growth room); D-424 (plugs moved, hold closed), D-200, D-620, D-414, D-311, D-205 changed. AI safety gate not yet passed; human review required (DR-25)."""
import json, re
DAY = "2027-01-01"; n = 0; src = open("draw_gt.py", encoding="utf-8").read()
def edit(s, a, b, count=1):
    global n
    assert s.count(a) == count, (a[:140], s.count(a)); n += 1; return s.replace(a, b)
def rep(a, b, count=1):
    global src; src = edit(src, a, b, count)
rep('REV = "GT"', 'REV = "GU"'); rep('s.checked = "E-562 AI checks;', 's.checked = "E-563 AI checks;')
i = src.index('("GT", "2027-01-01", "'); j = src.index('")', i) + 2; n += 1; src = src[:j] + f', ("GU", "{DAY}", "How a person reaches the high things of a growth room, new sheet D-426; lamp drivers in the right-hand cabinet, plugs brought down, mist valve in its pipe on D-424 (E-563)")' + src[j:]
rep('("D-425", "What holds the pipes of a growth room")', '("D-425", "What holds the pipes of a growth room"), ("D-426", "How a person reaches high things in a growth room")')
OLD = "Growth rooms: a way to reach lamps, trays and sensors 2.2 to 4.6 m above the floor (E-561)"; CP = "Growth rooms: cooling pipes of the lamps, CW-Gn-15 to CW-Gn-18, not laid yet (E-563)"
k = 'NEWH["Growth rooms: makers and tests of clamps, sleeves and hoses; shaking in flight; rods of the air ducts (E-562)"] = (205, "OI-644");'; rep(k, k + f' NEWH["Growth rooms: trials with people on steps, pole and jaws; makers; cold wall and arc watch of the lamp drivers (E-563)"] = (206, "OI-646"); NEWH["{CP}"] = (207, "OI-645");')
rep('exec(open("d425_section_gt.py").read())', 'exec(open("d425_section_gt.py").read())\nexec(open("d426_section_gu.py").read())')
# D-424: the plugs that moved, the hold that closes
s = open("d424_section_gs.py", encoding="utf-8").read()
s = edit(s, '_L61 = json.load(open("../E561/layout.json"))', '_L61 = json.load(open("../E563/layout_GU.json"))'); s = edit(s, 'valve and machine (E-561). G1 to G4 alike.', 'valve and machine (E-561, E-563). Drawn for G1; the valves at the hatch are mirrored in G2 and G4.')
s = edit(s, f'sh.hold(9.0, 4.42, "{OLD}", "OI-643")', f'resolved_new(sh, "{OLD}", "(E-563): plugs brought down, steps, pole; see D-426")')
s = edit(s, '("No sheet and no model had these cables before Rev GS, and no total had their heat: D-200.", _e61)', '("The lamp drivers sit in the right-hand cabinet, so lamp cables carry their output, up to 108 V: at most 2.7% is lost on the way. Who reaches which plug: D-426.", ["E-563", "D-426"])')
s = edit(s, """("Ends higher than a hand reaches from the floor", f"{len(_F61['R8_above_2.2_m'])} places")""", '("Ends above 2.2; all reached with step or pole (D-426)", "5 places; 13 before E-563")')
open("d424_section_gu.py", "w", encoding="utf-8").write(s); rep('exec(open("d424_section_gs.py").read())', 'exec(open("d424_section_gu.py").read())')
# D-200, D-620, D-414, D-311
rep('LED drivers have their own over-temperature cutouts (E-073, D-620).', 'LED drivers sit here too, each with its own cutout (E-563, D-426).')
rep('(3.7, "LED driver row")', '(3.7, "LED drivers, D-426")'); rep('each LED driver has its own over-temperature cutout (branch layout drawn with the D-200 update, OI-164).", ["E-073"])', 'each LED driver has its own over-temperature cutout. Drivers stand in PNL-Gn; an arc behind one is for its own watch to see (D-426, HOLD 206; OI-164).", ["E-073", "E-563"])')
rep('"The drive rides the lift, so it is mended at 0.90 m. An empty tray pushed in"', '"Hook drive: rides the lift, mended at 0.90 m. Lift motor: at the mast foot (E-563). An empty tray pushed in"')
s = open("d311_section_gd.py", encoding="utf-8").read(); k = 'sh.hold(11.75, 10.47, '
i = s.index('notes(sh, 0.45, yo - 0.3, ['); i2 = s.index('sh.hold(', i); s = s[:i2] + f'sh.hold(8.20, 7.90, "{CP}", "OI-645"); ' + s[i2:]; n += 1
open("d311_section_gu.py", "w", encoding="utf-8").write(s); rep('exec(open("d311_section_gd.py").read())', 'exec(open("d311_section_gu.py").read())')
s5 = open("d205_section_gt.py", encoding="utf-8").read(); s5 = edit(s5, "register v1.25", "register v1.26", s5.count("register v1.25")); s5 = edit(s5, "../E562/register_total.json", "../E563/register_total.json", s5.count("../E562/register_total.json")); open("d205_section_gu.py", "w", encoding="utf-8").write(s5); rep('exec(open("d205_section_gt.py").read())', 'exec(open("d205_section_gu.py").read())')
open("draw_gu.py", "w", encoding="utf-8").write(src); print(n, "edits")
