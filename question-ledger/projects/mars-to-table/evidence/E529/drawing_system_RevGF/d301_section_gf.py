# ---------------- D-301 (E-185, DR-71): water-side sizes, set points and tank fittings ----------------
R185 = json.load(open("../E485/tables/E185.json")); P185 = json.load(open("../E485/tables/E185p.json")); I185 = json.load(open("../E485/tables/E185_in.json"))
_s = ["E-185", "E-485"]; _sd = ["E-185", "DR-71", "E-485"]
A185 = R185["options"]["A"]; SPL = R185["split"]; R187 = json.load(open("../E485/tables/E187.json")); _s7 = ["E-187"]
_GAL = R488["galley"]["per_day_kg"]; _GAL0 = R187["K5"]["galley_supply_kg_d"]; _HDR = A185["header_design_L_s"] - A185["galley_design_L_s"] + R187["W_C1_01_design_L_s"]
sh = S("D-301"); head(sh, "Make-up, reserve and tank fittings for the local condensate loop (DR-71). Detail 1 is typical for G1 to G4; detail 2 is the spine reserve. Not to scale.")
# ---- Detail 1: typical make-up and TK-NS-Gn fittings ----
bnd(sh, 0.6, 4.15, 6.3, 9.7); sh.t(0.7, 9.5, "Detail 1: make-up and tank fittings, TK-NS-Gn (typical G1 to G4)", size=7, weight="bold", role="ref")
sh.offsheet(0.8, 9.0, "D-300", "W-Gn-01", direction="right", text="from V-W-Gn")
sh.line("W", [(1.42, 9.0), (1.86, 9.0)], "W-Gn-01", label_pos=(1.64, 9.07))
sh.sym("orifice", 1.95, 9.0, tag="RO-W-Gn", tag_pos=None); sh.t(1.95, 8.84, "RO-W-Gn", size=6, weight="bold", ha="center", va="top", role="tag"); sh.t(1.5, 8.7, "3 mm bore", size=6, ha="center", va="top", role="label", src=_s)
sh.line("W", [(2.05, 9.0), (2.6, 9.0), (2.6, 8.66)], "W-Gn-01", show_label=False, arrow=False)
sh.sym("control_valve", 2.6, 8.55, tag="LCV-Gn-205", tag_pos=None, direction="down"); sh.t(2.45, 8.58, "LCV-Gn-205", size=6, weight="bold", ha="right", va="center", role="tag"); sh.t(2.45, 8.44, "FC; slow closing (table)", size=6, ha="right", va="center", role="label", src=_s)
sh.line("W", [(2.6, 8.44), (2.6, 7.78)], "W-Gn-01", show_label=False)
sh.ax.annotate("", xy=(2.38, 7.44), xytext=(2.38, 7.78), arrowprops=dict(arrowstyle="<|-|>,head_length=0.35,head_width=0.12", color="#333333", lw=0.7), zorder=7)
sh.t(2.32, 7.62, "air gap 50 mm", size=6, ha="right", va="center", role="label", src=_s)
sh.sym("box", 2.6, 7.36, tag=None, tag_pos=None, w=0.36, h=0.16); sh.t(2.3, 7.36, "air-gap funnel (BFP-Gn)", size=6, ha="right", va="center", role="ref")
sh.line("W", [(2.6, 7.28), (2.6, 7.1)], None, unlabeled_ok=True, arrow=False)
sh.sym("tank", 3.0, 6.0, tag="TK-NS-Gn", tag_pos=None, w=1.6, h=2.2, ref=True, allow_text_over=True)
sh.t(3.0, 6.6, "TK-NS-Gn", size=6.5, weight="bold", ha="center", role="tag", in_symbol=True); sh.t(3.0, 6.4, "0.80 m3 gross (E-490)", size=6, ha="center", role="ref", in_symbol=True)
sh.t(3.0, 6.1, "keeps 2 h of daytime use;", size=6, ha="center", role="ref", in_symbol=True); sh.t(3.0, 5.96, "room for all that drains back", size=6, ha="center", role="ref", in_symbol=True); sh.t(3.0, 6.25, "level 265 L, G2 225, G3 228 (E-527)", size=6, ha="center", role="ref", in_symbol=True)
sh.line("CD", [(4.6, 6.0), (3.8, 6.0)], "CD-Gn-02", label_pos=(4.2, 6.05)); sh.t(3.85, 5.83, "from UV-CD-Gn (D-300)", size=6, role="ref")
sh.sym("instrument", 4.45, 6.55, tag="AT-Gn-209", letters="AT", loop="209"); sh.line("PC", [(4.45, 6.36), (4.45, 6.0)], arrow=False); sh.t(4.67, 6.6, "EC, coolant", size=6, role="ref"); sh.t(4.67, 6.46, "leak check", size=6, role="ref")
sh.line("A", [(3.5, 7.1), (3.5, 7.49)], "A-Gn-10", label_pos=(3.56, 7.28), ha="left", arrow=False)
sh.sym("filter", 3.5, 7.7, tag="F-A-Gn", tag_pos=None, w=0.22, h=0.3); sh.t(3.7, 7.78, "F-A-Gn vent filter", size=6, weight="bold", role="tag"); sh.t(3.7, 7.64, "hydrophobic, to room air", size=6, role="ref")
sh.line("NS", [(2.2, 6.95), (1.4, 6.95), (1.4, 4.58)], "NS-Gn-06", label_pos=(1.8, 7.0)); sh.t(1.47, 6.2, "1-1/2 in", size=6, role="label", src=_s); sh.t(1.47, 6.05, "overflow", size=6, role="ref")
sh.line("NS", [(3.5, 4.9), (3.5, 4.8), (4.2, 4.8)], "NS-Gn-07", label_pos=(3.85, 4.62), arrow=False)
sh.sym("valve", 4.3, 4.8, tag="V-NS-Gn-D", tag_pos=None); sh.t(4.45, 4.84, "V-NS-Gn-D drain", size=6, weight="bold", role="tag"); sh.t(4.45, 4.7, "capped hose", size=6, role="ref")
sh.sym("box", 2.55, 4.48, tag=None, tag_pos=None, w=2.7, h=0.16, allow_text_over=True)
sh.t(2.55, 4.45, "drip pan, holds the largest tank plus 10%", size=6, ha="center", role="ref", in_symbol=True)
sh.sym("instrument", 5.65, 4.5, tag="LS-Gn-210", letters="LS", loop="210"); sh.line("PC", [(5.46, 4.48), (3.9, 4.48)], arrow=False)
sh.t(5.87, 4.5, "leak", size=6, va="center", role="ref")
sh.sym("box", 5.3, 5.55, tag="CTL-Gn", tag_pos=None, w=1.0, h=0.3, ref=True, allow_text_over=True); sh.t(5.3, 5.55, "CTL-Gn (D-310)", size=6, ha="center", va="center", weight="bold", role="tag", in_symbol=True)
sh.line("SIG", [(5.65, 4.69), (5.65, 5.4)], arrow=False); sh.line("SIG", [(5.3, 5.7), (5.3, 8.55), (2.9, 8.55)], arrow=False)
# ---- Detail 2: reserve TK-W-RES levels ----
vA = R185["reserve_tank_m3"]; LV = P185["level_volumes_L"]
bnd(sh, 6.7, 4.15, 10.75, 9.7); sh.t(6.8, 9.5, f"Detail 2: reserve TK-W-RES (spine), {vA:.2f} m3 gross", size=7, weight="bold", role="ref", src=_s)
X2, Y2, H2 = 7.85, 4.75, 4.2
sh.sym("tank", X2, Y2 + H2 / 2, tag="TK-W-RES", tag_pos=None, w=1.0, h=H2, ref=True, allow_text_over=True)
sh.t(X2, Y2 + H2 - 0.75, "TK-W-RES", size=6.5, weight="bold", ha="center", role="tag", in_symbol=True)
sh.t(X2, Y2 + 1.5, "freeze-tolerant", size=6, ha="center", role="ref", in_symbol=True); sh.t(X2, Y2 + 1.35, "liner", size=6, ha="center", role="ref", in_symbol=True)
_lv = [("overflow_lip_pct", "overflow lip (W-SP-04)", ""), ("high_alarm_pct", "high alarm", ""), ("fill_stop_pct", "fill stops; maximum fill", ""), ("fill_start_pct", "fill starts (LCV-SP-208)", ""),
       ("low_alarm_pct", "low alarm: crew told days left", ""), ("lowlow_pump_stop_pct", "low-low: P-W-RES stops, alarm", "")]
