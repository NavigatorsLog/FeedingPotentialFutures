# ---------------- D-501 (E-193, E-194): residue loop flows and sizing ----------------
R194 = json.load(open("../E373/p10/E194/results_E194.json")); R193 = json.load(open("../E373/p10/E193/results_E193.json")); _s3 = ["E-193"]; _s4 = ["E-194"]; _s34 = ["E-193", "E-194"]
_d = R194["digestate"]; _t = R194["T1"]; _k = R194["K70"]; _r = R194["K68"]; _n = R194["NIT_C1"]; _A = R193["routes"]["A"]
sh = S("D-501"); head(sh, "Residue loop flows and sizing for the anaerobic route kept in E-193: digester gas, scrubber, thermal step, relief and nutrient return (E-194).")
_rows = [("Feed to BR-C1 (dry)", "6.88 kg/d (about 69 kg/d wet)", "E-046"),
         ("Methane at standard conditions", f"{_A['design']['ch4_m3_d_STP']:.2f} m3/d ({_A['low']['ch4_m3_d_STP']:.2f} to {_A['high']['ch4_m3_d_STP']:.2f})", "E-193"),
         ("Biogas on OG-C1-02 at cabin pressure", f"{_k['design']['biogas_m3_h']:.2f} m3/h, peak about {_k['high']['peak_m3_h']:.1f}", "E-194"),
         ("Hydrogen sulfide in biogas", "1,000 ppm design, 3,000 high", "E-194"),
         ("SCR-C1 iron oxide (180 d at 3,000 ppm)", f"about {_k['high']['media_L']:.0f} L", "E-194"),
         ("Digestate (dry)", f"{_d['dry_kg_d']:.1f} kg/d", "E-194"),
         ("PR-C1 press to 25% solids", f"cake {_d['cake_kg_d']:.1f} kg/d, liquor {_d['liquor_kg_d']:.0f} kg/d", "E-194"),
         ("TOX-C1 drying", f"{_d['evap_kg_d']:.1f} kg/d water, {_d['drying_kW']:.2f} kW", "E-194"),
         ("TOX-C1 oxidation (cake and biogas)", f"850 degC for 2 s; heat {_t['heat_total_kW']:.2f} kW", "E-194"),
         ("Combustion air from EN-C1-01", f"about {_t['comb_air_m3_h']:.1f} m3/h", "E-194"),
         ("FN-C1-02 (EN-C1-01 and EN-C1-03)", f"{_k['FN_C1_02_m3_h']:.0f} m3/h", "E-194"),
         ("Exhaust nitric oxide after the sorbent", f"about {_t['NO_after_sorbent_g_d']:.1f} g/d", "E-194"),
         ("BR-C1 design, normal, PSV-C1-01", f"{_r['design_kPa_g']:.0f} kPa gauge; {_r['normal_dp_kPa']:.1f} kPa above EN-C1-03; set {_r['psv_set_kPa_g']:.0f} kPa gauge, {_r['relief_capacity_m3_h']:.1f} m3/h", "E-194"),
         ("NIT-C1 nitrifier", f"{_n['N_g_d']:.0f} g/d N; tank {_n['tank_m3']:.2f} m3, carrier {_n['carrier_m3']:.2f} m3; {_n['o2_kg_d']:.2f} kg/d O2", "E-194"),
         ("Returned to the crops", f"N about {100*_n['returned_N_share_of_crop']:.0f}% of crop need (ammonium under 1%); K about {_n['K_returned_g_d']:.0f} g/d", "E-194")]
y = sh.table(0.45, 9.75, ["Item", "Value", "Source"], _rows, [4.2, 5.8, 0.9], src_rows=[["E-046"]] + [_s3] + [_s4] * 13, size=6.2, rowh=0.175, title="Residue loop flows (anaerobic route)")
sh.hold(0.45, y - 0.25, "Recovered nutrient organic carbon and ammonium proven by test before return", "OI-99"); sh.t(0.95, y - 0.25, "return quality is shown by test, not at the desk", size=6, role="ref", va="center")
sh.hold(0.45, y - 0.5, "TOX-C1 raw-residue mode: burnout, nitric oxide and top-up power by maker or test", "OI-99"); sh.t(0.95, y - 0.5, "digester outage mode (note 1): burning dried raw residue alone, proven by maker or test", size=6, role="ref", va="center")

from matplotlib.patches import Rectangle as _RB
def _bx(x, y, tag, sub):
    sh.ax.add_patch(_RB((x - 0.47, y - 0.2), 0.94, 0.4, fill=False, ec="k", lw=1.0, zorder=5)); sh.t(x, y + 0.03, tag, size=6.3, ha="center", weight="bold", in_symbol=True); sh.t(x, y - 0.13, sub, size=6, ha="center", role="ref", in_symbol=True)
