# ---------------- D-204 (E-136; DR-51 [CL] proposed): reactor-to-base power chain, Moon and Mars ----------------
s136 = ["E-136"]; A1 = E136["R1"]; C2 = E136["R2"]; R3b = E136["R3"]
sh = S("D-204"); head(sh, "Moon and Mars: one channel per fission unit, drawn for unit 1; units 2 to 4 are identical. 3 kV ac, 3-phase, 1 kHz on the line; 160 V dc into MDP-01.")
yc = 8.6
sh.sym("source", 1.2, yc, tag="FSP-M-01", tag_pos=None, w=1.2, h=0.75, allow_text_over=True)
sh.t(1.2, yc + 0.12, "FSP-M-01", size=6.5, ha="center", weight="bold", role="tag", in_symbol=True); sh.t(1.2, yc - 0.03, "or FSP-MA-01", size=6, ha="center", role="ref", in_symbol=True); sh.t(1.2, yc - 0.17, "fission unit", size=6, ha="center", role="ref", in_symbol=True)
sh.line("E", [(1.8, yc), (2.15, yc)], arrow=False, unlabeled_ok=True)
sh.sym("box", 2.6, yc, tag="TX-UP-01", tag_pos=None, w=0.9, h=0.55, allow_text_over=True); sh.t(2.6, yc + 0.07, "TX-UP-01", size=6, weight="bold", ha="center", role="tag", in_symbol=True); sh.t(2.6, yc - 0.09, "step-up", size=6, ha="center", role="ref", in_symbol=True)
sh.line("E", [(3.05, yc), (3.35, yc)], arrow=False, unlabeled_ok=True); sh.sym("breaker", 3.45, yc, tag="CB-UP-01", tag_pos="above")
sh.line("E", [(3.55, yc), (6.15, yc)], "E-FSP-01", label_pos=(3.75, yc + 0.07), ha="left")
sh.t(4.6, yc - 0.17, "3.06 km cable, 3 conductors (two strands per phase)", size=6, ha="center", role="ref")
sh.t(1.2, yc + 0.72, "At the unit", size=7, weight="bold", ha="center", role="ref"); sh.t(7.9, yc + 0.72, "At the base: converter station", size=7, weight="bold", ha="center", role="ref")
sh.ax.plot([5.95, 5.95], [yc - 0.35, yc + 0.3], color="#7f8c8d", lw=0.8, ls=(0, (4, 3)), zorder=2)
sh.sym("box", 6.15, yc + 0.62, tag="SA-PCS-01", tag_pos=None, w=0.75, h=0.32, allow_text_over=True); sh.t(6.15, yc + 0.62, "SA-PCS-01", size=6, weight="bold", ha="center", va="center", role="tag", in_symbol=True)
sh.line("E", [(6.15, yc + 0.46), (6.15, yc)], arrow=False, unlabeled_ok=True)
sh.t(6.6, yc + 0.62, "surge arrester", size=6, va="center", role="ref")
sh.sym("breaker", 6.35, yc, tag="CB-AC-01", tag_pos="below")
sh.line("E", [(6.45, yc), (6.75, yc)], arrow=False, unlabeled_ok=True)
sh.sym("box", 7.2, yc, tag="TX-DN-01", tag_pos=None, w=0.9, h=0.55, allow_text_over=True); sh.t(7.2, yc + 0.07, "TX-DN-01", size=6, weight="bold", ha="center", role="tag", in_symbol=True); sh.t(7.2, yc - 0.09, "step-down", size=6, ha="center", role="ref", in_symbol=True)
sh.line("E", [(7.65, yc), (7.95, yc)], arrow=False, unlabeled_ok=True)
sh.sym("box", 8.45, yc, tag="REC-PCS-01", tag_pos=None, w=1.0, h=0.55, allow_text_over=True); sh.t(8.45, yc + 0.07, "REC-PCS-01", size=6, weight="bold", ha="center", role="tag", in_symbol=True); sh.t(8.45, yc - 0.09, "rectifier", size=6, ha="center", role="ref", in_symbol=True)
sh.line("E", [(8.95, yc), (9.4, yc), (9.4, 6.62)], "E-REC-01", label_pos=(9.47, 7.6), ha="left")
sh.sym("breaker", 9.4, 7.0, tag="K-OUT-01", tag_pos="right")
sh.sym("box", 7.2, yc - 0.62, tag="IMD-PCS-01", tag_pos=None, w=1.3, h=0.36, allow_text_over=True); sh.t(7.2, yc - 0.58, "IMD-PCS-01", size=6, weight="bold", ha="center", role="tag", in_symbol=True); sh.t(7.2, yc - 0.71, "insulation monitor", size=6, ha="center", role="ref", in_symbol=True)
# bus and other channels
sh.ax.plot([1.6, 9.7], [6.5, 6.5], color="k", lw=3.0, solid_capstyle="butt", zorder=4); sh.t(1.6, 6.63, "BUS-PCS, 160 V dc station bus", size=6.5, weight="bold", role="tag")
for k, x in enumerate((4.0, 5.7, 7.4)):
    tg = f"REC-PCS-0{k + 2}"; sh.sym("box", x, 7.35, tag=tg, tag_pos=None, w=1.5, h=0.45, allow_text_over=True, ref=True)
    sh.t(x, 7.4, tg, size=6, weight="bold", ha="center", role="tag", in_symbol=True); sh.t(x, 7.25, f"channel {k + 2}, as channel 1", size=6, ha="center", role="ref", in_symbol=True)
    sh.line("E", [(x, 7.12), (x, 6.62)], f"E-REC-0{k + 2}", label_pos=(x + 0.06, 6.85), ha="left")