for k, lab, ex in _lv:
    pct = P185["levels"][k]; yy = Y2 + H2 * pct / 100 * 0.96
    sh.ax.plot([X2 + 0.5, X2 + 0.68], [yy, yy], color="k", lw=0.6)
    sh.t(X2 + 0.72, yy, f"{pct}%  {lab}, {LV[k]:,.0f} L" + (f" ({ex})" if ex else ""), size=6, va="center", role="label", src=_s)
sh.sym("instrument", 7.0, 6.4, tag="LT-SP-207", letters="LT", loop="207"); sh.line("PC", [(7.19, 6.4), (7.35, 6.4)], arrow=False)
sh.t(6.8, 9.25, "Levels as % of tank height", size=6, role="ref")
# ---- options table (left, under the details) ----
O = R185["options"]
_lab = {"A": "A, local loop (chosen, DR-71)", "B": "B, all condensate to habitat", "C": "C, local loop plus export line"}
_rows = [(_lab[n], f"{O[n]['M1_habitat_kg_d']:,.0f}", f"{O[n]['M2']['gross_m3']:.2f}", f"{O[n]['M3_autonomy_h_with_A_tank']:.0f}", f"{O[n]['M4_hatch_lines']}") for n in "ABC"]
yo = sh.table(0.6, 3.8, ["Condensate routing option", "Habitat load (kg/d)", "7 d reserve (m3)", "E-185 lasts (h)", "Hatch water lines"], _rows, [2.1, 1.1, 1.0, 1.05, 1.0], src_rows=[_sd] * 3, size=6.0, rowh=0.16, title="Condensate routing options (E-185); 15 crew use about 57 kg/d")
# ---- right column tables ----
T = lambda v: f"{v:.3f}"; I187p = json.load(open("../E485/tables/E187_in.json"))["pump_L_s"]
_ln = [("W-SP-01", "spine make-up header", "1/2", T(_HDR), "velocity at most 1.2 m/s"),
       ("W-Gn-01", "room make-up branch", "1/2", T(A185["branch_design_L_s"]["G4"]), "RO-W-Gn sets the flow"),
       ("W-C1-01", "galley supply", "1/2", T(R187["W_C1_01_design_L_s"]), "dishwasher fill (E-187)"),
       ("W-SP-02, -03", "reserve fill, reserve supply", "1/2", T(A185["header_design_L_s"]), "RO-W-SP on the fill"),
       ("CD-Gn-01", "coil condensate, gravity", "1-1/2", T(R185["K7"]["need_L_s"]), "1% slope, half full, Moon"),
       ("CD-Gn-02", "condensate to own tank", "1/2", f"{I185['pcd_flow_L_s']:.3f}", "P-CD-Gn rating"),
       ("NS-Gn-06", "TK-NS-Gn overflow", "1-1/2", T(A185["overflow_inflow_L_s"]), f"{A185['K3']['head_mm_moon']:.0f} mm head, Moon"),
       ("W-SP-04", "TK-W-RES overflow", "1-1/2", T(A185["overflow_inflow_L_s"] - I185["pcd_flow_L_s"]), "same rule"),
       ("WW-SP-01", "galley wastewater to habitat", "1", f"{I187p:.3f}", f"{R187['K4']['v_m_s']:.2f} m/s, pumped"),
       ("A-Gn-10", "tank vent (air)", "1/2", f"{R185['K9']['air_m3_s'] * 1000:.2f}", f"{R185['K9']['dp_kPa']:.1f} kPa in a depressurization")]