def _ar(p, q, c="#555555"): sh.ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="-|>", color=c, lw=0.9), zorder=4)
sh.t(11.85, 10.05, "Residue loop block flow (E-194)", size=7.5, weight="bold")
_bx(12.3, 9.3, "SCR-C1", "H2S media"); _bx(12.3, 8.3, "BR-C1", "digester"); _bx(13.55, 8.3, "PR-C1", "screw press"); _bx(14.8, 9.3, "TOX-C1", "dry, oxidize")
_bx(16.05, 9.3, "CAT-C1", "then sorbent"); _bx(13.55, 7.1, "NIT-C1", "nitrifier"); _bx(14.8, 7.1, "TK-RN-C1", "dissolve ash"); _bx(16.05, 7.1, "F-RN-C1", "filter, test")
_ar((12.3, 8.5), (12.3, 9.1), "#922b21"); sh.t(12.36, 8.72, "biogas", size=6, role="ref")
_ar((12.77, 9.3), (14.33, 9.3), "#922b21"); sh.t(13.55, 9.36, "to burner", size=6, ha="center", role="ref")
_ar((12.77, 8.3), (13.08, 8.3), "#6e2c00"); sh.t(12.6, 8.0, "digestate", size=6, role="ref")
_ar((14.02, 8.4), (14.6, 9.1), "#6e2c00"); sh.t(14.4, 8.55, "cake", size=6, role="ref")
_ar((13.55, 8.1), (13.55, 7.3), "#6e2c00"); sh.t(13.61, 7.72, "liquor", size=6, role="ref")
_ar((14.8, 9.1), (14.8, 7.3), "#6e2c00"); sh.t(14.86, 7.95, "ash", size=6, role="ref")
sh.ax.annotate("", xy=(14.4, 9.45), xytext=(13.0, 9.72), arrowprops=dict(arrowstyle="-|>", color="#6e2c00", lw=0.9, ls="--"), zorder=4); sh.t(12.95, 9.8, "outage: fresh residue", size=6, role="ref", src=["E-203"])
_ar((15.27, 9.3), (15.58, 9.3), "#566573"); sh.t(15.42, 9.55, "exhaust", size=6, ha="center", role="ref")
_ar((16.05, 9.5), (16.05, 9.85), "#566573"); sh.t(16.05, 9.92, "to A-C1-01", size=6, ha="center", role="ref")
_ar((14.02, 7.1), (14.33, 7.1), "#6e2c00"); _ar((15.27, 7.1), (15.58, 7.1), "#6e2c00")
_ar((16.05, 6.9), (16.05, 6.55), "#1e8449"); sh.t(16.05, 6.45, "NS-C1-01 to crops", size=6, ha="center", va="top", role="ref")
sh.t(11.85, 6.1, "D-500 shows BR-C1, SCR-C1, TOX-C1 and TK-RN-C1; PR-C1, NIT-C1 and F-RN-C1 are added here.", size=6, role="ref", src=["E-194"])
notes(sh, 0.45, y - 0.9, [
    ("Digester outage mode (E-203, DR-81): while BR-C1 is down, fresh residue goes each day straight to the TOX-C1 dryer, so none is held wet for more than a day. The dryer is rated for about 61 kg/d of water (about 1.7 kW, outage only; E-203, earlier residue basis: on the bigger crop plan's residue the water is about 62 kg/d, so re-rate with margin under HOLD 158, R-06); the dried residue is burned at 850 degC for 2 s through CAT-C1 and the sorbent, giving about 1.3 kW back to the drying. Carbon returns to the crops as CO2 and potassium in the ash; the nitrogen (about 0.1 kg/d) is lost and dosing stock C makes it up. The exhaust carries the water to the habitat (IR-12).", ["E-203"]),
    ("Route (E-193): anaerobic digestion in BR-C1 under the CO2 blanket, as drawn, was the only route to pass all four rules; the 2.75 m3 vessel suits 2.25 g of volatile solids per litre per day. An aerobic tank would need the blanket removed; burning everything would lose the residue nitrogen.", _s3),
    ("Thermal step (E-194): TOX-C1 dries the pressed cake and oxidizes it with the biogas at 850 degC for 2 s; CAT-C1 then a sorbent for nitrogen and sulfur oxides clean the exhaust before A-C1-01. On average it gives off more heat than the drying needs. Supercritical water oxidation was rejected for its pressure; no thermal step would return no carbon or potassium.", _s4),
    ("Nutrient return (E-194): press liquor is nitrified in NIT-C1 (moving-bed carrier, cabin air), ash is dissolved in it in TK-RN-C1, it is filtered at F-RN-C1 and tested, then sent on NS-C1-01. Returned directly, its ammonium would be about 19% of crop nitrogen, above the 10% that lettuce and pepper tolerate; nitrified, under 1%. As planned, its organic carbon (about 150 mg/L) is above the 100 mg/L target, so it returns only after a test shows it is met (HOLD).", _s4),
    ("Planning values: residue make-up, hydrogen sulfide level, press solids, heating value, excess air, nitric oxide conversion, sorbent and media capacity, vessel design pressure, nitrification rate.", _s34)], w=10.9, size=6.3)
save(sh, "D-501_Residue_loop_flows_and_sizing", keypos=(0.45, 1.15), keycols=3, keycolw=3.4)
