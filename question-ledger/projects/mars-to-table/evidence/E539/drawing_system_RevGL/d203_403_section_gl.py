# ---------------- Mars sheets (Rev BD, E-135; DR-50 [CL] proposed) ----------------
E135 = json.load(open("../E135/results_E135.json")); s135 = ["E-135"]
# D-203 Mars power one-line
sh = S("D-203"); head(sh, "Mars plan only. Four fission units feed the food system through high-voltage ac cables and a converter station (D-204); downstream of MDP-01 the one-lines D-200 and D-210 apply unchanged.")
for k, x in enumerate((1.55, 3.6, 5.65, 7.7)):
    tg = f"FSP-MA-0{k + 1}"
    sh.sym("source", x, 9.0, tag=tg, tag_pos=None, w=1.7, h=0.75, allow_text_over=True)
    sh.t(x, 9.07, tg, size=7, ha="center", weight="bold", role="tag", in_symbol=True); sh.t(x, 8.9, "fission unit", size=6, ha="center", role="ref", in_symbol=True); sh.t(x, 8.76, "shadow shield toward base", size=6, ha="center", role="ref", in_symbol=True)
    sh.line("E", [(x, 8.62), (x, 8.18)], arrow=False, unlabeled_ok=True); sh.sym("breaker", x, 8.1, tag=f"CB-FSP-MA-0{k + 1}", tag_pos="right")
    sh.line("E", [(x, 8.02), (x, 6.62)], f"E-FSPMA-0{k + 1}", label_pos=(x + 0.06, 7.6), ha="left")
    sh.t(x + 0.06, 7.35, "buried cable run", size=6, role="ref")
sh.ax.plot([0.6, 8.6], [7.0, 7.0], color="#7f8c8d", lw=0.8, ls=(0, (4, 3)), zorder=2); sh.t(8.7, 7.0, "stand-off: see table (not to scale)", size=6, va="center", role="ref")
sh.sym("box", 4.6, 6.2, tag="PCS-MA-01", tag_pos=None, w=7.0, h=0.8, allow_text_over=True)
sh.t(1.25, 6.42, "PCS-MA-01", size=7, weight="bold", role="tag", in_symbol=True); sh.t(1.25, 6.25, "converter station at the base: 3 kV ac in, 160 V dc out (D-204)", size=6, role="ref", in_symbol=True)
sh.line("E", [(4.6, 5.8), (4.6, 5.3)], "E-PCSMA-01", label_pos=(4.68, 5.55), ha="left")
sh.offsheet(4.9, 5.0, "D-200", "MDP-01", direction="right", text=None); sh.t(4.6, 4.8, "to MDP-01 main bus on D-200 (replaces PWR-HAB on Mars)", size=6, ha="center", va="top", role="ref")
sh.hold(7.75, 6.42, "Mars converter station rating, location and dust protection", "OI-239", ha="center")
sh.hold(1.55, 9.6, "Mars load-shed set points: harvest pause first, then light steps", "OI-239", ha="center")
R1 = E135["R1"]; R2 = E135["R2"]; R3 = E135["R3"]; R4 = E135["R4"]; Q = E136["R4"]; QA = E136["R1"]["ac"]
rows = [("Units (count)", "4", "E-135"), ("Rating per unit (kW)", "100", "E-135"), ("Installed (kW)", "400", "E-135"), ("Net, four units (kW)", f"{E136['R5']['net_four_kW']}", "E-136"),
        ("Net with one unit out (kW)", f"{Q['net_one_out_kW']}", "E-136"), ("Allowed with one unit out, 95% (kW)", f"{Q['allowed_kW']}", "E-136"),
        ("All loads, average (kW)", _rg(_A39["mars"]), "E-539"), ("All loads, peak, lights staggered / all on (kW)", f"{E39['R3']['mars']['worst_hour']:.1f} / {E39['R3']['mars']['worst_hour'] - _RP['peak_kW'] + _RC:.1f}", "E-539"),
        ("Transmission, 3-phase ac at 1 kHz (V, line to line)", "3,000", "E-136"), ("Conductor per phase, aluminium (mm2)", f"{QA['mm2_per_phase']}", "E-136"),
        ("Cable mass per unit (kg)", f"{QA['kg_per_unit']:,.0f}", "E-136"), ("Cable mass, four units (kg)", f"{QA['kg_four']:,.0f}", "E-136"),
        ("Stand-off, base to each unit (km)", f"{R2['standoff_km']}", "E-135"), ("Reactor dose over the 500-day stay (mSv)", f"{R2['stay_total_mSv']}", "E-135"),
        ("Fission, four units at the mass cap (t)", f"{R1['fission_t']:.0f}", "E-135"), ("Solar for the same load through the storm (t)", f"{R1['solar_full_t']}", "E-135")]
