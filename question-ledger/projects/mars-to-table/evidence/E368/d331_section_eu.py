# ---------------- D-331 (DR-65, E-171): TCS-EM outside loop ----------------
R171 = json.load(open("../E171/results_E171.json")); _s171 = ["E-171", "DR-65"]
sh = S("D-331"); head(sh, "TCS-EM outside loop: low-freeze HFE-type fluid from the interface exchanger HX-EM-01 to the radiator banks; it never enters the cabin (DR-65).")
bnd(sh, 0.6, 4.1, 10.6, 9.5); sh.t(2.75, 9.33, "Outside the pressure shell, far end of the spine (DR-64, DR-65)", size=7, weight="bold", role="ref")
sh.line("HFE", [(9.3, 5.6), (0.9, 5.6), (0.9, 8.3), (1.45, 8.3)], "HFE-EM-03", label_pos=(5.0, 5.63))
sh.dot(1.6, 8.3, "HFE"); sh.line("HFE", [(1.45, 8.3), (2.1, 8.3)], "HFE-EM-03", show_label=False, arrow=False)
sh.line("HFE", [(1.6, 8.3), (1.6, 8.6)], "HFE-EM-05", label_pos=(1.52, 8.45), ha="right", arrow=False)
sh.sym("tank", 1.6, 8.8, tag="TK-EM-02", tag_pos=None, w=0.36, h=0.4); sh.t(1.38, 8.7, "TK-EM-02", size=6, weight="bold", ha="right", role="tag")
sh.line("HFE", [(1.6, 9.0), (1.6, 9.06)], "HFE-EM-05", show_label=False, arrow=False); sh.sym("psv", 1.6, 9.17, tag="PSV-EM-515", tag_pos="left")
sh.dot(2.1, 8.3, "HFE")
for X, yy in (("A", 8.7), ("B", 7.9)):
    sh.line("HFE", [(2.1, 8.3), (2.1, yy), (2.44, yy)], "HFE-EM-01", show_label=False, arrow=False)
    sh.sym("pump", 2.6, yy, tag=f"P-EM-02{X}", tag_pos="below")
    sh.line("HFE", [(2.76, yy), (3.09, yy)], "HFE-EM-01", show_label=False, arrow=False); sh.sym("check_valve", 3.2, yy, tag=f"CV-EM-02{X}", tag_pos=None); sh.t(3.2, yy + 0.16, f"CV-EM-02{X}", size=6, weight="bold", ha="center", va="bottom", role="tag")
    sh.line("HFE", [(3.31, yy), (3.6, yy), (3.6, 8.3)], "HFE-EM-01", show_label=False, arrow=False)
