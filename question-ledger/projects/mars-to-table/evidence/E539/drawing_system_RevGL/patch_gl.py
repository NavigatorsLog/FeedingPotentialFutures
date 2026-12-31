"""Rev GK to Rev GL (E-539, E-540): power totals with every load, smoke valves, freezers' place."""
DAY = "2026-12-30"; n = 0; src = open("draw_gk.py", encoding="utf-8").read()
def edit(s, a, b, count=1):
    global n
    assert s.count(a) == count, (a[:140], s.count(a)); n += 1; return s.replace(a, b)
def rep(a, b, count=1):
    global src; src = edit(src, a, b, count)
def sec(old, new, *e):
    s = open(old, encoding="utf-8").read()
    for x, y in e: s = edit(s, x, y, s.count(x) or 1)
    open(new, "w", encoding="utf-8").write(s); rep(f'exec(open("{old}").read())', f'exec(open("{new}").read())')
rep('REV = "GK"', 'REV = "GL"'); rep('s.checked = "E-538 AI checks;', 's.checked = "E-540 AI checks;')
i = src.index('("GK", "2026-12-30", "'); j = src.index('")', i) + 2; n += 1; src = src[:j] + f', ("GL", "{DAY}", "Every electrical load counted once: power, heat, light with a reactor out (E-539); tight duct valves also shut on smoke (E-540)")' + src[j:]
# numbers of E-539
a = "r1 = lambda v: f\"{v:.1f}\"\n"
rep(a, a + '''E39 = json.load(open("../E539/results_E539_A1.json")); _T39 = E39["tiers"]; _w39 = lambda b: [100 * _T39[b]["robots_high"][1], 100 * _T39[b]["robots_low"][1]]; _pz = lambda b, k: [100 * _T39[b]["paused_high"][k], 100 * _T39[b]["paused_low"][k]]
_rg = lambda v, d=1: f"{min(v):.{d}f} to {max(v):.{d}f}"; _A39 = {b: E39["total"][b]["average"] for b in ("moon", "mars")}; _H39 = E39["R6"]; _e39 = E39["earth"]
P10E = dict(P10E, heat_kW=_e39["heat"], chiller_kW=_e39["chiller"], condenser_heat_kW=_e39["condenser"], fans_kW=_e39["fans"], unit_capacity_kW=_e39["each"], design_day_kW=_e39["site"])   # E-539
''')
# D-100
rep('''kW peak heat with the DR-82 light schedule, not {f1(PK['peak_connected'])} kW as if every room were lit at once (E-058, E-205, E-340). The radiator, about 813 to 1,473 m2, is E-060 scaled to this peak (E-485).''',
    '''kW of peak heat from rooms and galley on the DR-82 light schedule, and with every load and the losses inside the base {f0(_H39['mars']['peak_with_losses'])} kW (E-539), or {f0(_H39['mars']['all'])} if this loop also cools the converter station (D-204). Radiator, scaled from E-060: about {f0(_H39['moon']['radiator_m2'][0])} to {f0(_H39['mars']['radiator_m2'][1])} m2, with the station {f0(_H39['moon']['radiator_with_station_m2'][0])} to {f0(_H39['mars']['radiator_with_station_m2'][1])}.''')
rep("sheds that module to survival loads on its own sensors, at most 42.6 kW in total (SF-26, C-253), and the food system's own emergency loop TCS-EM with radiator RAD-EM-01 carries that heat without TCS-HAB (D-330, E-064).", "sheds that module to survival loads, at most 42.6 kW in total (SF-26, C-253), and the emergency loop TCS-EM with radiator RAD-EM-01 carries that heat (D-330, E-064).")
rep('["E-060", "C-253", "E-064", "E-058", "E-205", "E-340"]', '["E-060", "C-253", "E-064", "E-205", "E-539"]')
# D-200
rep('''rows.append(("Harvest cells", "", "", "2.6 to 7.7", "2.6 to 7.7", "10.0", "")); src.append(["E-132", "E-133", "E-134"])''',
    '''rows.append(("Harvest cells", "", "", "2.6 to 7.7", "2.6 to 7.7", "10.0", "")); src.append(["E-132", "E-133", "E-134"])
for _b, _n in (("moon", "All loads, Moon"), ("mars", "All loads, Mars")): rows.append((_n, "", "", "", f"{_A39[_b][0]:.0f} to {_A39[_b][1]:.0f}", f1(E39["R3"][_b]["worst_hour"]), "")); src.append(["E-539"])''')
rep('''Target is a lower model expectation and does not drive sizing (C-253).", ["E-058", "C-253", "E-178", "E-340"]),''', '''Target is a lower model expectation and does not drive sizing (C-253).", ["E-058", "C-253", "E-178", "E-340"]),
  (f"All loads adds the harvest cells and what stood beside the total or in none: commons light, fans, controller and mill (2.3 kW, E-177), corridor fan coils, bay heaters, the machines of D-514, fan of FCU-C1, system boards, corridor lights, and the CO2 freezers on Mars. Peak: worst hour of the DR-82 day; {E39['R3']['mars']['limit_95']:.0f} kW is allowed (E-539).", ["E-539"]),''')
