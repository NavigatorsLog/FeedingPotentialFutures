# ---------------- D-302 (E-186, DR-72): nutrient dosing and residue transfer ----------------
R186 = json.load(open("../E372/water/E186/results_E186.json")); P186 = json.load(open("../E372/water/E186/posthoc_E186.json")); I186 = json.load(open("../E372/water/E186/inputs_frozen.json"))
_s6 = ["E-186"]; _s6d = ["E-186", "DR-72"]
sh = S("D-302"); head(sh, "Nutrient stocks, dosing control and residue transfer for one growth room (typical G1 to G4). Not to scale.")
# ---- Detail 1: dosing ----
bnd(sh, 0.6, 4.6, 6.6, 9.7); sh.t(0.7, 9.5, "Detail 1: three-channel dosing, typical Gn", size=7, weight="bold", role="ref")
_xs = {"A": 1.3, "B": 2.5, "C": 3.7}; _lid = {"A": "NS-Gn-10", "B": "NS-Gn-08", "C": "NS-Gn-09"}
_lab = {"A": "calcium salts", "B": "phosphate, sulfate", "C": "acid, nitrogen"}
for k, x in _xs.items():
    sh.sym("stock", x, 8.75, tag=f"TK-STK-Gn-{k}", tag_pos=None); sh.t(x, 9.08, f"TK-STK-Gn-{k}", size=6, weight="bold", ha="center", role="tag"); sh.t(x, 8.42, _lab[k], size=6, ha="center", va="top", role="ref")
    sh.line("NS", [(x, 8.27), (x, 7.8)], _lid[k], label_pos=(x + 0.06, 8.03), ha="left", rot=90, arrow=False)
    if k != "B": sh.line("NS", [(x, 7.8), (2.5, 7.8)], None, unlabeled_ok=True, arrow=False)
sh.dot(2.5, 7.8, "NS"); sh.line("NS", [(2.5, 7.8), (2.5, 7.56)], None, unlabeled_ok=True, arrow=False)
sh.sym("pump", 2.5, 7.4, tag="P-DOS-Gn", tag_pos=None, direction="down"); sh.t(2.72, 7.45, "P-DOS-Gn", size=6, weight="bold", role="tag"); sh.t(2.72, 7.31, "three heads, 2 L/h each", size=6, role="label", src=_s6)
sh.line("NS", [(2.5, 7.24), (2.5, 6.25)], "NS-Gn-03", label_pos=(2.56, 6.75), ha="left")
sh.sym("tank", 2.5, 5.75, tag="TK-NS-Gn", tag_pos=None, w=1.2, h=0.95, ref=True, allow_text_over=True); sh.t(2.5, 5.78, "TK-NS-Gn (D-300)", size=6, weight="bold", ha="center", role="tag", in_symbol=True)
for j, (lt, lp, prop) in enumerate((("AT", "202", "EC"), ("AT", "203", "pH"))):
    yy = 6.0 - 0.6 * j; sh.sym("instrument", 0.95, yy, tag=f"AT-Gn-{lp}", letters=lt, loop=lp, ref=True); sh.t(0.95, yy - 0.22, prop, size=6, ha="center", va="top", role="ref")
    sh.line("PC", [(1.14, yy), (1.9, yy)], arrow=False)