yr = sh.table(11.0, 10.0, ["Line", "Service", "Tube (in)", "Design flow (L/s)", "Basis"], _ln, [0.95, 1.6, 0.6, 1.0, 1.55], src_rows=[_s] * len(_ln), size=6.0, rowh=0.155, title="Line sizes (materials: D-805; orifices 3 mm bore)")
_mk = [(g, f"{SPL['plan']['makeup'][g]:.1f}", f"{SPL['bound']['makeup'][g]:.1f}", f"{SPL['food_kg_d'][g]:.1f}") for g in G]
_mk += [("C1 galley", f"{_GAL:.0f}", f"{_GAL:.0f}", ""), ("Total", f"{A185['reserve_draw_kg_d'] - I185['galley_kg_d'] + _GAL:.1f}", f"{A185['reserve_draw_bound_kg_d'] - I185['galley_kg_d'] + _GAL:.1f}", f"{I185['food_water_total_kg_d']:.0f}")]
yr = sh.table(11.0, yr - 0.39, ["Room", "Make-up, 98% recovery (kg/d)", "Make-up, 90% (kg/d)", "In food (kg/d)"], _mk, [0.9, 1.75, 1.3, 1.0], src_rows=[_s] * len(_mk), size=6.0, rowh=0.155, title="Make-up by room, without residue water (HOLD 36, HOLD 181)")
_sp = [("Habitat supply at W-SP-01 (by others)", "100 to 300 kPa above cabin (interface requirement)"),
       ("PT-SP-209: P-W-RES starts", "below 80 kPa above cabin for 10 s; LCV-SP-208 held shut"),
       ("P-W-RES duty", f"{A185['header_design_L_s']:.3f} L/s at 150 kPa above cabin"),
       ("Back to habitat supply", "every 30 min the pump stops for 10 s; stays off if 120 kPa holds"),
       ("Reserve test and turnover", "weekly: run on the reserve to 50%, then refill"),
       ("TK-CD-Gn; TK-RN-C1; P-NS-Gn", "0.12 m3; 0.19 m3; 4.4 to 8.3 L/s by room (E-490)"),
       ("Reserve water", f"{LV['fill_stop_pct']:,.0f} L at maximum fill; tank {O['A']['M2']['tank_kg']:.0f} kg (planning)"),
       ("Reserve lasts, growth rooms", f"{_W20['pause']:.1f} d with harvest paused; {_W20['days'][0]:.1f} to {_W20['days'][1]:.0f} d if not (E-487)"),
       ("XV-W-C1, galley branch", "shut while on the reserve; galley uses habitat stores"),
       ("Condensate treatment", "F-CD-Gn 5 um filter, then UV-CD-Gn 40 mJ/cm2 at 3 L/min"),
       ("AT-Gn-209, condensate EC", "alarm 0.1 dS/m: P-CD-Gn stops, condensate held"),
       ("Coil and condensate wetted parts", "titanium; no copper, zinc or nickel (D-805)"),
       ("LCV-Gn-205, LCV-SP-208", f"close in at least {R185["K8"]["t_close_min_s"]:.2f} s (set 2 s): surge under 50 kPa"),
       ("Air gap, each make-up outlet", "50 mm (rule: twice the bore, never under 25 mm)"),
       ("Pump suction, 56.5 kPa cabin", f"{R185['K6']['npsha_kPa']:.0f} kPa available, {R185['K6']['npshr_kPa']:.0f} kPa needed")]