sh.table(11.0, 10.0, ["Item", "Value", "Source"], rows, [3.1, 0.9, 0.7], src_rows=[s135 for r in rows], size=6.2, title="Mars power basis")
notes(sh, 11.0, 6.35, [("Fission is the Mars baseline (DR-50): solar carrying the full food load through a global dust storm of 120 d weighs about twice the four reactors; NASA also chose fission as its primary Mars surface power (E-135).", s135),
  ("With one unit out the harvest cells keep running (DR-78) and, once every conversion loss is counted and with the bigger crop plan, crop lights dim to about 79 to 82%, panel converters inside the base included (E-539); with the CO2 freezers running, about 0.6 points less.", ["E-135", "E-136", "E-539"]),
  ("With two or more units out, crop lights dim in the steps of the Moon load-shed plan; the essential buses on D-210 are never shed.", ["E-091"]),
  ("Cables are buried 0.3 m deep: Mars soil carries their heat away with a rise of about 12 K (E-136).", ["E-136"])], w=5.6)
save(sh, "D-203_Mars_power_one_line", holdpos=(0.6, 3.6), holdw=[0.6, 4.4, 0.7], keypos=(0.6, 4.3), keycols=1)

# D-403 Mars site plan
sh = S("D-403"); sh.scale = "Not to scale"; head(sh, "Mars plan only: site arrangement in the northern mid-latitudes. The base is the D-400 arrangement unchanged; this sheet places what is outside it on Mars. Not to scale.")
bx, by = 5.2, 6.4
sh.sym("box", bx, by, tag="BASE-MA", tag_pos=None, w=2.6, h=1.9, allow_text_over=True); sh.t(bx - 1.22, by + 0.78, "BASE-MA", size=7, weight="bold", role="tag", in_symbol=True)
sh.t(bx - 1.22, by + 0.62, "vessels and spine as D-400", size=6, role="ref", in_symbol=True); sh.t(bx - 1.22, by + 0.48, "under regolith cover (D-610)", size=6, role="ref", in_symbol=True)
for i in range(3): sh.ax.add_patch(Rectangle((bx - 0.95 + i * 0.6, by + 0.02), 0.4, 0.38, fc="#eceff1", ec="k", lw=0.7, zorder=5))
for i in range(2): sh.ax.add_patch(Rectangle((bx - 0.95 + i * 0.6, by - 0.62), 0.4, 0.38, fc="#eceff1", ec="k", lw=0.7, zorder=5))
sh.ax.add_patch(Rectangle((bx - 1.05, by - 0.12), 1.95, 0.1, fc="#d6eaf8", ec="k", lw=0.7, zorder=5))
for k, (x, y) in enumerate(((1.4, 9.3), (1.4, 8.3), (1.4, 7.3), (1.4, 6.3))):
    tg = f"FSP-MA-0{k + 1}"; sh.sym("box", x, y, tag=tg, tag_pos=None, w=1.1, h=0.5, allow_text_over=True, ref=True); sh.t(x, y + 0.05, tg, size=6.5, weight="bold", ha="center", role="tag", in_symbol=True)
    sh.t(x, y - 0.13, "fission unit", size=6, ha="center", role="ref", in_symbol=True)
    _vx = bx - 1.95 + 0.12 * (3 - k); _ey = by + 0.45 - 0.25 * k
    sh.line("E", [(x + 0.55, y), (_vx, y), (_vx, _ey), (bx - 1.3, _ey)], f"E-FSPMA-0{k + 1}", label_pos=(2.1, y + 0.05), ha="left", arrow=False)
