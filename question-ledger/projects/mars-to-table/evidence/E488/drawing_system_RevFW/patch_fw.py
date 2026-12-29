"""Rev FV to Rev FW (E-486, E-487; drawing batch 3, OI-569): F2, F7, F21, F25, F29 and parts of F13, F20; freeze water per room; water in crop residue; CO2 for the commons."""
import re
DAY = "2026-12-29"
src = open("draw_fv.py", encoding="utf-8").read(); n = 0
def edit(s, a, b, count=1):
    global n
    assert s.count(a) == count, (a[:140], s.count(a)); n += 1; return s.replace(a, b)
def rep(a, b, count=1):
    global src; src = edit(src, a, b, count)
rep('REV = "FV"', 'REV = "FW"'); rep('date="2026-12-28"); s.checked', f'date="{DAY}"); s.checked'); rep('E-485 AI checks; safety gate not yet passed (DR-25)', 'E-487 AI checks; safety gate not yet passed (DR-25)')
rep('G3 essential feeders 500 A (E-485)")', f'G3 essential feeders 500 A (E-485)"), ("FW", "{DAY}", "Commons CO2, nutrient return and air drawn; residue water (E-486, E-487)")')
H1 = "Water in crop residue at harvest: 16 to 66 kg a day, the record used two values (E-487)"; H2 = "Commons fan coil condensate path and moisture duty (E-487)"
rep('= (180, "OI-591")\n', f'= (180, "OI-591")\nNEWH["{H1}"] = (181, "OI-593"); NEWH["{H2}"] = (182, "OI-594")\nR487 = json.load(open("../E487/results_E487.json")); R486 = json.load(open("../E486/results_E486.json"))\n')
# ---- D-100
rep('"CW-C1-03 / CW-C1-04", "none")]', '"CW-C1-03 / CW-C1-04", "CO2-C1-01, CO2-C1-02")]')
rep('"Coolant D-320", "CO2 D-310"], ir, [0.45, 1.55, 0.68, 1.32, 1.3, 0.72]', '"Coolant D-320", "CO2 D-310, D-700"], ir, [0.45, 1.55, 0.68, 1.32, 1.3, 1.2]')
rep('"store at least 300 kg usable, 14 d (E-217)", size=6, ha="center", role="ref", src=["E-190", "DR-74"]', '"store at least 370 kg usable (E-487)", size=6, ha="center", role="ref", src=["E-487", "DR-74"]')
rep('off-gas oxidized in C1 (D-620). C1 cabin air and coolant: notes."', 'off-gas oxidized in C1 (D-620). C1 cabin air and coolant: D-501."')
# ---- D-610 interfaces
rep('store at least 300 kg usable (14 d of crop uptake, 21.4 kg/d, E-217), delivering 2.5 kg/h', 'store at least 370 kg usable (14 d for crops and mill, E-487), delivering 3.7 kg/h')
rep('Habitat takes up to about 64 kg/d more water vapour', 'Habitat takes up to about 66 kg/d more water vapour')
rep('Habitat supplies W-SP-01 water, about 173 kg/d (up to about 373 kg/d, E-217) at 100 to 300 kPa above cabin, takes back 99 L/d of galley wastewater,', 'Habitat supplies W-SP-01 water, 186 to 239 kg/d (up to 440, E-487) at 100 to 300 kPa above cabin, takes back 99 L/d of galley wastewater (151 until HOLD 146 clears),')
rep('nutrients 143 to 287 kg per rotation; safe haven 4 to 6 crew"', 'nutrients 143 to 287 kg per rotation; safe haven 4 to 6 crew (residue water, C1 CO2: OI-593)"')
# ---- D-300
rep('''("Net make-up drawn from habitat for growth*", f"{_R185['C1']['makeup']:.0f}", "E-372")''', '''("Net make-up drawn from habitat for growth*, before any nutrient return", f"{R487['basis_B']['makeup_kg_d']:.0f} to {R487['water']['makeup_true']:.0f}", "E-487")''')
rep('''("Galley water W-C1-01, with dishwasher (in addition)",''', '''("  covers water leaving in crop residue (" + sh.hold_label("''' + H1 + '''", "OI-593") + ")", f"{R487['basis_B']['residue_water_kg_d']:.0f} to {R487['water']['residue_water_kg_d']:.0f}", "E-487"), ("Galley water W-C1-01, with dishwasher (in addition)",''')
rep(''', "E-372"), ("Straw and bran to MUSH-C1 (dry)", f2(json.load(open("../E485/tables/E049.json"))["rules"]["R5"]["straw_bran_dry_kg_d"]), "E-340")],''', ''', "E-372")],''')
rep('src_rows=[["E-185", "E-372"]] * 5 + [["E-187", "E-372"]] + [["E-186", "E-372"]] + [["E-340"]]', 'src_rows=[["E-185", "E-372"]] * 2 + [["E-487"]] + [["E-185", "E-372"]] * 2 + [["E-487"]] + [["E-187", "E-372"]] + [["E-186", "E-372"]]')
rep('("Straw for MUSH-C1 is taken from the wheat residue of G3 and G4; the split is held with the residue split. Commons process lines continue on D-500.", ["C-257"])', '("NS-C1-01 brings recovered nutrient solution, about 52 L/d, from D-500 to above the top level of each TK-NS-Gn, once tests pass (HOLD 146); until then it goes to TK-WW-C1. Straw for MUSH-C1 comes from the wheat of G3 and G4.", ["E-487", "C-257"])')
i = src.index('sh.line("NS", [(2.9, 6.44), (2.9, 6.2), (1.85, 6.2), (1.85, 6.0)], "NS-Gn-03", show_label=False)'); n += 1
src = src[:i] + '''sh.offsheet(2.0, 6.92, "D-500", "NS-C1-01", direction="right"); sh.t(2.31, 7.07, "NS-C1-01", size=6, ha="center", role="lineid", color=LS["NS"][0])
sh.line("NS", [(2.12, 6.8), (2.12, 6.53)], "NS-C1-01", show_label=False, arrow=False); sh.sym("valve", 2.12, 6.44, tag="XV-RN-Gn", tag_pos=None, direction="down", scale=0.8); sh.t(2.23, 6.42, "XV-RN-Gn FC", size=6, weight="bold", va="center", role="tag"); sh.line("NS", [(2.12, 6.35), (2.12, 6.2)], "NS-C1-01", show_label=False, arrow=False); sh.dot(2.12, 6.2, "NS")
''' + src[i:]
# ---- D-310 (F29): the room box takes in the eight safety sensors
rep('sh.sym("box", 2.75, 6.5, tag="GR-Gn", tag_pos=None, w=2.3, h=3.0, allow_text_over=True); sh.t(1.7, 7.8, "GR-Gn growth room"', 'sh.sym("box", 2.485, 6.5, tag="GR-Gn", tag_pos=None, w=2.83, h=3.0, allow_text_over=True); sh.t(1.2, 7.82, "GR-Gn growth room"')
rep('pr, 7.35 - 0.36 * k) for k, (lt, lp, pr) in enumerate((("AT", "108", "O2")', 'pr, 7.42 - 0.318 * k) for k, (lt, lp, pr) in enumerate((("AT", "108", "O2")')
rep('("TT", "110", "temp."), ("PT", "114", "press.")))]', '("TT", "110", "T"), ("PT", "114", "P")))]')
rep('sh.sym("instrument", 1.3, yy, tag=f"{lt}-Gn-{lp}", letters=lt, loop=lp, scale=0.85); sh.t(0.96, yy + 0.08, pr, size=6, ha="right", va="center", role="ref")', 'sh.sym("instrument", 1.45, yy, tag=f"{lt}-Gn-{lp}", letters=lt, loop=lp, scale=0.8); sh.t(1.27, yy + 0.07, pr, size=6, ha="right", va="center", role="ref", in_symbol=True)')
rep('sh.line("SIG", [(1.11, yy), (1.0, yy)], arrow=False)', 'sh.line("SIG", [(1.3, yy), (1.0, yy)], arrow=False)'); rep('sh.t(1.3, 7.62, "safety layer", size=6, ha="center", role="ref")', 'sh.t(1.12, 7.64, "safety layer (own sensors)", size=6, role="ref", in_symbol=True)')
# ---- D-400: freeze water by room (E-486)
rep('_R401 = json.load(open("../E401/results_E401.json"))["holds_h_at_50"]; _h401m = [v["moon_f3"] for v in _R401.values()]; _h401a = [v["mars_50mm"] for v in _R401.values()]   # E-401: with TK-TM-Gn', '_R401 = R486["rooms"]; _h401m = [v["moon_h"] for v in _R401.values()]; _h401a = [v["mars_h"] for v in _R401.values()]; _w486 = " / ".join(f"{v[\'added_L\'] / 1000:.1f}" for v in _R401.values())   # E-486: TK-TM-Gn by room')
rep('"With no power, water tanks TK-TM-Gn (about 40 L per lit m2, DR-134) bring each room to 50 L/m2,', '"With no power, water tanks TK-TM-Gn (" + _w486 + " t in G1 / G2 / G3 / G4, DR-134) bring each room to 50 L/m2,'); rep('E-376, E-400, E-401; " + sh.hold_label("Thermal-mass water', 'E-376, E-486; " + sh.hold_label("Thermal-mass water')
rep("normally closed and self-closing, crew open them by hand to pass (E-081). HT-SP-01 at the habitat connector closes the same way (D-700).", "normally closed, self-closing, opened by hand (E-081). HT-SP-01 at the habitat connector closes the same way (D-700).")
rep("PNL-C1: same place at the C1 hatch end, B in a wall box across the hatch (E-182)", "PNL-C1: same place at the C1 hatch end, B across the hatch (E-182)")
# ---- D-401 (F25, F20)
rep('''for i in range(3): sh.ax.add_patch(Rectangle((bx - 0.95 + i * 0.6, by + 0.02), 0.4, 0.38, fc="#eceff1", ec="k", lw=0.7, zorder=5))
for i in range(2): sh.ax.add_patch(Rectangle((bx - 0.95 + i * 0.6, by - 0.62), 0.4, 0.38, fc="#eceff1", ec="k", lw=0.7, zorder=5))''', '''for i, _m in enumerate(("C1", "G2", "G4")): sh.sym("box", bx - 0.75 + i * 0.6, by + 0.21, tag=_m, tag_pos=None, w=0.4, h=0.38, ref=True, allow_text_over=True); sh.t(bx - 0.75 + i * 0.6, by + 0.21, _m, size=6.5, weight="bold", ha="center", va="center", role="tag", in_symbol=True)
for i, _m in enumerate(("G1", "G3")): sh.sym("box", bx - 0.75 + i * 0.6, by - 0.43, tag=_m, tag_pos=None, w=0.4, h=0.38, ref=True, allow_text_over=True); sh.t(bx - 0.75 + i * 0.6, by - 0.43, _m, size=6.5, weight="bold", ha="center", va="center", role="tag", in_symbol=True)''')
rep('sh.t(bx - 1.22, by + 0.78, "BASE-M", size=7', 'sh.t(bx - 0.55, by + 0.78, "BASE-M", size=7'); rep('sh.t(bx - 1.22, by + 0.62, "vessels and spine as D-400"', 'sh.t(bx - 0.55, by + 0.62, "vessels and spine as D-400"'); rep('sh.t(bx - 1.22, by + 0.48, "under regolith cover (D-610)"', 'sh.t(bx - 0.55, by + 0.48, "under regolith cover (D-610)"')
rep('sh.ax.add_patch(_Poly([(bx + 0.45 + 0.06 * math.cos', 'sh.sym("box", bx - 0.75, by + 0.47, tag="WIN-C1-01", tag_pos=None, w=0.05, h=0.05); sh.ax.add_patch(_Poly([(bx - 0.75 + 0.06 * math.cos')
rep('xy=(bx + 0.45, by + 2.1), xytext=(bx + 0.45, by + 0.55)', 'xy=(bx - 0.75, by + 2.1), xytext=(bx - 0.75, by + 0.55)'); rep('sh.t(bx + 0.52, by + 1.95, "WIN-C1-01', 'sh.t(bx - 0.68, by + 1.95, "WIN-C1-01'); rep('sh.t(bx + 0.52, by + 1.8, "Lookout room', 'sh.t(bx - 0.68, by + 1.8, "Lookout room'); rep('sh.hold(bx + 0.45, by + 2.3, "Moon Lookout', 'sh.hold(bx - 0.75, by + 2.3, "Moon Lookout')
rep('tag="RAD-EM-M1"', 'tag="RAD-EM-01"'); rep('sh.t(8.9, 6.47, "RAD-EM-M1"', 'sh.t(8.9, 6.47, "RAD-EM-01"')
# ---- D-500 (F7, F21, F2)
rep('sh.offsheet(0.62, 9.0, "D-310", "CO2-C1-01"', 'sh.offsheet(0.62, 9.0, "D-700", "CO2-C1-01"'); rep('sh.offsheet(2.2, 4.78, "D-310", "CO2-C1-02"', 'sh.offsheet(1.95, 4.62, "D-700", "CO2-C1-02"')
rep('sh.line("CO2", [(1.24, 9.0), (1.92, 9.0)], "CO2-C1-01", label_pos=(1.3, 9.03), ha="left", arrow=False)', 'sh.line("CO2", [(1.24, 9.0), (1.92, 9.0)], "CO2-C1-01", label_pos=(1.05, 9.14), ha="left", arrow=False); sh.sym("orifice", 1.68, 9.0, tag="RO-C1-03", tag_pos=None); sh.t(1.55, 9.14, "RO-C1-03", size=6, weight="bold", ha="left", role="tag")')
rep('sh.t(2.03, 8.86, "XV-BL-C1 FO", va="top"', 'sh.t(2.03, 8.86, "XV-BL-C1 FO", va="top"')
rep('sh.line("CO2", [(2.82, 4.78), (3.49, 4.78)], "CO2-C1-02", label_pos=(3.0, 4.81), ha="left", arrow=False)', 'sh.line("CO2", [(2.57, 4.62), (2.75, 4.62), (2.75, 4.78), (3.49, 4.78)], "CO2-C1-02", label_pos=(2.72, 4.92), ha="left", arrow=False); sh.sym("orifice", 3.05, 4.78, tag="RO-C1-04", tag_pos=None); sh.t(3.03, 4.64, "RO-C1-04", va="top", size=6, weight="bold", ha="center", role="tag")')
rep('sh.t(3.6, 4.64, "XV-IN-C1 FC", va="top"', 'sh.t(3.62, 4.64, "XV-IN-C1 FC", va="top"')
rep('sh.line("NS", [(4.42, 5.9), (4.35, 5.9), (4.35, 5.35), (1.3, 5.35), (1.3, 5.05)], "NS-C1-01", label_pos=(2.6, 5.38)); sh.t(1.3, 4.95, "recovered nutrient", size=6, ha="center", va="top", role="ref")', 'sh.line("NS", [(4.42, 5.9), (4.35, 5.9), (4.35, 5.35), (1.62, 5.35)], "NS-C1-01", label_pos=(2.6, 5.38)); sh.offsheet(1.62, 5.35, "D-300", "NS-C1-01", direction="left"); sh.t(1.31, 5.17, "recovered nutrient to the rooms;", size=6, ha="center", va="top", role="ref"); sh.t(1.31, 5.05, "to TK-WW-C1 until proven", size=6, ha="center", va="top", role="ref")')
rep('sh.hold(1.3, 4.65, "Recovered nutrient organic', 'sh.hold(1.3, 4.8, "Recovered nutrient organic')
rep('sh.sym("fan", 6.78, 4.4, tag="FN-C1-03", tag_pos=None); sh.t(6.84, 4.62, "FN-C1-03", size=6, weight="bold", ha="left", va="center", role="tag")', 'sh.sym("fan", 6.78, 4.4, tag="FN-C1-03", tag_pos=None); sh.t(6.74, 4.65, "FN-C1-03", size=6, weight="bold", ha="right", va="center", role="tag", in_symbol=True)')
i = src.index('sh.line("A", [(6.95, 4.4), (7.29, 4.4)], "A-C1-03", show_label=False, arrow=False); sh.dot(7.05, 4.4, "A")'); j = src.index('sh.sym("instrument", 5.55, 3.72, tag="TSH-C1-411"', i); n += 1
src = src[:i] + '''sh.line("A", [(6.95, 4.4), (7.69, 4.4)], "A-C1-03", show_label=False, arrow=False); sh.dot(7.42, 4.4, "A")   # E-487 (F2): the flow switch reads the common line, before the tee
sh.line("A", [(7.42, 4.4), (7.42, 4.35)], "A-C1-08", show_label=False, arrow=False); sh.sym("valve", 7.42, 4.24, tag="XV-C1-35", tag_pos=None, direction="down"); sh.t(7.55, 4.13, "XV-C1-35 FC", size=6, weight="bold", ha="left", va="center", role="tag")
sh.line("A", [(7.42, 4.13), (7.42, 4.08), (6.6, 4.08)], "A-C1-08", label_pos=(7.08, 4.12), ha="center")
sh.sym("valve", 7.8, 4.4, tag="EIV-C1-01", tag_pos=None); sh.t(7.8, 4.55, "EIV-C1-01 FC", size=6, weight="bold", ha="center", role="tag"); sh.line("A", [(7.91, 4.4), (8.2, 4.4)], "A-C1-03", show_label=False, arrow=False); sh.sym("orifice", 8.28, 4.4, tag="RO-C1-02", tag_pos=None); sh.t(8.3, 4.27, "RO-C1-02", size=6, weight="bold", ha="center", va="top", role="tag")
sh.line("A", [(8.36, 4.4), (8.45, 4.4)], "A-C1-03", show_label=False, arrow=False); sh.sym("check_valve", 8.56, 4.4, tag="CV-C1-03", tag_pos=None); sh.t(8.52, 4.55, "CV-C1-03", size=6, weight="bold", ha="center", role="tag")
sh.line("A", [(8.67, 4.4), (8.88, 4.4)], "A-C1-03", label_pos=(9.1, 4.55), ha="left"); ''' + src[j:]
rep('sh.t(8.47, 4.37, "to A-C1-01, ECLSS-HAB", size=6, role="ref")', 'sh.t(8.93, 4.37, "to A-C1-01, ECLSS-HAB", size=6, role="ref")')
rep('sh.sym("instrument", 7.7, 4.95, tag="FS-C1-406", letters="FS", loop="406"); sh.line("PC", [(7.7, 4.76), (7.7, 4.4)], arrow=False)', 'sh.sym("instrument", 7.18, 4.95, tag="FS-C1-406", letters="FS", loop="406"); sh.line("PC", [(7.18, 4.76), (7.18, 4.4)], arrow=False)')
rep('sh.line("SIG", [(7.89, 4.95), (9.0, 4.95), (9.0, 5.3)], arrow=False)', 'sh.line("SIG", [(7.37, 4.95), (9.0, 4.95), (9.0, 5.3)], arrow=False)')
rep('("Rev AB: the blanket line CO2-C1-01 and the inerting line CO2-C1-02 are flow-limited by orifices in their supply fittings so full flow cannot raise C1 room CO2 above the crew limit; XV-IN-C1 fails closed.", ["E-080"])', '("CO2 (E-487): RO-C1-03 passes at most 0.98 m3/h, so a stuck blanket cannot take C1 over the crew limit. RO-C1-04 passes 1.2, so the mill box fills in 30 min; XV-IN-C1 opens only with C1 air at 360 m3/h or more.", ["E-080", "E-487"])')
# ---- D-700 (F7)
rep('sh.t(8.35, 8.86, "to D-310", size=6, va="center", role="ref")', '''sh.t(8.35, 8.86, "to D-310, G1 to G4", size=6, va="center", role="ref")
for _x, _k, _lx in ((4.12, "01", 4.17), (4.42, "02", 4.66)): sh.dot(_x, 8.86, "CO2"); sh.line("CO2", [(_x, 8.86), (_x, 8.62)], f"CO2-C1-{_k}", label_pos=(_lx, 8.93))   # E-487 (F7): the commons branch
sh.t(4.27, 8.5, "to D-500", size=6, ha="center", role="ref", in_symbol=True)''')
rep(' Portable mist extinguishers PFE at every exit; fixed mist in modules and spine is on D-620. Other spine runs:', ' Fixed mist: D-620. Other spine runs:'); rep('("PT-SC-142; MPEV-SP-01; HP-Gn-01; QDM-SP masks; O2 AT-SP-155 to AT-SP-158, two of four (SF-44).", ["E-076", "E-080", "E-081"])', '("O2 AT-SP-155 to AT-SP-158, two of four (SF-44).", ["E-076", "E-080", "E-081"])')