yr = sh.table(11.0, yr - 0.39, ["Item", "Setting or value"], _sp, [1.95, 3.7], src_rows=[_s] * 5 + [['E-490']] + [_s] + [_s7] * 5 + [_s] * (len(_sp) - 12), size=6.0, rowh=0.155, title="Set points and values (E-185)")
_bo = {pl: I185["rho"] * gv * 0.025 ** 2 / I185["sigma"] for pl, gv in I185["g"].items()}
_cap1 = R185["K7"]["cap_L_s"]; _ks = P185["K7_select"]; _ov = A185["overflow_tube"]
_gr = [("CD-Gn-01, 1 in tube capacity (L/s)", f"{_cap1['Moon']:.3f}", f"{_cap1['Mars']:.3f}", f"{_cap1['Earth']:.3f}"),
       ("Smallest CD-Gn-01 tube (in)", _ks["Moon"][0], _ks["Mars"][0], _ks["Earth"][0]),
       ("Smallest overflow tube (in)", _ov["Moon"], _ov["Mars"], _ov["Earth"]),
       ("Drop-bridging check over 25 mm", f"{_bo['Moon']:.0f}", f"{_bo['Mars']:.0f}", f"{_bo['Earth']:.0f}")]
yr = sh.table(11.0, yr - 0.39, ["Gravity check", "Moon", "Mars", "Earth"], _gr, [2.6, 0.9, 0.9, 0.9], src_rows=[_s] * len(_gr), size=6.0, rowh=0.155, title="Gravity checks (one design used at all three sites)")
yn = notes(sh, 0.45, yo - 0.3, [
    ("DR-71: each room keeps its own condensate, so the spine carries only make-up; all condensate to the habitat would add " + f"{_R185['C1']['cond']:,.0f}" + " kg/d, about 43 times crew use. The table's reserve columns are E-185's: after E-187 the usable " + f"{_R185['reserve_tank_m3'] * 800:.0f}" + " L serves only the growth rooms. Water also leaves in crop residue (E-487), so CTL-SP pauses harvest while P-W-RES runs: " + f"{_W20['pause']:.1f} d at 98% recovery, {_W20['bound']:.1f} d at 90%.", _sd),
    ("Backflow (HOLD 29): an air gap at every make-up outlet, 50 mm above the funnel rim, which is the highest the water can reach with the overflow running. The plumbing-code rule is twice the outlet bore and never under 25 mm; on the Moon surface tension is still 14 times weaker than gravity over 25 mm, so a drop cannot bridge it.", _s),
    ("Overflows are sized at Moon gravity, where water drains slowest: a 1 in overflow, enough on Earth, would back up on the Moon. Every tank overflow and drain falls to a drip pan; LS-Gn-210 in the pan closes LCV-Gn-205, stops P-CD-Gn and alarms (D-700).", _s),
    ("Spine leak: leak cable LS-SP-211 runs under W-SP-01 in the spine and alarms (D-700); the crew shuts V-W-Gn and the rooms run on their own tanks. Vents follow the room pressure: in a 100 mm hole depressurization a vent passes about 0.94 L/s of air at 0.7 kPa.", _s),
    ("Galley drains fall through 25 mm air gaps (Food Code) into TK-WW-C1; P-WW-C1 returns 99 to 149 L/d of the galley's 154 kg/d (the rest leaves in food and steam, E-187, E-488).", _s + _s7)], w=10.2, size=6.2)
notes(sh, 11.0, 2.55, [("P-CD-Gn is a duty and standby pair; the standby starts on low flow at FT-Gn-206. If flow stays low, CTL-Gn shuts LCV-Gn-205, so one room cannot drain the shared supply and TK-W-RES (E-201, DR-79).", ["E-201"])], title="Condensate return guard", w=5.4, size=6.2)
save(sh, "D-301_Water_side_sizes_set_points_tank_fittings", keypos=(0.45, 1.15), keycols=3, keycolw=3.4)