rep('(all lights on, BVAD photoperiods, E-058); staggered photoperiods would bring the connected load toward " + f1(TOT["design_kW"] + R3["commons_kW"]) + " kW (E-060, E-340). Non-lighting', '(all lights on, BVAD photoperiods, E-058). Non-lighting')
rep('(C-253). The PNL-C1 load of " + f2(R3["commons_kW"]) + " kW covers the galley, residue loop and mushroom room only; the mill ML-C1, fans FN-C1-02 and FN-C1-03, controller CTL-C1 and commons lighting add about 1.3 kW normal and 1.0 kW essential (E-177); the mill and its dust fan are shed with the lights (DR-67).", ["C-253", "E-340", "E-177", "DR-67"])', '(C-253). The " + f2(R3["commons_kW"]) + " kW of PNL-C1 covers the galley, residue loop and mushroom room only. The mill and its dust fan are shed with the lights (DR-67).", ["C-253", "E-340", "DR-67"])')
rep('  ("Each PNL-Gn is a split-bus panel: the normal section is fed only from MDP-01 and the essential sections only from ESB-01 and ESB-02.", []),\n', '')
rep('Essential section A (ESB-01) carries fan', 'Each PNL-Gn is a split-bus panel: MDP-01 feeds only the normal section, ESB-01 and ESB-02 only the essential ones. Section A (ESB-01) carries fan')
rep('(D-412) are fed from each normal section through CB-PNL-Gn-HV, on top of the non-lighting allowance, which covers air, pumps and controls but not robots; four rooms add 2.6 to 7.7 kW average and 10.0 kW peak, 1.0% to 2.8% of the design total (E-134).', '(D-412) are fed from each normal section through CB-PNL-Gn-HV, beside that allowance (E-134).')
# D-201
rep('("Crop light, one unit out (%)", "80.8 to 82.9", "E-216"), ("Crop light, two units out (%)", "48.8", "E-216"), ("Crop light, one unit left (%)", "13.5", "E-216")]', '("All loads, average (kW)", _rg(_A39["moon"], 0), "E-539"), ("Crop light, one unit out (%)", _rg(_w39("moon")), "E-539"), ("Crop light, two units out (%)", _rg(_pz("moon", 2)), "E-539"), ("Crop light, one unit left (%)", _rg(_pz("moon", 3)), "E-539")]')
rep('("Food system connected design load (kW)", r1(P10["connected_kW"]), "E-339"), ("Survival load, lights off (kW)", "35 to 43", "E-386")', '("Rooms and galley panel, design (kW)", r1(P10["connected_kW"]), "E-339"), ("Survival load, lights off (kW)", "35 to 43", "E-386")')
rep('crop lights dim to about 81 to 83% (E-216); with more out they dim in the set steps in the table. The survival loads on the essential buses are never shed (E-136, E-156, E-200, E-216, Moon load-shed plan v8).", ["E-136", "E-156", "E-200", "E-216"]', 'crop lights dim to about 79 to 82% (E-539); with more out the robots stop and the lights dim in the steps of the table. The survival loads on the essential buses are never shed (E-136, E-156, E-539, load-shed plan v9).", ["E-136", "E-156", "E-539"]')
# D-202
rep('''" kW (E-488). Both count the harvest cells at the top of their range, 7.7 kW (E-134).", ["E-138", "E-339", "E-134"])''', '''" kW (E-539). Both count every load once, the harvest cells at the top of their range (7.7 kW). The energy and solar rows count the crop rooms only.", ["E-138", "E-339", "E-539"])''')
rep('("Site load, design day (kW)", r1(P10E["design_day_kW"]), "E-488")]\nsh.table(11.0, 10.0, ["Item", "Value", "Source"], rows, [3.1, 0.9, 0.7], src_rows=[[r[2]] for r in rows], size=6.2, title="Earth twin power basis")', '("Site load, design day (kW)", r1(P10E["design_day_kW"]), "E-539")]\nsh.table(11.0, 10.0, ["Item", "Value", "Source"], rows, [3.1, 0.9, 0.7], src_rows=[[r[2]] for r in rows], size=6.2, title="Earth twin power basis")')
rep('("Chillers, design day (kW)", r1(P10E["chiller_kW"]), "E-488")', '("Chillers, design day (kW)", r1(P10E["chiller_kW"]), "E-539")')
rep('("Heat to reject, design with harvest (kW)", r1(P10E["heat_kW"]), "E-488"), ("Water an evaporative cooler would use (t/d)", r1(P10E["heat_kW"] * 86400 / 2.43e6), "E-488")]', '("Heat to reject, every load (kW)", r1(P10E["heat_kW"]), "E-539"), ("Water an evaporative cooler would use (t/d)", r1(P10E["heat_kW"] * 86400 / 2.43e6), "E-539")]')
# smoke: D-310, D-600, D-700
rep('close on decompression (SF-14, SF-35); smoke dampers are not pressure-tight.", ["E-081"])', 'close within 2 s on decompression (SF-14, SF-35), on smoke by their own relay (SF-04, E-540) or by hand switch HS-Gn-361 at the hatch.", ["E-081", "E-540"])')
rep('SIS-01 outputs: close XV-Gn-31/32 on decompression (SF-14, SF-35); close DMP-Gn-01/02 and XV-CO2-Gn, stop FN-Gn-A/B on smoke,', 'SIS-01 outputs: close XV-Gn-31/32 on decompression (SF-14, SF-35) and on smoke; close DMP-Gn-01/02 and XV-CO2-Gn, stop FN-Gn-A/B on smoke,')
rep('"smoke in return duct", "dampers shut; fans, lights, heaters off"', '"smoke in return duct", "dampers, duct valves shut; fans, lights, heaters off"')
rep('"close dampers (hatches already shut); mist WM-SP"', '"close dampers, duct valves; mist WM-SP"')
rep('"close DMP-SP-04, HT-SP-01, all module dampers"', '"close DMP-SP-04, XV-SP-14, HT-SP-01, module dampers"')
rep('"trip TOX-C1, K-GAL-C1, ML-C1; dampers; WM-C1"', '"trip TOX-C1, K-GAL-C1, ML-C1; dampers, valves; WM-C1"')
rep('"segment hatches, DMP-SP-01 to DMP-SP-04 (SF-25)", "hatches; SF-25"', '"segment hatches, dampers, duct valves (SF-04, SF-25)", "hatches; SF-25"')
rep('Rev AC: XV-SP-11 to XV-SP-16 (pressure-tight) close the spine ducts at each bulkhead (SF-14, SF-35). No hatch is driven shut; HT-SP-01 shuts after 1 min, never locked. 0.5 kPa alarm: EAN36 on, leave (DR-93); 10 mm (OH-06): 13 to 30 min.", ["E-081", "E-300"])', 'XV-SP-11 to XV-SP-16 (pressure-tight) close the spine ducts at each bulkhead on a leak (SF-14, SF-35), on smoke (SF-21, SF-25) or by hand switch HS-SP-361 to 363 (E-540). No hatch is driven shut; HT-SP-01 shuts after 1 min, never locked.", ["E-081", "E-300", "E-540"])')
rep('    ("The module table is on the crop plan of DR-87 as refitted to the racks (E-482, E-485).", ["DR-87", "E-482", "E-485"]),\n', '')
rep('wheat, in G3 and G4, has by far the highest (E-049).', 'wheat, in G3 and G4, has by far the highest (E-049). Crop plan DR-87, refitted to the racks (E-485).')
rep("Spine hatches have no hold-open devices: they are normally closed and self-closing, and crew open them by hand to pass. Fixed mist: D-620.", "Spine hatches have no hold-open devices. Fixed mist: D-620.")
# holds
O107, N107 = "Mars CO2 intake: six freezers on paper; filter, dust purge, place and test open (E-535)", "Mars CO2 intake: six freezers on paper; filter, dust purge and test open (E-535)"
rep(O107, N107, src.count(O107))
k = 'NEWH["Fire water: rate, time, place of the second set and a fire engineer\'s review (E-538)"] = (198, "OI-632")'; rep(k, k + '; NEWH["Smoke valves: timing, own relay, false alarms, fire review (E-540)"] = (199, "OI-634")')
s0 = src.index("Rev AC: XV-Gn-31 and XV-Gn-32")
sec("d204_section_fw.py", "d204_section_gl.py", ("crop lights to about 81 to 83% with the bigger crop plan (D-201, D-203, E-216).\", s136 + [\"E-216\"]", "crop lights to about 79 to 82% (D-201, D-203, E-539).\", s136 + [\"E-539\"]"))
sec("d203_403_section_gh.py", "d203_403_section_gl.py", ('("Design load with harvest, average (kW)", f"{_RP[\'avg_kW\'] + 2.6:.1f} to {_RP[\'avg_kW\'] + 7.7:.1f}", "E-485"), ("Peak with harvest, lights staggered / all on (kW)", f"{_RP[\'peak_kW\'] + 10:.1f} / {_RC + 10:.1f}", "E-485")', '("All loads, average (kW)", _rg(_A39["mars"]), "E-539"), ("All loads, peak, lights staggered / all on (kW)", f"{E39[\'R3\'][\'mars\'][\'worst_hour\']:.1f} / {E39[\'R3\'][\'mars\'][\'worst_hour\'] - _RP[\'peak_kW\'] + _RC:.1f}", "E-539")'),
    ("crop lights dim to about 81 to 83%, panel converters inside the base included (E-135, E-136, E-216).\", [\"E-135\", \"E-136\", \"E-216\"]", "crop lights dim to about 79 to 82%, panel converters inside the base included (E-539); with the CO2 freezers running, about 0.6 points less.\", [\"E-135\", \"E-136\", \"E-539\"]"),
    ('"813 to 1,473", "E-485"', 'f"{_H39[\'moon\'][\'radiator_m2\'][0]:,.0f} to {_H39[\'mars\'][\'radiator_m2\'][1]:,.0f}", "E-539"'), (O107, N107),
    ("carbon monoxide check; CO2 to SK-CO2-HAB (E-535)", "carbon monoxide check; CO2 to SK-CO2-HAB (E-535).\\nBeside the habitat end, 15 m of cable (E-539)"))