# ================= E-488: batches 4, 5 and 6 =================
R488 = "../E488/results_E488.json"; H3 = "Nutrient, condensate and recovered-nutrient tank and pump sizes (E-488)"; H4 = "Safety feeders E-EM, E-SYSA, E-SYSB and ride-through breakers: loads, sizes and trips (E-488)"
rep('NEWH["' + H2 + '"] = (182, "OI-594")', 'NEWH["' + H2 + '"] = (182, "OI-594"); NEWH["' + H3 + '"] = (183, "OI-595"); NEWH["' + H4 + '"] = (184, "OI-596"); R488 = json.load(open("' + R488 + '"))')
rep('nutrient return and air drawn; residue water (E-486, E-487)")', 'nutrient return and air drawn; the last review findings closed (E-486 to E-488)")'); rep('E-487 AI checks; safety gate not yet passed (DR-25)', 'E-488 AI checks; safety gate not yet passed (DR-25)')
# F9, F28: Earth twin cooling, used on D-202, D-402 and D-409
rep('P10E = P10["earth"];', 'P10E = P10["earth"]; _t8 = json.load(open("' + R488 + '"))["twin"]["new"]; P10E = dict(P10E, heat_kW=_t8["heat"], chiller_kW=_t8["chiller_kW"], condenser_heat_kW=_t8["condenser_kW"], fans_kW=_t8["fans_kW"], unit_capacity_kW=_t8["each_kW"], design_day_kW=_t8["site_kW"], chiller_COP_40C=2.52);')
# F6: D-320 line numbers, and the cold-plate tees
rep('dis="CW-Gn-15", suc="CW-Gn-02"', 'dis="CW-Gn-21", suc="CW-Gn-02"'); rep('dis="CW-Gn-16", suc="CW-Gn-08"', 'dis="CW-Gn-22", suc="CW-Gn-08"')
rep('(2.75, y0 + 1.2)], "CW-Gn-17", label_pos', '(2.75, y0 + 1.2)], "CW-Gn-23", label_pos'); rep('(2.45, y0 + 1.15)], "CW-Gn-18", show_label=False); sh.t(2.5, y0 + 1.15, "CW-Gn-18 to TK-CT-Gn"', '(2.45, y0 + 1.15)], "CW-Gn-24", show_label=False); sh.t(2.5, y0 + 1.15, "CW-Gn-24 to TK-CT-Gn"')
i = src.index('sh.sym("instrument", 2.68, y0 + 0.55, tag=f"LS-Gn-{L(5)}"'); n += 1
src = src[:i] + """_cs, _cr = ("CW-Gn-15", "CW-Gn-16") if X == "A" else ("CW-Gn-17", "CW-Gn-18")   # E-488 (F6): cold-plate branch, off the pump discharge and back to the coil side (D-311)
    sh.dot(4.72, y0, "CW"); sh.line("CW", [(4.72, y0), (4.72, y0 + 0.52)], _cs, label_pos=(4.76, y0 + 0.3), ha="left"); sh.t(4.72, y0 + 0.57, "D-311", size=6, weight="bold", ha="center", role="ref")
    sh.dot(2.57, y0, "CW"); sh.line("CW", [(2.57, y0 - 0.31), (2.57, y0 - 0.04)], _cr, show_label=False); sh.t(2.62, y0 - 0.3, f"{_cr}, D-311", size=6, ha="left", va="center", role="lineid", color=LS["CW"][0])   # warm return goes to the pump suction, not to the coil supply
    """ + src[i:]