sh.line("E", [(4.9, 6.38), (4.9, 5.6)], arrow=False, unlabeled_ok=True); sh.sym("breaker", 4.9, 5.5, tag="CB-PCS-01", tag_pos="right")
sh.line("E", [(4.9, 5.4), (4.9, 4.95)], "E-PCS-01", label_pos=(4.97, 5.15), ha="left")
sh.offsheet(5.2, 4.7, "D-200", "MDP-01", direction="right", text=None); sh.t(4.9, 4.5, "to MDP-01 main bus on D-200", size=6, ha="center", va="top", role="ref")
sh.sym("box", 2.4, 5.4, tag="CTL-PCS-01", tag_pos=None, w=1.5, h=0.5, allow_text_over=True); sh.t(2.4, 5.45, "CTL-PCS-01", size=6, weight="bold", ha="center", role="tag", in_symbol=True); sh.t(2.4, 5.3, "controls every breaker and rectifier", size=6, ha="center", role="ref", in_symbol=True)
sh.line("CW", [(8.45, 5.1), (8.45, 8.3)], "CW-PCS-01", label_pos=(8.52, 5.4), ha="left")
sh.t(8.45, 4.9, "coolant from the base loop (D-320)", size=6, ha="center", va="top", role="ref")
sh.hold(2.6, yc + 0.48, "Unit output interface: alternator voltage, frequency, transformer", "OI-240", ha="center")
sh.hold(8.45, yc + 0.48, "Transformer and rectifier mass, cooling, radiation qualification", "OI-240", ha="center")
sh.hold(4.85, yc - 0.42, "Cable jacket, connectors and surface routing protection", "OI-240", ha="center")
rows = [("Unit rating at its terminals (kW)", "100", "E-136"), ("Line voltage, 3-phase, 1 kHz (V)", "3,000", "E-136"), ("Line current per phase (A)", f"{A1['ac']['current_A']}", "E-136"),
        ("Cable loss limit (W/m)", f"{A1['loss_W_per_m']}", "E-136"), ("Cable loss (%)", f"{A1['loss_fraction'] * 100:.2f}", "E-136"), ("Conductor per phase, aluminium (mm2)", f"{A1['ac']['mm2_per_phase']}", "E-136"),
        ("Cable mass per unit (kg)", f"{A1['ac']['kg_per_unit']:,.0f}", "E-136"), ("Cable mass, four units (kg)", f"{A1['ac']['kg_four']:,.0f}", "E-136"),
        ("Chain efficiency, unit to bus (%)", f"{E136['chain']['eff_ac'] * 100:.1f}", "E-136"), ("Channel output (kW)", f"{C2['output_kW']}", "E-136"), ("Channel output at 160 V (A)", f"{C2['output_A_160V']:,.0f}", "E-136"),
        ("Station bus, four channels (A)", f"{C2['station_four_A']:,.0f}", "E-136"), ("Heat per channel, full load (kW)", f"{C2['heat_kW']}", "E-136"), ("Station heat, four channels (kW)", f"{C2['station_heat_kW']}", "E-136"),
        ("Unit rating for full power with one out, base converters counted (kW)", f"{json.load(open('../E157/results_E157.json'))['R2_rating_kWe']}", "E-157"),
        ("Moon cable buried 0.3 m: rise (K)", f"{R3b['moon_buried_dT_K'][1]:.0f} to {R3b['moon_buried_dT_K'][0]:.0f}", "E-136"), ("Moon cable on the surface: rise (K)", f"{R3b['surface_dT_K'][1]} to {R3b['surface_dT_K'][0]}", "E-136"),
        ("Mars cable buried 0.3 m: rise (K)", f"{R3b['mars_buried_dT_K']}", "E-136"), ("Same chain in dc: cable, four units (kg)", f"{A1['dc']['kg_four']:,.0f}", "E-136")]
sh.table(11.0, 10.0, ["Item", "Value", "Source"], rows, [3.1, 0.9, 0.7], src_rows=[[r[2]] for r in rows], size=6.0, rowh=0.15, title="Power chain basis (per unit unless stated)")
notes(sh, 11.0, 6.65, [("Alternating current at 3,000 V, the NASA lunar grid choice (one thousand cycles a second): transformers change voltage with no stacked switches, where dc at the old 2,800 V per pole needs 10 to 16 flight switches in series per pole. Cost: about 2.7 t more cable for four units (DR-51).", s136),
  ("Every stage is counted: step-up and step-down transformers at 98%, rectifier at 97.5%, cable loss. With the panel converters and cables inside the base counted too, one unit out dims the crop lights to about 81 to 83% with the bigger crop plan (D-201, D-203, E-216).", s136 + ["E-216"]),
  ("Moon cables lie on the surface; Mars cables are buried. Each phase is two strands, each no thicker than the 2.7 mm depth that current reaches at that frequency.", s136),
  ("Moon tags FSP-M-0n and PCS-M-01; Mars tags FSP-MA-0n and PCS-MA-01; the station is the same.", [])], w=5.6)
save(sh, "D-204_Power_chain_and_converter_station", holdpos=(0.6, 3.3), holdw=[0.6, 4.4, 0.7], keypos=(0.6, 4.45), keycols=1)