sec("d416_section_gh.py", "d416_section_gl.py", (O107, N107))
sec("d407_409_section_fw.py", "d407_409_section_gl.py", ('("Heat to reject, design with harvest (kW)", r1(P10E["heat_kW"]), "E-488")', '("Heat to reject, every load (kW)", r1(P10E["heat_kW"]), "E-539")'), ('" kW against " + f"{P10[\'connected_kW\']:.0f}" + " kW for the food system alone (D-202): food system " + r1(P10["connected_kW"]) + " + harvest 7.7 + chillers "', '" kW against " + f"{P10E[\'heat_kW\']:.0f}" + " kW for the food system alone, every load counted: food system " + r1(P10E["heat_kW"]) + " + chillers "'), ('" kW (E-138 method, E-488).", ["E-138", "E-488"]', '" kW (E-138 method, E-539).", ["E-138", "E-539"]'))
sec("d513_section_gk.py", "d513_section_gl.py", ("shut the two vents DMP-C1-03 and -04 (grey)", "shut the two vents DMP-C1-06 and -07 (grey)"))
sec("d514_section_gk.py", "d514_section_gl.py", ("These loads, 0.6 kW on average and 1.8 kW more on Mars, are not in the food system total of D-200 yet.\", _e8", "These loads, 0.6 kW on average and 1.8 kW more on Mars, are in the row for all loads on D-200 (E-539).\", _e8 + [\"E-539\"]"))
s = open("d501_section_ge.py", encoding="utf-8").read()
s = edit(s, 'sh.sym("damper", 2.8, 3.25, tag="DMP-C1-03", tag_pos=None); sh.t(2.8, 3.06, "DMP-C1-03", size=6,', 'sh.sym("smoke_damper", 2.8, 3.25, tag="DMP-C1-03", tag_pos=None); sh.t(2.8, 3.06, "DMP-C1-03 FC", size=6,')
s = edit(s, 'sh.line("A", [(7.95, 3.25), (8.49, 3.25)], "A-C1-10", label_pos=(8.22, 3.3), arrow=False); sh.sym("valve", 8.6, 3.25, tag="XV-C1-32", tag_pos=None); sh.t(8.6, 3.1, "XV-C1-32 FC", size=6, weight="bold", ha="center", va="top", role="tag"); sh.line("A", [(8.71, 3.25), (9.4, 3.25)], "A-C1-10", show_label=False)',
    'sh.line("A", [(7.95, 3.25), (8.24, 3.25)], "A-C1-10", show_label=False, arrow=False); sh.sym("smoke_damper", 8.35, 3.25, tag="DMP-C1-05", tag_pos=None); sh.t(8.35, 3.06, "DMP-C1-05 FC", size=6, weight="bold", ha="center", va="top", role="tag"); sh.line("A", [(8.46, 3.25), (8.89, 3.25)], "A-C1-10", label_pos=(8.68, 3.3), arrow=False); sh.sym("valve", 9.0, 3.25, tag="XV-C1-32", tag_pos=None); sh.t(9.02, 3.1, "XV-C1-32 FC", size=6, weight="bold", ha="center", va="top", role="tag"); sh.line("A", [(9.11, 3.25), (9.4, 3.25)], "A-C1-10", show_label=False); sh.t(10.65, 3.76, "Smoke in C1, or hand switch HS-C1-361, shuts both dampers and both valves (E-540)", size=6, ha="right", role="ref", src=["E-540"]); sh.hold(10.3, 2.75, "Smoke valves: timing, own relay, false alarms, fire review (E-540)", "OI-634")')