rep('sh.sym("valve", 2.35, y0, tag=f"V-CW-Gn-{X}5", tag_pos="below")', 'sh.sym("valve", 2.35, y0, tag=f"V-CW-Gn-{X}5", tag_pos=None); sh.t(2.22, y0 - 0.19, f"V-CW-Gn-{X}5", size=6, weight="bold", ha="center", va="center", role="tag")')
i = src.index('d["byp"], '); j = src.index(')', src.index('label_pos=(', i)) + 1; print("bypass label was", src[i:j]); src = src[:i] + 'd["byp"], label_pos=(2.95, y0 - 0.58)' + src[j:]; n += 1
# F8: thermal-mass loop on D-300, its loads on D-200 and D-210
rep('"SP-TM-Gn sample"', '"SP-TM-Gn sample; W-TM-Gn-01"')
rep('("A and B, shed by K-SHD-Gn", "P-DOS-Gn (not a survival load)"', '("A and B, shed by K-SHD-Gn", "P-DOS-Gn, P-TM-Gn and UV-TM-Gn, 30 W (not survival loads)"')
rep('sh.t(8.95, 0.78, "monthly composite sample (E-423)"', 'sh.t(7.0, 0.52, "first fill, drains and leak check: OI-535, OI-547", size=6, ha="center", role="ref"); sh.t(8.95, 0.78, "monthly composite sample (E-423)"'); rep('bnd(sh, 3.9, 0.45, 10.9, 1.62); sh.t(4.0, 1.5, "Thermal-mass water loop', 'bnd(sh, 3.9, 0.42, 10.9, 1.52); sh.t(4.0, 1.4, "Thermal-mass water loop'); rep('holdpos=(3.8, 2.75), holdw=[0.6, 4.9, 0.6], keypos=(0.45, 2.8), keycols=1, keycolw=3.2, holdrowh=0.14)', 'holdpos=(3.8, 2.8), holdw=[0.6, 4.9, 0.6], keypos=(0.45, 2.8), keycols=1, keycolw=3.2, holdrowh=0.13)'); rep('(8.1, 0.95), (8.1, 1.3), (4.6, 1.3), (4.6, 1.13)]', '(8.1, 0.95), (8.1, 1.3), (4.6, 1.3), (4.6, 1.13)]')
# F22: galley water
rep("""f"{json.load(open('../E485/tables/E187.json'))['K5']['galley_supply_kg_d']:.0f}", "E-187")""", """f"{R488['galley']['per_day_kg']}", "E-488")""")
rep('186 to 239 kg/d (up to 440, E-487) at 100 to 300 kPa above cabin, takes back 99 L/d of galley wastewater (151 until HOLD 146 clears),', '231 to 284 kg/d (up to 485, E-488) at 100 to 300 kPa above cabin, takes back up to 149 L/d of galley wastewater (201 until HOLD 146 clears),')
# F32: D-300 note 8
rep('Nutrient and condensate tank and pump sizes are not yet decided.', 'Nutrient and condensate tank and pump sizes: " + sh.hold_label("' + H3 + '", "OI-595") + ".')
# F12 handled in the Mars section; F14 and F15 on D-210
rep('ten strings, 156.4 kW; _w = _B["R1"]["inside_W_D_H_m"]', 'ten strings, 156.4 kW\n_w = _B["R1"]["inside_W_D_H_m"]   # E-488 (F14): this line had sat behind the comment mark')
rep('and the survival loads for 1 h (E-154);', 'then the survival loads (48 kW) for about 1.3 h on one unit or 2.6 h on both, or the whole bus for about 25 min (64.2 kWh usable each, E-386, E-488);'); rep(' Bays: table on this sheet (E-160).', ''); rep('so a fault in one bus, transfer switch, breaker or feeder leaves the other bus live.', 'so one fault in a bus, switch, breaker or feeder leaves the other live.'); rep('about 935 A at 160 V;', 'about 977 A at 160 V;')
rep('"(DR-60): whole bus for one hour, see D-210 notes"', '"(DR-60): survival loads at least 1 h on one unit alone (E-386), see D-210 notes"')
# F17: D-210 bay heaters and converters in circuit; K-HTR-Gn is drawn on D-200 Detail 1
rep('sh.sym("box", 9.0, 6.15, tag="K-HTR-Gn", tag_pos=None, w=0.9, h=0.3, label="K-HTR-Gn")', 'sh.t(9.0, 6.0, "K-HTR-Gn: D-200 Detail 1", size=6, ha="center", va="center", role="ref"); sh.line("EE", [(8.45, 7.4), (8.45, 6.6), (8.62, 6.6)], "E-EB-01", show_label=False); sh.t(8.4, 6.42, "E-EB-01", size=6, ha="center", role="lineid", color=LS["EE"][0]); sh.sym("box", 9.0, 6.6, tag="HTR-EB-01", tag_pos=None, w=0.74, h=0.2, label="HTR-EB-01"); sh.t(9.0, 6.42, "battery bay heater;", size=6, ha="center", role="ref"); sh.t(9.0, 6.3, "HTR-EB-02 alike on ESB-02", size=6, ha="center", role="ref"); sh.hold(4.75, 3.28, "Safety feeders E-EM, E-SYSA, E-SYSB and ride-through breakers: loads, sizes and trips (E-488)", "OI-596", ha="left"); sh.t(3.4, 3.28, "safety feeder sizes", size=6, va="center", role="ref")')
# F20: one tag for one item
rep('sh.line("E", [(8.2, 6.65), (8.2, 6.36)], "E-ATS-01"', 'sh.line("E", [(8.2, 6.65), (8.2, 6.36)], "E-SB-01"')
# F30, F31: earlier-plan figures
rep('("True room crop area (m2)", "80.6", "C-225")', '("True room crop area, earlier plan; 86.7 to 90.6 lit now (m2)", "80.6", "C-225")')
rep('A growth only; 2,639 A peak;', 'A growth only; 2,787 A peak;')
rep('travel 6.45 x 2.71 m', 'travel 6.45 x 2.73 m')
rep('Vessel gap, external access and penetrations', 'Vessel gap, external access and penetrations')
# F32: D-001 and D-002
rep('are also given in mmHg because NASA-STD-3001 states them that way.', 'are also given in mmHg because NASA-STD-3001 states them that way. Trade sizes keep their own units: AWG, kcmil, inch tube, psia, degF.')
i = src.index('sh.t(10.9, yi - 0.17, "Loop numbers: Gn 101 to 114'); j = src.index('\n', i); n += 1
src = src[:i] + 'sh.t(10.9, yi - 0.17, "Loop numbers: Gn 101 to 154 air; 201 to 210, 340, 341 water; 301 to 321 and 361 to 364 coolant; 350, 351 heater;", size=6, role="ref"); sh.t(10.9, yi - 0.31, "C1 401 to 432 process; SP 101 to 158 and 207 to 211 spine; EM 501 to 516 emergency.", size=6, role="ref")' + src[j:]
# A9, A10 on D-400
i = src.index('sh = S("D-400")'); j = src.index('save(sh, "D-400', i); n += 1
src = src[:j] + 'sh.t(0.7, 1.05, "Sizes are nominal: at this stage no tolerances are set (D-001).", size=6, role="ref"); sh.t(0.7, 0.88, "Left cold and empty, the spine (26.1 m) shortens about 72 mm at -100 degC on Mars and 114 mm", size=6, role="ref", src=["E-488"]); sh.t(0.7, 0.71, "at -170 degC on the Moon, so its stands must let it slide (HOLD 179, D-801). The 50 mm of", size=6, role="ref", src=["E-488"]); sh.t(0.7, 0.54, "insulation on Mars is a planning value (HOLD 63).", size=6, role="ref")\n' + src[j:]
# F5, F17: D-200, two normal feeders for G4 and the panel contactors in circuit
rep('sh.sym("breaker", x, 7.3, tag=cb, tag_pos="right")', 'sh.sym("breaker", x, 7.3, tag=cb, tag_pos="right" if g != "G4" else None)\n    if g == "G4": sh.t(8.5, 7.27, "CB-MDP-06, -09", size=6, weight="bold", role="tag"); sh.sym("breaker", 8.36, 7.3, tag="CB-MDP-09", tag_pos=None); sh.line("E", [(8.36, 7.6), (8.36, 7.38)], arrow=False, unlabeled_ok=True); sh.line("E", [(8.36, 7.22), (8.36, 6.27)], "E-G4-04", label_pos=(8.4, 6.5), ha="left")   # E-488 (F5)')
rep('sh.line("SIG", [(x + 0.47, 6.98), (x + 0.12, 6.98), (x + 0.12, 7.22)], arrow=False)', 'sh.line("SIG", [(x + 0.47, 6.98), (x + (0.12 if g != "G4" else 0.32), 6.98), (x + (0.12 if g != "G4" else 0.32), 7.22)], arrow=False)')
rep('sh.line("E", [(x, 7.22), (x, 6.27)], f"E-{g}-01", label_pos=(x + 0.06, 6.85), ha="left")', 'sh.line("E", [(x, 7.22), (x, 6.27)], f"E-{g}-01", label_pos=(x + 0.06, 6.85) if g != "G4" else (x - 0.05, 6.5), ha="left" if g != "G4" else "right")')
import re as _re
m = _re.search(r"At peak the normal feeder E-G4-01 carries the G4 lighting, about ", src); assert m; src = src[:m.start()] + "At peak the two normal feeders of G4, E-G4-01 and E-G4-04, share its lighting (E-488), about " + src[m.end():]; n += 1
i = src.index('sh = S("D-200")'); j = src.index('save(sh, "D-200', i); n += 1
src = src[:j] + """bnd(sh, 3.0, 1.45, 11.0, 2.95) if False else None
sh.t(3.1, 3.02, "Detail 1: contactors inside each growth panel PNL-Gn (E-488)", size=6.5, weight="bold", role="ref")
def _k(x, y, tag, w=0.78): sh.sym("box", x, y, tag=tag, tag_pos=None, w=w, h=0.17, label=tag)
sh.line("E", [(3.1, 2.75), (3.5, 2.75)], "E-Gn-01", label_pos=(3.28, 2.79), arrow=False); _k(3.9, 2.75, "ISO-Gn-LED"); sh.line("E", [(4.29, 2.75), (4.6, 2.75)], arrow=False, unlabeled_ok=True); _k(5.0, 2.75, "K-LED-Gn"); sh.line("E", [(5.39, 2.75), (5.7, 2.75)], arrow=False, unlabeled_ok=True); _k(6.1, 2.75, "K-LED2-Gn"); sh.line("E", [(6.49, 2.75), (6.9, 2.75)], unlabeled_ok=True); sh.t(6.95, 2.75, "LED-Gn branches", size=6, va="center", role="ref"); sh.t(3.1, 1.64, "K-LED-Gn opens on any light trip; K-LED2-Gn is the second contactor for O2 high (SF-18, D-310, D-600).", size=6, va="center", role="ref"); sh.t(3.1, 1.5, "PNL-G4 has the top row twice, one for each of its two feeders; every light trip opens both (E-488).", size=6, va="center", role="ref", src=["E-488"])
sh.line("EE", [(3.1, 2.4), (3.5, 2.4)], "E-Gn-02", label_pos=(3.28, 2.44), arrow=False); _k(3.9, 2.4, "K-BM-Gn-A"); sh.line("EE", [(4.29, 2.4), (4.6, 2.4)], unlabeled_ok=True); sh.t(4.65, 2.4, "FN-Gn-A, P-CW-Gn-A (stop only in battery mode, D-210 note 7); P-NS-Gn-A direct", size=6, va="center", role="ref")
sh.line("EE", [(3.1, 2.1), (3.5, 2.1)], "E-Gn-03", label_pos=(3.28, 2.14), arrow=False); _k(3.9, 2.1, "K-BM-Gn-B"); sh.line("EE", [(4.29, 2.1), (4.6, 2.1)], unlabeled_ok=True); sh.t(4.65, 2.1, "FN-Gn-B, P-CW-Gn-B; P-NS-Gn-B direct", size=6, va="center", role="ref")
sh.t(3.1, 1.86, "A and B through the diode OR:", size=6, va="center", role="ref"); _k(4.98, 1.86, "K-HTR-Gn"); sh.line("EE", [(5.37, 1.86), (5.6, 1.86)], unlabeled_ok=True); sh.t(5.65, 1.86, "HTR-Gn, HTT-Gn;", size=6, va="center", role="ref"); _k(7.1, 1.86, "K-SHD-Gn"); sh.line("EE", [(7.49, 1.86), (7.72, 1.86)], unlabeled_ok=True); sh.t(7.77, 1.86, "P-DOS-Gn, P-TM-Gn, UV-TM-Gn; CTL-Gn and P-CD-Gn direct", size=6, va="center", role="ref")
""" + src[j:]
for a, b in (("d301_section_ew_fv.py", "d301_section_ew_fw.py"), ("d501_section_ex.py", "d501_section_fw.py"), ("d205_section_eu_fv.py", "d205_section_fw.py"), ("d203_403_section_dz.py", "d203_403_section_fw.py"), ("d204_section_dz.py", "d204_section_fw.py"), ("d407_409_section_fi.py", "d407_409_section_fw.py"), ("d510_512_section_ew.py", "d510_512_section_fw.py"), ("d415_eb.py", "d415_section_fw.py"), ("d206_section_em.py", "d206_section_fw.py")): rep(f'exec(open("{a}").read())', f'exec(open("{b}").read())')
rep("""("Heat to reject, design (kW)", r1(P10W["design_kW"]), "E-339"), ("Water an evaporative cooler would use (t/d)", f"{P10W['evap_water_t_d_design']}", "E-339")""", """("Heat to reject, design with harvest (kW)", r1(P10E["heat_kW"]), "E-488"), ("Water an evaporative cooler would use (t/d)", r1(P10E["heat_kW"] * 86400 / 2.43e6), "E-488")""")
rep('r1(P10E["chiller_kW"]), "E-339"), ("Site load, design day (kW)", r1(P10E["design_day_kW"]), "E-339")]', 'r1(P10E["chiller_kW"]), "E-488"), ("Site load, design day (kW)", r1(P10E["design_day_kW"]), "E-488")]')
rep('air-cooled chillers with a dry cooler bank for free cooling (D-409, E-138)', 'air-cooled chillers, with a dry cooler bank to pre-cool (D-409, E-138)'); rep(' + " kW (E-339). Harvest load is still E-134', ' + " kW (E-488). Harvest load is still E-134')
rep(' The whole G4 panel would be about 796 A on one feeder (E-485).', ''); rep("(CB-MDP-03 to CB-MDP-06), cutting", "(CB-MDP-03 to -06, and -09), cutting")
src = src.replace('Habitat supplies W-SP-01 water, 231 to 284 kg/d (up to 485, E-488) at 100 to 300 kPa above cabin, takes back up to 149 L/d of galley wastewater (201 until HOLD 146 clears), and declares its biocide and its top level', 'Habitat supplies W-SP-01 water, 231 to 284 kg/d (up to 485, E-488), 100 to 300 kPa above cabin; takes back up to 149 L/d of galley water (201 until HOLD 146 clears); states its biocide and top level'); assert 'states its biocide and top level' in src; n += 1
# F13: HOLD 156 is resolved, so D-202 no longer lists it as undecided
rep(""" + " kW (E-488). Harvest load is still E-134's (" + sh.hold_label("Harvest cells, trays and elevators re-sized (E-141, E-143)", "OI-262") + ").",""", """ + " kW (E-488). Both count the harvest cells at the top of their range, 7.7 kW (E-134).",""")
# F30, F32: leftovers found while writing the drawing check
rep("""("Growing area per vessel (m2)", f"{f1(R3['area_per_vessel_m2'])} (now {f1(R3['baseline_area_per_vessel_m2'])})")""", """("Growing area per vessel, plan of E-139 (m2)", f"{f1(R3['area_per_vessel_m2'])} (base {f1(R3['baseline_area_per_vessel_m2'])})")""")
rep('"ethylene tetrafluoroethylene (wire insulation)"', '"fluoropolymer wire insulation"'); rep('"differential pressure control valve (self-acting bypass)"', '"differential pressure control valve"')
rep('exec(open("d207_section_da.py").read())', 'exec(open("d207_section_fw.py").read())')
rep("water evaporative", "water evaporative") if False else None
open("draw_fw.py", "w", encoding="utf-8").write(src)
# ---- D-301 section
s = open("d301_section_ew_fv.py", encoding="utf-8").read()
s = edit(s, 'title="Make-up water by room (recovery is HOLD 36 on D-300)")', 'title="Make-up by room, without residue water (HOLD 36, HOLD 181)")')
s = edit(s, '''("Autonomy, growth rooms, 98% and 90%", f"{R187['K5']['growth_only_d'][0]:.1f} d and {R187['K5']['growth_only_d'][1]:.1f} d (E-187)")''', '''("Reserve lasts, growth rooms", f"{R487['R2']['options']['D pause harvest on reserve']['days']:.1f} d with harvest paused; {R487['water']['reserve_days_true']} to {R487['basis_B']['reserve_days']:.0f} d if not (E-487)")''')
s = edit(s, "after E-187 the usable 560 L serves only the growth rooms, 8.8 d at 98% recovery, about 2.1 d at 90% (HOLD 36).", "after E-187 the usable 560 L serves only the growth rooms. Water also leaves in crop residue (E-487), so CTL-SP pauses harvest while P-W-RES runs: 11.1 d at 98% recovery, 2.2 d at 90%.")
s = edit(s, '_GAL = ', '_GAL = R488["galley"]["per_day_kg"]; _GAL0 = ') if s.count('_GAL = ') == 1 else edit(s, '_GAL, ', '_GAL, ')
s = edit(s, "returns 99 L/d of the galley's 109 kg/d (the rest leaves in food and steam, E-187)", "returns 99 to 149 L/d of the galley's 154 kg/d (the rest leaves in food and steam, E-187, E-488)")
s = edit(s, " Reserve water and tank (0.73 t): not in the ESM.", "")
open("d301_section_ew_fw.py", "w", encoding="utf-8").write(s)
# ---- D-501 section
s = open("d501_section_ex.py", encoding="utf-8").read()
s = edit(s, '("Feed to BR-C1 (dry)", "6.88 kg/d (about 69 kg/d wet)", "E-046")', '("Feed to BR-C1 (dry)", "7.33 kg/d (about 73 kg/d wet, 10% solids)", "E-485")'); s = edit(s, 'src_rows=[["E-046"]] + [_s3]', 'src_rows=[["E-485"]] + [_s3]')
s = edit(s, "The dryer is rated for about 61 kg/d of water (about 1.7 kW, outage only; E-203, earlier residue basis: on the bigger crop plan's residue the water is about 62 kg/d, so re-rate with margin under HOLD 158, R-06);", "The dryer is rated for 75 kg/d of water (2.1 kW, outage only) against at most 65 kg/d to dry (E-203 rerun at 7.33 kg/d, E-487);")
s = edit(s, '"NS-C1-01 to crops"', '"NS-C1-01 to D-300"')
s = edit(s, 'save(sh, "D-501_Residue_loop_flows_and_sizing"', '''# ---- Detail 1 (E-487, F21): commons cabin air and cooling
bnd(sh, 0.45, 1.55, 10.75, 3.95); sh.t(0.55, 3.76, "Detail 1: commons cabin air and cooling (E-191, DR-94)", size=7, weight="bold", role="ref")
sh.offsheet(0.6, 3.25, "D-700", "A-C1-09", direction="right", text="from spine A-SP-01"); sh.line("A", [(1.22, 3.25), (1.79, 3.25)], "A-C1-09", show_label=False, arrow=False); sh.sym("valve", 1.9, 3.25, tag="XV-C1-31", tag_pos=None); sh.t(1.9, 3.1, "XV-C1-31 FC", size=6, weight="bold", ha="center", va="top", role="tag")
sh.line("A", [(2.01, 3.25), (2.69, 3.25)], "A-C1-09", label_pos=(2.35, 3.3), arrow=False); sh.sym("damper", 2.8, 3.25, tag="DMP-C1-03", tag_pos=None); sh.t(2.8, 3.06, "DMP-C1-03", size=6, weight="bold", ha="center", va="top", role="tag"); sh.line("A", [(2.91, 3.25), (3.75, 3.25)], "A-C1-09", show_label=False)
sh.sym("box", 5.85, 2.75, tag="C1", tag_pos=None, w=4.2, h=1.6, ref=True, allow_text_over=True); sh.t(7.85, 3.4, "C1 commons cabin", size=6.5, weight="bold", ha="right", role="tag", in_symbol=True)
sh.t(3.85, 3.42, "300 m3/h; 670 at meals; 360 or more", size=6, role="ref", in_symbol=True, src=["E-191", "DR-94", "E-487"]); sh.t(3.85, 3.3, "while the mill box fills with CO2", size=6, role="ref", in_symbol=True, src=["E-487"])
sh.sym("box", 5.4, 2.65, tag="FCU-C1", tag_pos=None, w=1.0, h=0.42, allow_text_over=True); sh.t(5.4, 2.68, "FCU-C1", size=6.5, weight="bold", ha="center", role="tag", in_symbol=True); sh.t(5.4, 2.53, "fan and coil", size=6, ha="center", role="ref", in_symbol=True)
sh.line("A", [(4.2, 2.65), (4.9, 2.65)], "A-C1-11", label_pos=(4.5, 2.7)); sh.line("A", [(5.9, 2.65), (6.6, 2.65)], "A-C1-11", show_label=False); sh.t(6.65, 2.65, "8,600 m3/h round the cabin,", size=6, va="center", role="ref", in_symbol=True, src=["E-191"]); sh.t(6.65, 2.52, "16 kW at the cooking peak", size=6, va="center", role="ref", in_symbol=True, src=["E-191"])
for _x, _lt, _lp, _g in ((6.55, "AT", "425", "CO2"), (7.0, "AT", "427", "O2"), (7.45, "AT", "404", "CO")): sh.sym("instrument", _x, 3.12, tag=f"{_lt}-C1-{_lp}", letters=_lt, loop=_lp, scale=0.75, ref=True); sh.t(_x, 2.94, _g, size=6, ha="center", va="top", role="ref", in_symbol=True)
sh.line("A", [(7.95, 3.25), (8.49, 3.25)], "A-C1-10", label_pos=(8.22, 3.3), arrow=False); sh.sym("valve", 8.6, 3.25, tag="XV-C1-32", tag_pos=None); sh.t(8.6, 3.1, "XV-C1-32 FC", size=6, weight="bold", ha="center", va="top", role="tag"); sh.line("A", [(8.71, 3.25), (9.4, 3.25)], "A-C1-10", show_label=False); sh.offsheet(9.4, 3.25, "D-700", "A-C1-10", direction="right", text="to spine A-SP-02")
sh.offsheet(0.6, 2.2, "D-100", "CW-C1-03", direction="right", text="from CW-SP-01"); sh.line("CW", [(1.22, 2.2), (5.1, 2.2), (5.1, 2.44)], "CW-C1-03", label_pos=(2.6, 2.24)); sh.line("CW", [(5.7, 2.44), (5.7, 2.2), (9.4, 2.2)], "CW-C1-04", label_pos=(8.5, 2.24)); sh.offsheet(9.4, 2.2, "D-100", "CW-C1-04", direction="right", text="to CW-SP-02")
sh.line("CD", [(5.4, 2.44), (5.4, 1.75)], "CD-C1-01", show_label=False); sh.t(5.34, 1.85, "CD-C1-01", size=6, ha="right", role="lineid", color=LS["CD"][0]); sh.hold(5.5, 1.78, "''' + H2 + '''", "OI-594"); sh.t(6.0, 1.78, "condensate to TK-WW-C1 (D-300) or its own tank", size=6, va="center", role="ref")
save(sh, "D-501_Residue_loop_flows_and_sizing", holdpos=(11.4, 3.55), holdw=[0.6, 3.95, 0.7], keypos=(11.4, 5.5), keycols=1)
_unused = (''')
s = edit(s, '_unused = (, keypos=(0.45, 1.15), keycols=3, keycolw=3.4)', '')
s = edit(s, 'thermal step, relief and nutrient return (E-194).")', 'thermal step, relief and nutrient return (E-194). Detail 1: commons cabin air and cooling.")')
open("d501_section_fw.py", "w", encoding="utf-8").write(s)
def sec(a, b, *eds):
    s = open(a, encoding="utf-8").read()
    for x, y in eds: s = edit(s, x, y)
    open(b, "w", encoding="utf-8").write(s)