sh.dot(3.6, 8.3, "HFE"); sh.line("HFE", [(3.6, 8.3), (4.1, 8.3)], "HFE-EM-01", label_pos=(3.85, 8.14))
sh.sym("instrument", 3.85, 8.95, tag="FS-EM-510", letters="FS", loop="510"); sh.line("PC", [(3.85, 8.76), (3.85, 8.3)], arrow=False)
sh.sym("box", 4.9, 8.3, tag="HX-EM-01", tag_pos=None, w=1.6, h=0.85, ref=True, allow_text_over=True); sh.t(4.9, 8.44, "HX-EM-01", size=6.5, weight="bold", ha="center", role="tag", in_symbol=True); sh.t(4.9, 8.26, "interface exchanger", size=6, ha="center", role="ref", in_symbol=True); sh.t(4.9, 8.1, "glycol side: D-330", size=6, ha="center", role="ref", in_symbol=True)
sh.line("HFE", [(5.7, 8.3), (6.2, 8.3)], "HFE-EM-02", label_pos=(5.95, 8.14), arrow=False); sh.dot(6.2, 8.3, "HFE")
sh.sym("instrument", 6.0, 8.95, tag="TT-EM-509", letters="TT", loop="509"); sh.line("PC", [(6.0, 8.76), (6.0, 8.3)], arrow=False)
sh.line("HFE", [(6.2, 8.3), (6.2, 6.7)], "HFE-EM-02", show_label=False, arrow=False)
for j, (B, y) in enumerate((("A", 8.3), ("B", 7.5), ("C", 6.7))):
    if j: sh.dot(6.2, y, "HFE")
    sh.line("HFE", [(6.2, y), (6.6, y)], "HFE-EM-02", show_label=False, arrow=False)
    sh.sym("control_valve", 6.71, y, tag=f"XV-EM-51{j + 1}", tag_pos=None); sh.t(6.71, y - 0.13, f"XV-EM-51{j + 1} FO", size=6, weight="bold", ha="center", va="top", role="tag")
    sh.line("HFE", [(6.82, y), (7.45, y)], "HFE-EM-02", show_label=False)
    sh.sym("box", 8.15, y, tag=f"RAD-EM-01{B}", tag_pos=None, w=1.4, h=0.5, allow_text_over=True); sh.t(8.15, y + 0.06, f"RAD-EM-01{B}", size=6.5, weight="bold", ha="center", role="tag", in_symbol=True); sh.t(8.15, y - 0.11, f"radiator bank {B}", size=6, ha="center", role="ref", in_symbol=True)
    sh.line("HFE", [(8.85, y), (9.3, y)], "HFE-EM-03", show_label=False, arrow=False)
sh.dot(9.3, 7.5, "HFE"); sh.dot(9.3, 6.7, "HFE"); sh.line("HFE", [(9.3, 8.3), (9.3, 5.6)], "HFE-EM-03", show_label=False, arrow=False)
sh.sym("box", 4.6, 4.75, tag="CTL-EM", tag_pos=None, w=1.3, h=0.34, ref=True, allow_text_over=True); sh.t(4.6, 4.75, "CTL-EM (D-330)", size=6, ha="center", va="center", weight="bold", role="tag", in_symbol=True)
sh.line("SIG", [(6.0, 9.14), (6.0, 9.25), (9.8, 9.25), (9.8, 4.75), (5.25, 4.75)], arrow=False)
sh.line("SIG", [(5.25, 4.85), (5.95, 4.85), (5.95, 6.95), (6.71, 6.95), (6.71, 6.86)], arrow=False); sh.t(5.9, 5.0, "to XV-EM-511 to -513", size=6, ha="right", role="ref")
sh.t(0.75, 4.45, "CTL-EM keeps the outside fluid moving at all times and closes banks B and C (XV-EM-512, XV-EM-513) when the radiator outlet (TT-EM-509) runs cold, so a small load", size=6, role="ref")
sh.t(0.75, 4.31, "never meets the whole radiator. The bank valves fail open (FO): on loss of power or signal every bank is in service.", size=6, role="ref")
rows = [("Glycol/water 50/50 (freezes about -35 degC)", f"{R171['R1']['PGW50|moon']['kW'][0]:.1f} to {R171['R1']['PGW50|moon']['kW'][1]:.1f}", f"{R171['R1']['PGW50|mars']['kW'][0]:.1f} to {R171['R1']['PGW50|mars']['kW'][1]:.1f}"),
        ("HFE-type (freezes about -138 degC)", f"{R171['R1']['HFE7200|moon']['kW'][0]:.1f} to {R171['R1']['HFE7200|moon']['kW'][1]:.1f}", "none")]