open("d501_section_gl.py", "w", encoding="utf-8").write(s); rep('exec(open("d501_section_ge.py").read())', 'exec(open("d501_section_gl.py").read())')
s = open("d205_section_gk.py", encoding="utf-8").read(); s = edit(s, "register v1.16", "register v1.17", 2); s = edit(s, "../E538/register_total.json", "../E539/register_total.json", 2)
s = edit(s, '"29.5", f2(float(_c3[9]) * _f8["peak_A"] / float(_c3[4])), _c3[10]))   # E-538: Mars only, length by guess, not in the totals', '"15.0", f2(json.load(open("../E539/results_E539_A1.json"))["R7"]["drop_pct"]["15.0"]), f1(float(_c3[10]) * 15 / 29.5)))   # E-539: Mars only, beside the habitat end [CL]')
s = edit(s, '("MDP-01 main bus peak load (kW)", f1(M["kW"])), ("MDP-01 peak current (A)", str(M["A"]))', '("MDP-01 main bus peak load (kW)", f1(M["kW"])), ("The same with every load of E-539 (kW / A)", (lambda q: f"{q[\'main_kW\']:.1f} / {q[\'main_A\']:.0f}")(json.load(open("../E539/results_E539_A1.json"))["R7"])), ("MDP-01 peak current (A)", str(M["A"]))')
s = edit(s, 'src_rows=[s150 + ["E-177", "E-342"]] * 3 + [s151, s151, s151, s151]', 'src_rows=[s150 + ["E-177", "E-342"], ["E-539"]] + [s150 + ["E-177", "E-342"]] * 2 + [s151, s151, s151, s151]')
open("d205_section_gl.py", "w", encoding="utf-8").write(s); rep('exec(open("d205_section_gk.py").read())', 'exec(open("d205_section_gl.py").read())')
open("draw_gl.py", "w", encoding="utf-8").write(src); print(n, "edits")