sec("d205_section_eu_fv.py", "d205_section_fw.py", ('AL_KG = sum(float(r[-1]) for r in rows)', """_g4 = R488["g4"]["each_feeder"]; _i4 = [r[0] for r in rows].index("E-G4-01"); _o4 = rows[_i4]; _kg4 = float(_o4[-1]) * 600 / 1500; _vd4 = float(_o4[9]) * 0.5 * 1500 / 600   # E-488 (F5): 3 x 500 kcmil becomes two feeders of 2 x 300, half the current each
rows[_i4:_i4 + 1] = [(t, _o4[1], f"PNL-G4 normal, {p}", f1(_g4["kW"]), str(_g4["amps"]), str(_g4["breaker"]), "2 x 300 kcmil", f0(_g4["rating"]), _o4[8], f2(_vd4), f1(_kg4)) for t, p in (("E-G4-01", "half 1"), ("E-G4-04", "half 2"))]
AL_KG = sum(float(r[-1]) for r in rows)"""), ('sh.table(0.45, 9.75, ["Line", "From", "To"', 'sh.table(0.45, 9.8, ["Line", "From", "To"'),
    ('for r in rows[:-3]] + [s151 + ["E-177"]] * 3, size=6.0, rowh=0.158, title="Main, bus', 'for r in rows[:-3]] + [s151 + ["E-177"]] * 3, size=6.0, rowh=0.152, title="Main, bus'))
