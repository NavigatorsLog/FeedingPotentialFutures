"""Rev FX to Rev FY (E-491 to E-501, DR-202): new sheet D-802, soil cover, deck and beds; freeze holds say what the soil does; wider beds; whole-base mass with the Moon's deck."""
DAY = "2026-12-29"; n = 0
src = open("draw_fx.py", encoding="utf-8").read()
def edit(s, a, b, count=1):
    global n
    assert s.count(a) == count, (a[:140], s.count(a)); n += 1; return s.replace(a, b)
def rep(a, b, count=1):
    global src; src = edit(src, a, b, count)
rep('REV = "FX"', 'REV = "FY"'); rep('E-490 AI checks; safety gate not yet passed (DR-25)', 'E-501 AI checks; safety gate not yet passed (DR-25)')
rep('("D-801", "Build and start-up sequence")]', '("D-801", "Build and start-up sequence"), ("D-802", "Soil cover, deck and beds (Moon and Mars)")]')
rep('commons condensate; whole-base mass (E-489, E-490)")', 'commons condensate; whole-base mass (E-489, E-490)"), ("FY", "' + DAY + '", "New sheet D-802: soil, deck on the Moon, wider beds; what the soil does to the freeze holds (E-491 to E-501)")')
H = "Soil deck on the Moon: post feet, edges, dust, setting it by robot (E-501)"
i = src.index('R487 = json.load(open("../E487/results_E487.json"))'); src = src[:i] + 'NEWH["' + H + '"] = (185, "OI-601")\n' + src[i:]; n += 1
# D-400
rep('Insulation goes on after landing, before the regolith cover.', 'Insulation goes on before the soil (D-802).')
rep('the Moon holds above 5 degC for " + f"{min(_h401m):.0f}" + " to " + f"{max(_h401m):.0f}" + " h, Mars with 50 mm aerogel " + f"{min(_h401a):.1f}" + " to " + f"{max(_h401a):.1f}" + " h (E-486, E-490; "', 'the Moon holds above 5 degC for " + f"{min(_H501):.0f}" + " to " + f"{max(_H501):.0f}" + " h under its soil, Mars about 12 h; before it " + f"{min(_B501):.0f}" + " to " + f"{max(_B501):.0f}" + " and " + f"{min(_h401a):.1f}" + " to " + f"{max(_h401a):.1f}" + " h (D-802; "')
i = src.index('R487 = json.load(open("../E487/results_E487.json"))'); src = src[:i] + '_W501 = json.load(open("../E501/results_E501.json"))["ways"]["P-P 5 MPa 0.15 m"]["rooms"]; _H501 = [v["settled_h"] for v in _W501.values()]; _B501 = [v["start_hold_h"] for v in _W501.values()]\n' + src[i:]; n += 1
# D-401, D-403: point to the sheet
rep('sh.t(bx - 0.55, by + 0.48, "under regolith cover (D-610)", size=6, role="ref", in_symbol=True)\nfor i, _m in enumerate(("C1", "G2", "G4")): sh.sym("box", bx - 0.75 + i * 0.6, by + 0.21, tag=_m', 'sh.t(bx - 0.55, by + 0.48, "under 0.5 m of soil on a deck (D-802)", size=6, role="ref", in_symbol=True)\nfor i, _m in enumerate(("C1", "G2", "G4")): sh.sym("box", bx - 0.75 + i * 0.6, by + 0.21, tag=_m')
rep('exec(open("d801_section_fx.py").read())\n', 'exec(open("d801_section_fy.py").read())\nexec(open("d802_section_fy.py").read())\n')
rep('exec(open("d205_section_fx.py").read())', 'exec(open("d205_section_fy.py").read())')
open("draw_fy.py", "w", encoding="utf-8").write(src)
s = open("d801_section_fx.py", encoding="utf-8").read()
s = edit(s, '("The same cover as a mound"', '("Soil for beds 6 m wide", "102 m3, 153 t", "14 more days: 283 at the middle guess, not 269 (E-501)"), ("The same cover as a mound"')
s = edit(s, '[1.95, 1.4, 3.75], src_rows=[_e] * 5', '[1.95, 1.4, 3.75], src_rows=[_e, ["E-501"], _e, _e, _e, _e]')
s = edit(s, 'sh.t(_rx + 0.55, y - 0.14, "soil bags", size=6, role="ref", va="center")', 'sh.t(_rx + 0.55, y - 0.14, "soil bags: see D-802", size=6, role="ref", va="center")')
s = edit(s, 'ground support: rooms on packed beds, corridor on stands 2.13 m high (planning)', 'rooms on packed beds (D-802), corridor on stands 2.13 m high (planning)')
s = edit(s, '("Whether this fits before the crew launches is not settled:', '("Fill soil on both sides of a room together; never one side more than 0.5 m ahead (D-802).", ["E-498", "E-499"]),\n  ("Whether this fits before the crew launches is not settled:')
open("d801_section_fy.py", "w", encoding="utf-8").write(s)
s = open("d205_section_fx.py", encoding="utf-8").read(); import re
s = edit(s, '("Whole base, all weighed lines, Moon (E-489)", "{:.0f} to {:.0f}".format(*R489["totals"]["moon"]["total_t"]))', '("Whole base, all weighed lines, Moon (E-489, E-501)", "{:.0f} to {:.0f}".format(*json.load(open("../E501/results_post_E501.json"))["moon_total_t"]))')
open("d205_section_fy.py", "w", encoding="utf-8").write(s); print("edits", n)