y = sh.table(11.0, 10.0, ["Fluid in the radiator", "Moon night (kW)", "Mars night (kW)"], rows, [2.5, 0.95, 0.95], src_rows=[["E-171"]] * 2, size=6.2, title="Heat to keep the whole radiator from freezing (E-171)")
R173 = json.load(open("../E368/results_E173_P10.json")); R172 = dict(R1_R2=R173["R4"]["loops"], R3=R173["R4"]["hx"]); _i = R172["R1_R2"]["inside"]; _o = R172["R1_R2"]["outside"]
y = sh.table(11.0, y - 0.4, ["Loop sizing", "Inside (glycol/water)", "Outside (HFE-type)"], [
    ("Temperatures in and out (degC)", "25 to 15", "12 to 22"), ("Flow (kg/s)", f"{_i['m_kg_s']:.2f}", f"{_o['m_kg_s']:.2f}"), ("Pipe, nominal size (mm)", _i["pipe"][2:], _o["pipe"][2:]),
    ("Pump head (kPa)", f"{_i['head_kPa']}", f"{_o['head_kPa']}"), ("Pump power at full duty (kW)", f"{_i['pump_kW']:.2f}", f"{_o['pump_kW']:.2f}"),
    ("HX-EM-01 (50.4 kW): conductance, mean dT", f"{R172['R3']['UA_kW_K']:.1f} kW/K", f"{R172['R3']['LMTD_K']:.0f} K")],
    [2.3, 1.15, 1.15], src_rows=[["E-172", "E-173"]] * 6, size=6.2, title="Loop sizing (E-172, rerun in E-173)")
yn = notes(sh, 11.0, y - 0.35, [
  ("Two loops (DR-65): glycol/water inside the cabin (D-330), HFE-type fluid outside, joined at HX-EM-01. The outside fluid has a flammable range in air, so it stays outside the pressure shell. Inside fluid: glycol type and concentration not yet chosen; the HX-EM-01 sizing assumes a typical glycol/water mix (OI-335, R-06).", _s171),
  ("At night a radiator sized for the full survival load gets far too cold when only one room has tripped: with glycol/water the panels would freeze (E-171). The HFE-type fluid stays liquid on Mars; on the Moon the bank valves cut the radiator to one bank.", _s171),
  ("Standby heat on the Moon: the spine fan coils on TCS-EM (D-206) can run all the time and give the loop a steady load (E-169, E-171).", ["E-169", "E-171"]),
  ("Panels lie flat, facing up (E-174). On Mars they are cleaned after dust events so solar absorptance stays at or below 0.2; about 250 m2 then covers summer noon (DR-66).", ["E-174", "DR-66"]),
  ("Mars: robot brush RB-EM-01 cleans the banks about every 57 d (55 sols) and after dust events, called when the dust monitor AT-EM-516 reads about 15% cover (E-175).", ["E-175"]),
  ("Pumps P-EM-02A and P-EM-02B share the skid feeders of P-EM-01A and P-EM-01B (D-210), one on each essential bus.", ["DR-65"])], w=5.6)
resolved_new(sh, "Interface exchanger HX-EM-01 size, loop flows, temperatures and pump heads (both loops)", "(E-172): sized, see table on D-331")
sh.hold(1.1, 7.15, "Interface exchanger HX-EM-01 maker selection (duty and conductance on D-331)", "OI-121")
sh.hold(4.9, 9.12, "Outside fluid: HFE-7200 stock or a qualified replacement (maker ended production)", "OI-121", ha="center")
resolved_new(sh, "Mars radiator cleaning method and interval, and panel condition check", "(E-175): robot brush on a dust-monitor call and after dust events")
sh.hold(8.15, 9.12, "Mars radiator cleaning robot RB-EM-01: qualification in Mars dust and stowage", "OI-121", ha="center")
sh.sym("instrument", 10.15, 7.9, tag="AT-EM-516", letters="AT", loop="516"); sh.line("SIG", [(9.96, 7.9), (9.8, 7.9)], arrow=False)
sh.t(9.92, 7.55, "dust cover", size=6, ha="left", va="top", role="ref")
save(sh, "D-331_Emergency_loop_outside_PID", holdpos=(11.0, yn - 0.3), holdw=[0.6, 4.4, 0.7], keypos=(0.45, 3.6), keycols=3, keycolw=3.4)