sec("d206_section_em.py", "d206_section_fw.py", ('    _y = _YC + _hw - _d if _top else _YC - _hw\n', '    _in = (_rr - (_rr ** 2 - (2.286 - 1.08) ** 2) ** 0.5) * _K   # E-488: the cabinet back stands where the section puts it, about 0.54 m in from the shell line (E-478)\n    _y = _YC + _hw - _in - _d if _top else _YC - _hw + _in\n'),
    ('_y + _d - 0.09 - 0.11 * _j, _part', '_y + _d - 0.16 - 0.1 * _j, _part'), ('_route(0.0, 6.525, _YC - 0.45,', '_route(0.0, 6.525, _YC - 0.31,'), ('_route(23.925, _Lsp, _YC - 0.45,', '_route(23.925, _Lsp, _YC - 0.31,'),
    ('_route(0.0, 2.175, _YC + 0.12, "#1f618d", "E-HAB-01", 1.1, below=True)', '_route(0.0, 2.175, _YC + 0.12, "#1f618d", "", 1.1, below=True); sh.t(_px(0.1), _YC + 0.41, "E-HAB-01", size=6, role="tag", color="#1f618d")'),
    ('cabinets drawn to their stand-in depth on one wall;', 'cabinets drawn where the section puts them, on one wall;'), ('estimated at 2.31 m long (1.67 m if the two bus-feeder breakers stack)', 'estimated at 1.86 m long with the two bus-feeder breakers stacked, which the second G4 feeder makes necessary (E-488; 2.50 m unstacked)'), ('("Module feeders: five ComPacT NSX dc"', '("Module feeders: six ComPacT NSX dc"'), ('"2.31 (stacked 1.67)"', '"1.86 stacked (2.50 not)"'), ('"MDP-01 breakers (E-152)"', '"MDP-01 breakers (E-152, E-488)"'), ('src_rows=[["E-152"]] * 4', 'src_rows=[["E-152", "E-488"]] * 4'))
