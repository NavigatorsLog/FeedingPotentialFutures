"""Rev GR to Rev GS (E-560, E-561): new sheet D-424 (cables and trays of a growth room); D-100, D-200, D-201, D-203, D-204, D-205, D-514 changed. AI safety gate not yet passed; human review required (DR-25)."""
import json, re
DAY = "2027-01-01"; n = 0; src = open("draw_gr.py", encoding="utf-8").read()
def edit(s, a, b, count=1):
    global n
    assert s.count(a) == count, (a[:140], s.count(a)); n += 1; return s.replace(a, b)
def rep(a, b, count=1):
    global src; src = edit(src, a, b, count)
def sec(old, new, *e):
    s = open(old, encoding="utf-8").read()
    for x, y in e: s = edit(s, x, y, s.count(x) or 1)
    open(new, "w", encoding="utf-8").write(s); rep(f'exec(open("{old}").read())', f'exec(open("{new}").read())')
rep('REV = "GR"', 'REV = "GS"'); rep('MH, date="2026-12-31")', f'MH, date="{DAY}")'); rep('s.checked = "E-559 AI checks;', 's.checked = "E-561 AI checks;')
i = src.index('("GR", "2026-12-31", "'); j = src.index('")', i) + 2; n += 1; src = src[:j] + f', ("GS", "{DAY}", "Cables and trays of a growth room, new sheet D-424; the heat in those cables is in the totals of power, heat and light (E-561); lighter walkthrough (E-560)")' + src[j:]
rep('("D-423", "What holds the corridor\'s lines")', '("D-423", "What holds the corridor\'s lines"), ("D-424", "Cables and trays of a growth room")')
k = 'NEWH["Corridor: makers of bellows and seals, strength of the wall plates (E-545, E-558)"] = (75, "OI-636");'; rep(k, k + ' NEWH["Growth rooms: a way to reach lamps, trays and sensors 2.2 to 4.6 m above the floor (E-561)"] = (204, "OI-643");')
rep('exec(open("d423_section_gr.py").read())', 'exec(open("d423_section_gr.py").read())\nexec(open("d424_section_gs.py").read())')
# power, heat and light with the heat of the room cables in them
rep('E39 = json.load(open("../E539/results_E539_A1.json"))', 'E39 = json.load(open("../E561/power_E561.json")); E61 = E39')
rep('_A39 = {b: E557["average_total"][b]["after"] for b in ("moon", "mars")}', '_A39 = {b: E61["total"][b]["average"] for b in ("moon", "mars")}')
rep('f1(E557["worst_hour"][_b]["after"]), "")); src.append(["E-539", "E-557"])', 'f1(E61["R3"][_b]["worst_hour"]), "")); src.append(["E-539", "E-557", "E-561"])')
i = src.index('  (f"All loads adds the harvest cells and commons light'); j = src.index('"E-557"]),', i) + len('"E-557"]),'); n += 1
src = src[:i] + """  (f"All loads adds the harvest cells, commons light, fans, controller and mill (2.3 kW, E-177), corridor, system and D-514 loads, bay heaters, CO2 freezers on Mars and the heat in the room cables (D-424). {E39['R3']['mars']['limit_95']:.0f} kW is allowed: in the six busiest hours freezers and dryer wait and lamps dim by at most {max(E61['lamps_dimmed_kW'].values()):.1f} kW (DR-240).", ["E-539", "E-557", "E-561", "DR-240"]),""" + src[j:]
rep("crop lights dim to about 79 to 82% (E-539); with more out", "crop lights dim to about 77 to 82% (E-561); with more out"); rep("(E-136, E-156, E-539, load-shed plan v9)", "(E-136, E-156, E-561, load-shed plan v10)")
rep('("All loads, average (kW)", _rg(_A39["moon"], 0), "E-539"), ("Crop light, one unit out (%)", _rg(_w39("moon")), "E-539"), ("Crop light, two units out (%)", _rg(_pz("moon", 2)), "E-539"), ("Crop light, one unit left (%)", _rg(_pz("moon", 3)), "E-539")', '("All loads, average (kW)", _rg(_A39["moon"], 0), "E-561"), ("Crop light, one unit out (%)", _rg(_w39("moon")), "E-561"), ("Crop light, two units out (%)", _rg(_pz("moon", 2)), "E-561"), ("Crop light, one unit left (%)", _rg(_pz("moon", 3)), "E-561")')
rep("{f0(_H39['mars']['peak_with_losses'])} kW (E-539)", "{f0(_H39['mars']['peak_with_losses'])} kW (E-561)")
sec("d203_403_section_gl.py", "d203_403_section_gs.py", ('_rg(_A39["mars"]), "E-539")', '_rg(_A39["mars"]), "E-561")'), ("""{E39['R3']['mars']['worst_hour'] - _RP['peak_kW'] + _RC:.1f}", "E-539")""", """{E39['R3']['mars']['worst_hour'] - _RP['peak_kW'] + _RC + E39['all_on_extra_kW']:.1f}", "E-561")"""), ("""{_H39['mars']['radiator_m2'][1]:,.0f}", "E-539")""", """{_H39['mars']['radiator_m2'][1]:,.0f}", "E-561")"""), ("crop lights dim to about 79 to 82%, panel converters inside the base included (E-539)", "crop lights dim to about 77 to 81%, panel converters and cables inside the base included (E-561)"))
sec("d204_section_gq.py", "d204_section_gs.py", ("crop lights to about 79 to 82%", "crop lights to about 77 to 82%"), ("E-539)", "E-561)"))
rep('("Heat to reject, every load (kW)", r1(P10E["heat_kW"]), "E-539"), ("Water an evaporative cooler would use (t/d)", r1(P10E["heat_kW"] * 86400 / 2.43e6), "E-539")', '("Heat to reject, every load (kW)", r1(P10E["heat_kW"]), "E-561"), ("Water an evaporative cooler would use (t/d)", r1(P10E["heat_kW"] * 86400 / 2.43e6), "E-561")')
sec("d407_409_section_gl.py", "d407_409_section_gs.py", ('("Heat to reject, every load (kW)", r1(P10E["heat_kW"]), "E-539")', '("Heat to reject, every load (kW)", r1(P10E["heat_kW"]), "E-561")'), ('" kW (E-138 method, E-539).", ["E-138", "E-539"])', '" kW (E-138 method; loads of E-539 and E-561).", ["E-138", "E-539", "E-561"])'))
s5 = open("d205_section_gr.py", encoding="utf-8").read(); s5 = edit(s5, "register v1.23", "register v1.24", s5.count("register v1.23")); s5 = edit(s5, "../E558/register_total.json", "../E561/register_total.json", s5.count("../E558/register_total.json"))
s5 = edit(s5, '("The same with every load of E-539 (kW / A)", (lambda q: f"{q[\'main_kW\']:.1f} / {q[\'main_A\']:.0f}")(json.load(open("../E539/results_E539_A1.json"))["R7"]))', '("The same with every load of E-561 (kW / A)", (lambda q: f"{q[\'main_kW\']:.1f} / {q[\'main_A\']:.0f}")(E61["R7"]))')
s5 = edit(s5, "Every path from entry to panel stays under 3% (NEC 215.2 note).\", s151 + [\"E-558\"])", "Every path from entry to panel stays under 3% (NEC 215.2 note). Cables behind the growth room panels: D-424.\", s151 + [\"E-558\", \"E-561\"])")
open("d205_section_gs.py", "w", encoding="utf-8").write(s5); rep('exec(open("d205_section_gr.py").read())', 'exec(open("d205_section_gs.py").read())')
s14 = open("d514_section_gr.py", encoding="utf-8").read(); i = s14.index("on Mars the worst hour then leaves under 0.5 kW."); print(s14[i - 120:i + 200]); s14 = edit(s14, "on Mars the worst hour then leaves under 0.5 kW.", "with the heat in the room cables the worst hour goes over what is allowed, so then freezers and dryer wait and lamps dim a little (DR-240)."); s14 = edit(s14, "(Load_shed_plan_v9, addenda 1 to 3)", "(Load_shed_plan_v10)"); open("d514_section_gs.py", "w", encoding="utf-8").write(s14); rep('exec(open("d514_section_gr.py").read())', 'exec(open("d514_section_gs.py").read())')
open("draw_gs.py", "w", encoding="utf-8").write(src); print(n, "edits"); print([m for m in re.findall(r"Breakers are 2-pole.{0,200}", src)][:1])
