"""Rev FY to Rev FZ (E-502 to E-504, DR-203): new sheet D-803, floor structure and air ducts; sized structure replaces the flat charge."""
DAY = "2026-12-29"; n = 0
src = open("draw_fy.py", encoding="utf-8").read()
def edit(s, a, b, count=1):
    global n
    assert s.count(a) == count, (a[:140], s.count(a)); n += 1; return s.replace(a, b)
def rep(a, b, count=1):
    global src; src = edit(src, a, b, count)
rep('REV = "FY"', 'REV = "FZ"'); rep('E-501 AI checks; safety gate not yet passed (DR-25)', 'E-505 AI checks; safety gate not yet passed (DR-25)')
rep('("D-802", "Soil cover, deck and beds (Moon and Mars)")]', '("D-802", "Soil cover, deck and beds (Moon and Mars)"), ("D-803", "Floor structure and air ducts")]')
rep('what the soil does to the freeze holds (E-491 to E-501)")', 'what the soil does to the freeze holds (E-491 to E-501)"), ("FZ", "' + DAY + '", "New sheet D-803: floor, racks and frames sized, air ducts placed (E-502 to E-505)")')
H = "Floor, racks, door frames: review, flight shaking, ride in the ship (E-503)"
i = src.index('R487 = json.load(open("../E487/results_E487.json"))'); src = src[:i] + 'NEWH["' + H + '"] = (186, "OI-598")\nR503a = json.load(open("../E503/results_E503.json"))\n' + src[i:]; n += 1
rep('("Vessel structure, at 13.4 kg/m3 (t ESM)", f1(V["vessel_charge_t_dr44"]), "DR-44")', '("Vessel structure, sized (t; was 52.3 at 13.4 kg/m3)", "{:.0f} to {:.0f}".format(*R503a["R3"]["structure_total_t"]), "E-503")')
rep('Its structure is charged at 13.4 kg/m3 (DR-44) until floors and frames are sized; the sized shells alone are', 'Floors, frames and racks are sized on D-803; the shells alone are')
rep('exec(open("d802_section_fy.py").read())\n', 'exec(open("d802_section_fy.py").read())\nexec(open("d803_section_fz.py").read())\n'); rep('exec(open("d205_section_fy.py").read())', 'exec(open("d205_section_fz.py").read())')
open("draw_fz.py", "w", encoding="utf-8").write(src)
s = open("d205_section_fy.py", encoding="utf-8").read()
s = edit(s, '("Whole base, all weighed lines, Moon (E-489, E-501)", "{:.0f} to {:.0f}".format(*json.load(open("../E501/results_post_E501.json"))["moon_total_t"]))', '("Whole base, all weighed lines, Moon (E-489 to E-505)", "{:.0f} to {:.0f}".format(*json.load(open("../E505/results_E505.json"))["new_base_t"]["Moon"]))')
s = edit(s, '("Whole base, all weighed lines, Mars (E-489)", "{:.0f} to {:.0f}".format(*R489["totals"]["mars"]["total_t"]))', '("Whole base, all weighed lines, Mars (E-489 to E-505)", "{:.0f} to {:.0f}".format(*json.load(open("../E505/results_E505.json"))["new_base_t"]["Mars"]))')
open("d205_section_fz.py", "w", encoding="utf-8").write(s); print("edits", n)