sec("d203_403_section_dz.py", "d203_403_section_fw.py", ("""f"{R4['load_kW'][0]} to {R4['load_kW'][1]}", "E-135"), ("Peak load with harvest (kW)", f"{R4['peak_kW']}", "E-135")""", """"291.0 to 296.1", "E-485"), ("Peak with harvest, lights staggered / all on (kW)", "325.2 / 344.4", "E-485")"""),
    ("""f"{E135['R7']['radiator_peak_m2'][0]:,.0f} to {E135['R7']['radiator_peak_m2'][1]:,.0f}", "E-060")""", """"813 to 1,473", "E-485")"""))
sec("d207_section_da.py", "d207_section_fw.py", ('"500 A and 600 A feeders, highest magnetic version"', '"350 A to 600 A feeders, highest magnetic version"'))
sec("d204_section_dz.py", "d204_section_fw.py", ('"E-TX-01", label_pos', '"E-FSP-01", label_pos'), ('about 81 to 84% with the bigger crop plan', 'about 81 to 83% with the bigger crop plan'))
sec("d407_409_section_fi.py", "d407_409_section_fw.py", ('chilled water header, 10 degC supply', 'chilled water header, 4 degC supply'), ('("Coolant supply needed (degC)", "10", "E-138")', '("Coolant supply needed, as TCS-HAB (degC)", "4", "E-195, E-488")'),
    ("""f"{C2['free_cooling_below_C']:.0f}", "E-138")""", '"-1", "E-488")'), ('free cooling below 5 degC outside', 'pre-cools only; alone below -1 degC'),
    ('sh.hold(7.0, 6.05, "Coolant supply temperature set by the coil design (OI-101)", "OI-243", ha="center")', 'resolved_hold(sh, "Coolant supply temperature set by the coil design (OI-101)", "OI-243", "(E-488): 4 degC, the supply the room and commons coils are sized on")'),
    ("""f"{C2['chiller_COP_AHRI']}", "E-138")""", """f"{R488['twin']['cop35']}", "E-488")"""), ("""f"{C2['chiller_COP_40C']}", "E-138")""", """f"{R488['twin']['cop40']}", "E-488")"""),
    ("water near 10 degC, below the room's dew point. So the twin needs chillers; the dry coolers save energy only in cold weather (E-138).", "water at 4 degC, as on the Moon and Mars (E-195). So the twin needs chillers; the dry coolers only pre-cool. They could carry it alone below -1 degC, colder than Fresno's design cold of -0.3 degC (E-138, E-488)."),
    ("the dry cooler bank alone in cold weather; no water drawn", "the dry cooler bank pre-cools in cold weather; no water drawn"),
    ('r1(P10E["heat_kW"]), "E-339")', 'r1(P10E["heat_kW"]), "E-488")'), ('r1(P10E["chiller_kW"]), "E-339")', 'r1(P10E["chiller_kW"]), "E-488")'), ('r1(P10E["condenser_heat_kW"]), "E-339")', 'r1(P10E["condenser_heat_kW"]), "E-488")'),
    ('r1(P10E["unit_capacity_kW"]), "E-339")', 'r1(P10E["unit_capacity_kW"]), "E-488")'), ('r1(P10E["design_day_kW"]), "E-339")]', 'r1(P10E["design_day_kW"]), "E-488")]'), ('(E-138 method, E-339).", ["E-138", "E-339"])', '(E-138 method, E-488).", ["E-138", "E-488"])'))