sh.sym("box", 4.9, 5.5, tag="CTL-Gn", tag_pos=None, w=1.1, h=0.3, ref=True, allow_text_over=True); sh.t(4.9, 5.5, "CTL-Gn (D-310)", size=6, weight="bold", ha="center", va="center", role="tag", in_symbol=True)
sh.line("SIG", [(0.7, 4.85), (4.9, 4.85), (4.9, 5.35)], arrow=False); sh.line("SIG", [(0.76, 5.4), (0.7, 5.4)], arrow=False); sh.line("SIG", [(0.76, 6.0), (0.7, 6.0), (0.7, 4.85), (0.95, 4.85)], arrow=False)
sh.line("SIG", [(4.9, 5.65), (4.9, 7.0), (2.62, 7.0), (2.62, 7.27)], arrow=False)
sh.sym("instrument", 5.9, 6.6, tag="AT-Gn-208", letters="AT", loop="208", ref=True); sh.t(5.9, 6.38, "EC, safety", size=6, ha="center", va="top", role="ref")
sh.sym("box", 5.9, 7.9, tag="SIS-01", tag_pos=None, w=0.9, h=0.26, ref=True, allow_text_over=True); sh.t(5.9, 7.9, "SIS-01 (D-600)", size=6, weight="bold", ha="center", va="center", role="tag", in_symbol=True)
sh.line("SIG", [(5.9, 6.79), (5.9, 7.77)], arrow=False); sh.line("SIG", [(5.45, 7.9), (4.4, 7.9), (4.4, 7.0)], arrow=False)
sh.t(4.45, 8.05, "trip stops P-DOS-Gn", size=6, role="ref")
# ---- Detail 2: residue route ----
bnd(sh, 6.9, 4.6, 10.75, 9.7); sh.t(7.0, 9.5, "Detail 2: residue route (DR-72)", size=7, weight="bold", role="ref")
sh.sym("tray", 8.0, 8.8, tag="TRAY-Gn", tag_pos=None, w=1.4, allow_text_over=True); sh.t(8.0, 8.77, "TRAY-Gn harvest", size=6, ha="center", weight="bold", role="tag", in_symbol=True)
sh.line("SOL", [(8.0, 8.72), (8.0, 8.15)], "SOL-Gn-01", label_pos=(8.06, 8.45), ha="left", arrow=True)
sh.sym("box", 8.0, 7.95, tag="BIN-R-Gn", tag_pos=None, w=1.0, h=0.36, allow_text_over=True); sh.t(8.0, 7.98, "BIN-R-Gn", size=6, ha="center", weight="bold", role="tag", in_symbol=True); sh.t(8.0, 7.84, "lidded, carried", size=6, ha="center", role="ref", in_symbol=True)
sh.line("SOL", [(8.0, 7.77), (8.0, 6.9)], "SOL-Gn-01", show_label=False, arrow=True); sh.t(8.08, 7.3, "hatch, spine, C1 hatch", size=6, role="ref")
sh.offsheet(8.0, 6.75, "D-500", "SOL-C1-03", direction="right", text="BR-C1 or MUSH-C1")
sh.t(7.0, 6.15, f"Bin holds up to {R186['bin_capacity_kg']:.1f} kg", size=6, role="label", src=_s6); sh.t(7.0, 6.0, "of wet residue (20 kg carry limit).", size=6, role="ref")
sh.t(7.0, 5.75, "Carry the same shift as the harvest;", size=6, role="ref"); sh.t(7.0, 5.6, "no wet residue stored in a room.", size=6, role="ref")
# ---- left bottom: by-room table ----
_R = R186["rooms"]; _E = R186["residue"]
_rw = []
for g in G:
    r = _R[g]; ev = _E[g]["events"]; mb = max(e["bins"] for e in ev.values()); mm = max(e["min"] for e in ev.values())
    _rw.append((g, f"{r['dry_biomass_kg_d']:.2f}", f"{r['high']['A_L_d'] + r['high']['B_L_d']:.2f}", f"{r['high']['C_L_d']:.2f}", f"{r['tank_L_30d']['A']:.0f} / {r['tank_L_30d']['B']:.0f} / {r['tank_L_30d']['C']:.0f}", f"{_E[g]['dry_kg_d']:.2f}", f"{mb}", f"{mm}"))
_rw.append(("Total", f"{sum(_R[g]['dry_biomass_kg_d'] for g in G):.1f}", f"{sum(_R[g]['high']['A_L_d'] + _R[g]['high']['B_L_d'] for g in G):.1f}", f"{sum(_R[g]['high']['C_L_d'] for g in G):.1f}", "", f"{R186['C1']['total']:.2f}", "", ""))
yo = sh.table(0.6, 4.25, ["Room", "Dry growth (kg/d)", "Stocks A plus B (L/d)", "Acid C (L/d)", "Tanks A / B / C, 30 d (L)", "Residue dry (kg/d)", "Bins per harvest", "Carry (min)"], _rw,
              [0.6, 1.05, 1.25, 0.85, 1.5, 1.1, 0.95, 0.75], src_rows=[_s6d] * len(_rw), size=6.0, rowh=0.155, title="By room (stock use at the high uptake case; largest harvest event)")
# ---- right column ----
cA = R186["stocks_g_per_L"]["A"]; cB = R186["stocks_g_per_L"]["B"]; cC = R186["stocks_g_per_L"]["C"]
_rc = [("A", "calcium nitrate (tetrahydrate)", f"{cA['Ca(NO3)2.4H2O']:.0f}"), ("A", "magnesium nitrate (hexahydrate)", f"{cA['Mg(NO3)2.6H2O']:.0f}"), ("A", "iron chelate", "trace"),
       ("B", "potassium nitrate", f"{cB['KNO3']:.0f}"), ("B", "monopotassium phosphate", f"{cB['KH2PO4']:.0f}"), ("B", "magnesium sulfate (heptahydrate)", f"{cB['MgSO4.7H2O']:.0f}"), ("B", "boron, manganese, zinc, copper, molybdenum", "trace"),
       ("C", "nitric acid (mol/L)", f"{cC['HNO3_mol_per_L']:.1f}"), ("C", "ammonium nitrate", f"{cC['NH4NO3_g_per_L']:.0f}")]
