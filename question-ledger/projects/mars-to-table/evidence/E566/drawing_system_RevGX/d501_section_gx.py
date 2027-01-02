# ---------------- D-501 (E-193, E-194): residue loop flows and sizing ----------------
R194 = json.load(open("../E373/p10/E194/results_E194.json")); R193 = json.load(open("../E373/p10/E193/results_E193.json")); _s3 = ["E-193"]; _s4 = ["E-194"]; _s34 = ["E-193", "E-194"]
_d = R194["digestate"]; _t = R194["T1"]; _k = R194["K70"]; _r = R194["K68"]; _n = R194["NIT_C1"]; _A = R193["routes"]["A"]
sh = S("D-501"); head(sh, "Residue loop flows and sizing for the anaerobic route kept in E-193: digester gas, scrubber, thermal step, relief and nutrient return (E-194). Detail 1: commons cabin air and cooling.")
_rows = [("Feed to BR-C1 (dry)", "7.33 kg/d (about 73 kg/d wet, 10% solids)", "E-485"),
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
_m26 = json.load(open("../E526/posthoc2_E526.json"))["mixed"]["8.8"]; _big = {0: "10.5 kg/d: 8.8 to BR-C1, 1.7 dry to TOX-C1", 4: "about 42 L", 7: f"{_m26['dryer']:.1f} kg/d water", 8: f"heat {_m26['burner_kW']:.1f} kW", 9: f"about {_m26['air_m3_h']:.1f} m3/h", 10: "70 m3/h", 12: "relief 2.1 m3/h", 14: f"half of the nitrogen in the waste ({100 * _m26['N_back']:.0f}%)"}
y = sh.table(0.45, 9.75, ["Item", "Planned growth", "Sized for, if wheat makes more straw (E-526)", "Source"], [(r[0], r[1], _big.get(k, ""), r[2]) for k, r in enumerate(_rows)], [3.0, 4.0, 3.2, 0.7], src_rows=[["E-485", "E-526"]] + [_s3 + ["E-526"]] + [_s4 + ["E-526"]] * 13, size=6.2, rowh=0.175, title="Residue loop flows (anaerobic route)")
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
_ar((16.05, 6.9), (16.05, 6.55), "#1e8449"); sh.t(16.05, 6.45, "NS-C1-01 to D-300", size=6, ha="center", va="top", role="ref")
sh.t(11.85, 6.1, "D-500 shows BR-C1, SCR-C1, TOX-C1 and TK-RN-C1; PR-C1, NIT-C1 and F-RN-C1 are added here. Pumps and places: D-428.", size=6, role="ref", src=["E-194"])
notes(sh, 0.45, y - 0.9, [
    ("Digester outage mode (E-203, DR-81): while BR-C1 is down, fresh residue goes each day straight to the TOX-C1 dryer, so none is held wet for more than a day. The dryer is rated for 75 kg/d of water (2.1 kW, outage only) against at most 65 kg/d to dry (E-203 rerun at 7.33 kg/d, E-487); the dried residue is burned at 850 degC for 2 s through CAT-C1 and the sorbent, giving about 1.3 kW back to the drying. Carbon returns to the crops as CO2 and potassium in the ash; the nitrogen (about 0.1 kg/d) is lost and dosing stock C makes it up. The exhaust carries the water to the habitat (IR-12).", ["E-203"]),
    ("Route (E-193): anaerobic digestion in BR-C1 under the CO2 blanket, as drawn, was the only route to pass all four rules; the 2.75 m3 vessel suits 2.25 g of volatile solids per litre per day. An aerobic tank would need the blanket removed; burning everything would lose the residue nitrogen.", _s3),
    ("Thermal step (E-194): TOX-C1 dries the pressed cake and oxidizes it with the biogas at 850 degC for 2 s; CAT-C1 then a sorbent for nitrogen and sulfur oxides clean the exhaust before A-C1-01. On average it gives off more heat than the drying needs. Supercritical water oxidation was rejected for its pressure; no thermal step would return no carbon or potassium.", _s4),
    ("Nutrient return (E-194): press liquor is nitrified in NIT-C1 (moving-bed carrier, cabin air), ash is dissolved in it in TK-RN-C1, it is filtered at F-RN-C1 and tested, then sent on NS-C1-01. Returned directly, its ammonium would be about 19% of crop nitrogen, above the 10% that lettuce and pepper tolerate; nitrified, under 1%. As planned, its organic carbon (about 150 mg/L) is above the 100 mg/L target, so it returns only after a test shows it is met (HOLD).", _s4),
    ("Planning values: residue make-up, hydrogen sulfide level, press solids, heating value, excess air, nitric oxide conversion, sorbent and media capacity, vessel design pressure, nitrification rate.", _s34), ("Measured wheat stands grow 1.4 to 2.3 times the plant we plan. Fan, relief valve, scrubber and burner are sized for 10.5 kg/d (DR-213). Straw is burned only in the ten brightest hours, so that the oxygen balance holds (E-526).", ["E-526", "DR-213"])], w=10.9, size=6.3)
# ---- Detail 1 (E-487, F21): commons cabin air and cooling
bnd(sh, 0.45, 1.55, 10.75, 3.95); sh.t(0.55, 3.76, "Detail 1: commons cabin air and cooling (E-191, DR-94)", size=7, weight="bold", role="ref")
sh.offsheet(0.6, 3.25, "D-700", "A-C1-09", direction="right", text="from spine A-SP-01"); sh.line("A", [(1.22, 3.25), (1.79, 3.25)], "A-C1-09", show_label=False, arrow=False); sh.sym("valve", 1.9, 3.25, tag="XV-C1-31", tag_pos=None); sh.t(1.9, 3.1, "XV-C1-31 FC", size=6, weight="bold", ha="center", va="top", role="tag")
sh.line("A", [(2.01, 3.25), (2.69, 3.25)], "A-C1-09", label_pos=(2.35, 3.3), arrow=False); sh.sym("smoke_damper", 2.8, 3.25, tag="DMP-C1-03", tag_pos=None); sh.t(2.8, 3.06, "DMP-C1-03 FC", size=6, weight="bold", ha="center", va="top", role="tag"); sh.line("A", [(2.91, 3.25), (3.75, 3.25)], "A-C1-09", show_label=False)
sh.sym("box", 5.85, 2.75, tag="C1", tag_pos=None, w=4.2, h=1.6, ref=True, allow_text_over=True); sh.t(7.85, 3.4, "C1 commons cabin", size=6.5, weight="bold", ha="right", role="tag", in_symbol=True)
sh.t(3.85, 3.42, "300 m3/h; 670 at meals; 360 or more", size=6, role="ref", in_symbol=True, src=["E-191", "DR-94", "E-487"]); sh.t(3.85, 3.3, "while the mill box fills with CO2", size=6, role="ref", in_symbol=True, src=["E-487"])
sh.sym("box", 5.4, 2.65, tag="FCU-C1", tag_pos=None, w=1.0, h=0.42, allow_text_over=True); sh.t(5.4, 2.68, "FCU-C1", size=6.5, weight="bold", ha="center", role="tag", in_symbol=True); sh.t(5.4, 2.53, "fan and coil", size=6, ha="center", role="ref", in_symbol=True)
sh.line("A", [(4.2, 2.65), (4.9, 2.65)], "A-C1-11", label_pos=(4.5, 2.7)); sh.line("A", [(5.9, 2.65), (6.6, 2.65)], "A-C1-11", show_label=False); sh.t(6.65, 2.65, "8,600 m3/h round the cabin,", size=6, va="center", role="ref", in_symbol=True, src=["E-191"]); sh.t(6.65, 2.52, "17 kW at the cooking peak", size=6, va="center", role="ref", in_symbol=True, src=["E-191"])
for _x, _lt, _lp, _g in ((6.55, "AT", "425", "CO2"), (7.0, "AT", "427", "O2"), (7.45, "AT", "404", "CO")): sh.sym("instrument", _x, 3.12, tag=f"{_lt}-C1-{_lp}", letters=_lt, loop=_lp, scale=0.75, ref=True); sh.t(_x, 2.94, _g, size=6, ha="center", va="top", role="ref", in_symbol=True)
sh.line("A", [(7.95, 3.25), (8.24, 3.25)], "A-C1-10", show_label=False, arrow=False); sh.sym("smoke_damper", 8.35, 3.25, tag="DMP-C1-05", tag_pos=None); sh.t(8.35, 3.06, "DMP-C1-05 FC", size=6, weight="bold", ha="center", va="top", role="tag"); sh.line("A", [(8.46, 3.25), (8.89, 3.25)], "A-C1-10", label_pos=(8.68, 3.3), arrow=False); sh.sym("valve", 9.0, 3.25, tag="XV-C1-32", tag_pos=None); sh.t(9.02, 3.1, "XV-C1-32 FC", size=6, weight="bold", ha="center", va="top", role="tag"); sh.line("A", [(9.11, 3.25), (9.4, 3.25)], "A-C1-10", show_label=False); sh.t(10.65, 3.76, "Smoke in C1, or hand switch HS-C1-361, shuts both dampers and both valves (E-540)", size=6, ha="right", role="ref", src=["E-540"]); sh.hold(10.3, 2.75, "Smoke valves: build and time one, count false alarms, fire review (E-543)", "OI-634"); sh.offsheet(9.4, 3.25, "D-700", "A-C1-10", direction="right", text="to spine A-SP-02")
sh.offsheet(0.6, 2.2, "D-100", "CW-C1-03", direction="right", text="from CW-SP-01"); sh.line("CW", [(1.22, 2.2), (5.1, 2.2), (5.1, 2.44)], "CW-C1-03", label_pos=(2.6, 2.24)); sh.line("CW", [(5.7, 2.44), (5.7, 2.2), (9.4, 2.2)], "CW-C1-04", label_pos=(8.5, 2.24)); sh.offsheet(9.4, 2.2, "D-100", "CW-C1-04", direction="right", text="to CW-SP-02")
sh.line("CD", [(5.4, 2.44), (5.4, 1.75)], "CD-C1-01", show_label=False); sh.t(5.34, 1.85, "CD-C1-01", size=6, ha="right", role="lineid", color=LS["CD"][0]); resolved_new(sh, "Commons fan coil condensate path and moisture duty (E-487)", "(E-490): to TK-WW-C1 through an air gap; coil 17.1 kW"); sh.t(5.5, 1.78, "to TK-WW-C1 through an air gap (D-300), at most 10 kg/h; not to the crops (E-490). Places: D-513", size=6, va="center", role="ref", src=["E-490"])
save(sh, "D-501_Residue_loop_flows_and_sizing", holdpos=(11.4, 3.55), holdw=[0.6, 3.95, 0.7], keypos=(11.4, 5.5), keycols=1)