sec("d510_512_section_ew.py", "d510_512_section_fw.py", ("cut(e[\"ref\"][\"unit\"], 58)", "cut(e[\"ref\"][\"unit\"], 58) + (\")\" if cut(e[\"ref\"][\"unit\"], 58).count(\"(\") > cut(e[\"ref\"][\"unit\"], 58).count(\")\") else \"\")"), ('asks CTL-PCS-01 to dim crop lights', 'asks each CTL-Gn to dim its lights'), ("{f0(T1['water_L_per_sol'])} L of water and", "{R488['galley']['per_sol_L']:.0f} L of water with the sinks (E-488) and"))
sec("d415_eb.py", "d415_section_fw.py", ('title="Tray carries to the shared cell (E-149)"', 'title="Tray carries to the shared cell (E-149; trays from E-485)"'), ('R2 = R149["R2"]["rooms"]\n', """R2 = {g: dict(r) for g, r in R149["R2"]["rooms"].items()}
for _g, _td in zip(("G1", "G2", "G3", "G4"), (2.16, 2.95, 2.80, 2.84)): R2[_g]["harvests_per_day"] = _td * 1.0275; R2[_g]["min_per_day"] = _td * 1.0275 * R2[_g]["round_trip_min"]   # E-488 (F30): trays a day of E-485, per sol
"""), ("f\"{f1(R149['R2']['carry_min_per_day'])} of", 'f"{f1(sum(r["min_per_day"] for r in R2.values()))} of'))
print("edits", n)