yr = sh.table(11.0, 10.0, ["Stock", "Content", "g/L"], _rc, [0.6, 3.4, 0.8], src_rows=[_s6] * len(_rc), size=6.0, rowh=0.155, title="Replacement stocks (in plant-uptake ratio; trace elements by tissue content)")
_hg = I186["hoagland_half_mM"]
_st = [("Potassium nitrate", f"{_hg['KNO3']:.1f}"), ("Calcium nitrate", f"{_hg['Ca(NO3)2.4H2O']:.1f}"), ("Magnesium sulfate", f"{_hg['MgSO4.7H2O']:.1f}"), ("Monopotassium phosphate", f"{_hg['KH2PO4']:.1f}"), ("Nitrogen, as a check (mg/L)", f"{R186['C2']['N_mg_L']:.0f}")]
yr = sh.table(11.0, yr - 0.45, ["Starting solution (half-strength Hoagland)", "mM"], _st, [3.4, 0.8], src_rows=[_s6] * len(_st), size=6.0, rowh=0.155, title="Fill and refill of TK-NS-Gn")
_sp6 = [("EC set point, held with stocks A and B", "1.2 dS/m, band 0.1 dS/m"), ("pH set point, held with acid C", "5.8 (band 5.6 to 6.0)"), ("EC high-high, AT-Gn-208 through SIS-01", "2.0 dS/m: P-DOS-Gn stops"),
        ("Dosing", "short pulses, then wait for mixing"), ("Stock refill", "every 30 d, mixed from dry salts with condensate"), ("Solution check", "weekly ion analysis; recipe trimmed to it")]
yr = sh.table(11.0, yr - 0.45, ["Item", "Setting"], _sp6, [2.6, 3.1], src_rows=[_s6] * len(_sp6), size=6.0, rowh=0.155, title="Control set points (E-186)")
K4 = R186["K4"]
_ck = [("Salt use, from crop uptake (kg/d)", f"{K4['tissue_kg_d'][0]:.2f} to {K4['tissue_kg_d'][1]:.2f}"), ("Salt use, BVAD rate for grown food (kg/d)", f"{K4['bvad_kg_d'][0]:.2f} to {K4['bvad_kg_d'][1]:.2f}"),
       ("Over the mission, before recycling (t)", f"{R186['mission_salt_t_500d'][0]:.2f} to {R186['mission_salt_t_500d'][1]:.2f}"), ("Residue, all rooms (kg/d dry)", f"{R186['C1']['total']:.2f}")]
yr = sh.table(11.0, yr - 0.45, ["Check", "Value"], _ck, [3.4, 2.3], src_rows=[_s6] * len(_ck), size=6.0, rowh=0.155, title="Two independent looks at salt use agree")
notes(sh, 0.45, yo - 0.3, [
    ("Method after the Kennedy Space Center biomass chamber: a modified half-strength Hoagland solution, strength held by a complete replacement stock and pH by dilute nitric acid. Stocks A and B are kept apart: mixed at stock strength, calcium and sulfate or phosphate would form solids.", _s6),
    ("The acid channel C also carries the nitrogen the salts do not; part of it is ammonium nitrate, which slows the pH rise. Its share is a planning value until a grow test measures the acid the crops actually need.", _s6),
    ("DR-72: residue is carried by hand in lidded bins. The largest event, G3 peanut, is 7 bins and about 42 min once every 52 d; across all rooms carrying averages about 8 min a day.", _s6d),
    ("Fertilizer is already in the cost model at about 0.61 t net of recycling (E-034), inside this range at half recycled. These ranges are on the earlier crop basis; on the DR-87 plan E-217 gives about 1.1 to 2.2 t over 500 d (IR-14, D-610), to be re-sized with HOLD 154 (R-06). Wetted parts in contact with acid C: fluoropolymer.", _s6),
    ("DR-140, E-408: an automatic dissolver makes stocks A and B from dry salts; crew load salts, clean its filter and keep a weekly hand EC cross-check (a failed sensor once overdosed a test greenhouse). " + sh.hold_label("Plant-care automation sizing: salt dissolver, room cameras, straw cutter (E-408)", "OI-544") + ".", ["E-408"])], w=10.2, size=6.2)
sh.hold(11.75, 10.47, "Per-room light, air, water and feeder tables after wheat moves to G4 (E-482)", "OI-583"); sh.t(12.32, 10.47, "per-room figures are from before 15 places of wheat moved to G4 (E-482)", size=6, role="ref", va="center", src=["E-482"])
save(sh, "D-302_Nutrient_dosing_and_residue_transfer", holdpos=(11.0, 3.2), holdw=[0.6, 4.2, 0.7], keypos=(0.45, 1.15), keycols=3, keycolw=3.4)