sh.t(0.75, 5.75, "units at the stand-off in the table, shields toward the base", size=6, role="ref")
sh.hold(1.4, 5.5, "Mars reactor siting: terrain shadow, berm option and cable route", "OI-239", ha="center")
sh.sym("box", 8.9, 9.0, tag="LP-MA-01", tag_pos=None, w=1.3, h=0.6, allow_text_over=True); sh.t(8.9, 9.07, "LP-MA-01", size=6.5, weight="bold", ha="center", role="tag", in_symbol=True); sh.t(8.9, 8.89, "landing pad, stabilized", size=6, ha="center", role="ref", in_symbol=True)
sh.ax.annotate("", xy=(8.9, 9.35), xytext=(10.2, 9.9), arrowprops=dict(arrowstyle="-|>", color="#7f8c8d", lw=1.0, ls="--"), zorder=4)
sh.t(8.9, 8.55, "approach from the side away from base and reactors", size=6, ha="center", role="ref"); sh.hold(8.9, 8.3, "Mars pad: stabilized surface, approach paths and berm", "OI-239", ha="center")
sh.sym("box", 8.9, 6.4, tag="RAD-EM-01", tag_pos=None, w=1.3, h=0.6, allow_text_over=True, ref=True); sh.t(8.9, 6.47, "RAD-EM-01", size=6.5, weight="bold", ha="center", role="tag", in_symbol=True); sh.t(8.9, 6.29, "emergency radiator", size=6, ha="center", role="ref", in_symbol=True)
sh.line("HFE", [(bx + 1.3, 6.4), (8.25, 6.4)], "HFE-EM-02", label_pos=(7.0, 6.45))
sh.t(8.9, 5.95, "flat, facing up; cleaned after dust (DR-66)", size=6, ha="center", role="ref", src=["DR-66"])
sh.sym("box", 8.9, 4.9, tag="TCS-HAB", tag_pos=None, w=1.6, h=0.6, allow_text_over=True, ref=True); sh.t(8.9, 4.97, "TCS-HAB", size=6.5, weight="bold", ha="center", role="tag", in_symbol=True); sh.t(8.9, 4.79, "radiator field (by others)", size=6, ha="center", role="ref", in_symbol=True)
sh.t(8.9, 4.45, "sized for the food-system peak heat", size=6, ha="center", role="ref")
sh.line("CW", [(bx + 1.3, 5.7), (8.9, 5.7), (8.9, 5.2)], "CW-HAB-01", label_pos=(7.0, 5.75))
sh.sym("box", bx + 0.55, by - 1.45, tag="CMP-CO2-MA1", tag_pos=None, w=1.4, h=0.4, allow_text_over=True); sh.t(bx + 0.55, by - 1.42, "CMP-CO2-MA1", size=6.5, weight="bold", ha="center", role="tag", in_symbol=True)
sh.line("CO2", [(bx + 0.55, by - 1.25), (bx + 0.55, by - 0.95)], "CO2-MA-01", label_pos=(bx + 0.62, by - 1.1), ha="left")
sh.t(bx + 0.55, by - 1.98, "outside air intake: filter, six CO2 freezers and a spare,\ncarbon monoxide check; CO2 to SK-CO2-HAB (E-535).\nBeside the habitat end, 15 m of cable (E-539)", size=6, ha="center", role="ref"); sh.hold(bx + 0.55, by - 2.24, "Mars CO2 intake: six freezers on paper; filter, dust purge and test open (E-535)", "OI-239", ha="center")
sh.sym("box", 2.2, 4.0, tag="ICE-MA", tag_pos=None, w=1.6, h=0.5, allow_text_over=True, ref=True); sh.t(2.2, 4.05, "ICE-MA", size=6.5, weight="bold", ha="center", role="tag", in_symbol=True); sh.t(2.2, 3.92, "shallow ground ice (by others)", size=6, ha="center", role="ref", in_symbol=True)
rows = [("Reactor stand-off, four units (km)", f"{R2['standoff_km']}", "E-135"), ("Stand-off if capped over the whole stay (km)", f"{R2['sens_whole_stay_cap_km']}", "E-135"),
        ("Landing pad stand-off (km)", f"{E135['R5']['pad_standoff_km']:.1f}", "E-135"), ("Food-system radiator field, peak (m2)", f"{_H39['moon']['radiator_m2'][0]:,.0f} to {_H39['mars']['radiator_m2'][1]:,.0f}", "E-539"),
        ("Emergency radiator, flat, cleaned (m2)", "about 250", "E-174"), ("CO2 make-up for the crops (kg/d)", "9.0", "E-088"),
        ("Outside air drawn for that CO2 (m3/min)", f"{E135['R6']['intake_m3_per_min']}", "E-135"), ("Solar array area, clear season (m2)", f"{E135['R1b']['area_clear_m2'][0]:,.0f} to {E135['R1b']['area_clear_m2'][1]:,.0f}", "E-135"),
        ("Solar array area, storm season (m2)", f"{E135['R1b']['area_storm_m2']:,.0f}", "E-135"), ("Surface stay (d)", "500", "E-135"), ("CO2 the six freezers catch, at best (kg/d)", "7.8", "E-535")]
sh.table(11.0, 10.0, ["Item", "Value", "Source"], rows, [3.1, 0.9, 0.7], src_rows=[[r[2]] for r in rows], size=6.2, title="Mars site basis")
notes(sh, 11.0, 7.4, [("Region: a northern mid-latitude plain with ground ice tens of centimetres down, such as Arcadia Planitia (DR-50); the exact site waits on site selection.", s135),
  ("Everything inside the base, from crops and racks to the safety functions, is the D-300 to D-700 design unchanged; this sheet adds only what is outside it on Mars.", []),
  ("A human-class lander blows ejecta about a kilometre in Mars air, so the pad is stabilized and sits twice that far from the base, with the reactors off its approach (E-135).", s135),
  ("Crop CO2 comes from the outside air, which is mostly CO2 (E-135). It is frozen out, not just compressed: a plain compressor would bring in the carbon monoxide of Mars air, 20 times what people may breathe on a long stay (E-535).", ["E-135", "E-535"]),
  ("The solar areas are shown only for comparison: the drawn baseline is fission (D-203).", s135),
  ("Dust, cold, storm and crew hazards are in the hazard register and remain for human review.", [])], w=5.6)
save(sh, "D-403_Mars_site_plan", holdpos=(0.6, 3.1), holdw=[0.6, 4.4, 0.7], keypos=(6.7, 3.7), keycols=1)
