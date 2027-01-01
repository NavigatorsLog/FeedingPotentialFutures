# ---------------- D-311 (E-188, DR-73): growth room air design and LED cold plates ----------------
R188 = json.load(open("../E485/tables/E188.json")); I188 = json.load(open("../E485/tables/E188_in.json")); K188 = json.load(open("../E485/tables/E188k.json"))
_s8 = ["E-188", "E-485"]; _s8d = ["E-188", "DR-73", "E-485"]; OB = R188["options"]["B"]["rooms"]
import math as _m
def _dew(T, RH):
    a, b = 17.62, 243.12; g_ = _m.log(RH) + a * T / (b + T); return b * g_ / (a - g_)
_DP = _dew(I188["T_day_C"], I188["RH_day"])
sh = S("D-311"); resolved_new(sh, _H152, "(E-374): bigger crop plan, see D-311"); head(sh, "Air flow, set points and the LED cold-plate branch for one growth room (typical G1 to G4); values per room in the tables. Not to scale.")
bnd(sh, 0.6, 4.95, 10.75, 9.7); sh.t(0.7, 9.5, "Detail 1: LED cold-plate branch, half loop A (half loop B alike: CW-Gn-17, CW-Gn-18, TCV-Gn-129, TT-Gn-130)", size=7, weight="bold", role="ref")
sh.offsheet(1.3, 8.6, "D-320", "CW-Gn-15", direction="left", text="from P-CW-Gn-A")
sh.line("CW", [(1.3, 8.6), (1.84, 8.6)], "CW-Gn-15", show_label=False); sh.line("CW", [(2.06, 8.6), (2.62, 8.6)], "CW-Gn-15", show_label=False)
sh.sym("control_valve", 1.95, 8.6, tag="TCV-Gn-119", tag_pos=None); sh.t(1.95, 9.05, "TCV-Gn-119", size=6, weight="bold", ha="center", role="tag"); sh.t(1.95, 8.40, "self-acting", size=6, ha="center", va="center", role="ref"); _pj = __import__("matplotlib.patches", fromlist=["Polygon"]).Polygon; sh.ax.add_patch(_pj([(2.62, 8.52), (2.62, 8.68), (2.95, 8.62), (2.95, 8.58)], fc="#fff", ec="k", lw=.8, zorder=7)); sh.ax.add_patch(_pj([(2.70, 8.74), (2.70, 8.46), (3.00, 8.54), (3.18, 8.54), (3.45, 8.48), (3.45, 8.72), (3.18, 8.66), (3.00, 8.66)], fc="#eef1f4", ec="k", lw=.9, zorder=5)); sh.t(3.07, 8.80, "jet", size=6, weight="bold", ha="center", role="ref", src=["E-564"])
sh.line("CW", [(3.45, 8.6), (4.4, 8.6)], "CW-Gn-15", label_pos=(3.95, 8.44))
sh.sym("instrument", 3.7, 9.1, tag="TT-Gn-120", letters="TT", loop="120"); sh.line("PC", [(3.7, 8.91), (3.7, 8.6)], arrow=False)
sh.sym("box", 5.6, 8.6, tag="HX-Gn-L", tag_pos=None, w=2.4, h=0.5, allow_text_over=True); sh.t(5.6, 8.66, "HX-Gn-L cold bars", size=6.5, weight="bold", ha="center", role="tag", in_symbol=True); sh.t(5.6, 8.47, "A: lamps at the hatch end, B: the rest", size=6, ha="center", role="ref", in_symbol=True)
sh.line("CW", [(6.8, 8.6), (7.6, 8.6), (7.6, 7.6), (1.3, 7.6)], "CW-Gn-16", label_pos=(5.4, 7.65)); sh.offsheet(1.3, 7.6, "D-320", "CW-Gn-16", direction="left", text="to HX-Gn A side")
sh.dot(2.81, 7.6, "CW"); sh.line("CW", [(2.81, 7.6), (2.81, 8.47)], "CW-Gn-16", show_label=False)
sh.t(2.6, 8.0, "return drawn in", size=6, ha="right", role="ref")
sh.sym("box", 5.6, 6.4, tag="CTL-Gn", tag_pos=None, w=1.2, h=0.3, ref=True, allow_text_over=True); sh.t(5.6, 6.4, "CTL-Gn (D-310)", size=6, weight="bold", ha="center", va="center", role="tag", in_symbol=True)
sh.line("SIG", [(3.89, 9.1), (4.2, 9.1), (4.2, 6.4), (5.0, 6.4)], arrow=False); sh.t(6.3, 6.4, "watches and warns; the valve needs no signal (E-564)", size=6, va="center", role="ref", src=["E-564"])
sh.t(7.9, 9.0, f"Supply held at 19 degC or warmer,", size=6, role="label", src=_s8); sh.t(7.9, 8.86, f"above the room dew point {_DP:.1f} degC,", size=6, role="label", src=_s8); sh.t(7.9, 8.72, "so the plates stay dry.", size=6, role="ref")
sh.t(7.9, 8.4, "Losing a half loop trips SIS-01,", size=6, role="ref"); sh.t(7.9, 8.26, "which switches the lights off (D-320).", size=6, role="ref")
sh.t(0.8, 5.5, "Air path: fans FN-Gn-A/B (D-310) supply through fine filter F-A-Gn and the coil, along a supply plenum, across each shelf,", size=6, role="ref")
sh.t(0.8, 5.35, "and back along a return plenum; flow per room and the canopy air speed are in the table below.", size=6, role="ref")
# room table (left, below detail)
_rw = []
for g in G:
    r = OB[g]; d = r["day"]
    _rw.append((g, f"{d['V_m3_s']:.1f}", f"{r['fan_kW_each']:.1f}", f"{r['v_canopy']:.2f}", f"{d['Tc']:.1f}", f"{d['dT']:.1f}", f"{r['cold_plate_kW']:.1f}", f"{r['night']['reheat_kW']:.1f}", f"{d['V_m3_s'] / I188['duct_v_m_s']:.2f}"))
yo = sh.table(0.6, 4.6, ["Room", "Air flow (m3/s)", "Each fan (kW)", "Canopy air (m/s)", "Coil leaving (degC)", "Supply below room (K)", "Cold plates (kW)", "Night reheat (kW)", "Each main duct (m2)"], _rw,
              [0.55, 0.95, 0.95, 1.05, 1.15, 1.25, 1.0, 1.05, 1.15], src_rows=[_s8d] * 4, size=6.0, rowh=0.155, title="Room air at peak, all lights on (DR-73: cold plates take 30% of LED power)")
# right column
_sp = [("Day: room temperature, humidity", "23 degC, 70% RH (vapour deficit 0.84 kPa)"), ("Night: room temperature, humidity", "20 degC, 75% RH at running load, drier at design load (E-521); fans at 0.3 m/s"),
       ("CO2 set point", "1,200 ppm with lights on; no supply in the dark"), ("Supply air", "at most 10 K below the room"), ("Room filter F-A-Gn", "fine filter, minimum efficiency reporting value 13"),
       ("Cold-plate coolant", "19 degC or warmer at TT-Gn-120, or shut (D-427)"), ("Main ducts", "6 m/s; supply and return each as in the table"), ("Reheat HTR-Gn", "night need under 1 kW; 12.5 kW for freeze (DR-69) and drying (E-521)")]
yr = sh.table(11.0, 10.0, ["Item", "Setting"], _sp, [2.2, 3.5], src_rows=[_s8] * len(_sp), size=6.0, rowh=0.155, title="Set points (E-188)")
_co = [(g, f"{v['uptake_kg_d']:.2f}", f"{v['peak_kg_d']:.2f}", f"{v['cap_kg_h']:.2f}", f"{v['hours_to_limit']:.1f}") for g, v in R188["K5"].items()]
yr = sh.table(11.0, yr - 0.45, ["Room", "Crop uptake (kg/d)", "In light (kg/d)", "RO-CO2-Gn cap (kg/h)", "To crew limit (h)"], _co, [0.55, 1.15, 1.0, 1.4, 1.2], src_rows=[_s8] * 4, size=6.0, rowh=0.155, title="CO2 supply by room (FCV-Gn-106; cap at twice the light-hours need)")
O = R188["options"]
_op = [(f"{k}: " + {"A": "air only", "B": "cold plates 30% (chosen)", "C": "cold plates 40%"}[k], f"{O[k]['rooms']['G4']['v_canopy']:.2f}", f"{max(O[k]['rooms'][g]['duct_share'] for g in G) * 100:.0f}", f"{max(O[k]['rooms'][g]['fan_kW_each'] for g in G):.1f}", "yes" if O[k]["feasible"] else "no") for k in "ABC"]
yr = sh.table(11.0, yr - 0.45, ["Option", "G4 canopy (m/s)", "Ducts, % of room", "Largest fan (kW)", "Passes"], _op, [1.9, 1.0, 1.05, 1.0, 0.6], src_rows=[_s8d] * 3, size=6.0, rowh=0.155, title="Options (best canopy air 0.3 to 0.7 m/s)")
_ko = [(g, f"{K188['K1'][g]['running_kW']:.1f}", f"{K188['K1'][g]['allowance_kW']:.1f}", f"{K188['K1'][g]['share'] * 100:.0f}", f"{K188['K2'][f'E-{g}-02']['start_A']}") for g in G]
yr = sh.table(11.0, yr - 0.45, ["Room", "Running (kW)", "Allowance (kW)", "Share (%)", "Largest start (A)"], _ko, [0.55, 1.05, 1.15, 0.85, 1.25], src_rows=[_s8] * 4, size=6.0, rowh=0.155, title="Electrical check with the new fans (E-178 method)")
R189 = json.load(open("../E485/tables/E189.json")); _s9 = ["E-189", "E-485"]
_tc = [(g, f"{v['B_Qs_m3_h']:.0f}", f"{v['B_charge_kg']:.1f}", f"{v['B_carbon_kg']:.1f}", f"{v['B_fan_W']:.0f}", f"{v['B_ppb_peak_with_exchange']:.1f}", f"{v['A_ppb_peak']:.0f}") for g, v in R189["H44"].items()]
yr = sh.table(11.0, yr - 0.45, ["Room", "Side flow (m3/h)", "Permanganate (kg)", "Carbon (kg)", "Fan (W)", "Peak (ppb)", "No filter (ppb)"], _tc, [0.55, 1.0, 1.05, 0.75, 0.6, 0.7, 0.85], src_rows=[_s9] * 4, size=6.0, rowh=0.155, title="Ethylene filter F-TC-Gn, side stream (E-189)")
notes(sh, 0.45, yo - 0.3, [
    ("Heat path (DR-73): cold plates take 30% of LED power straight into the room's coolant half loops (32 to 45% by E-564, with a bar behind every lamp: D-427); the rest of the lights' heat, the light absorbed by the crops and the equipment heat reach the coil through the air. Total heat to coolant is unchanged.", _s8d),
    (f"Air flow is set by the heat, except in G1, where the fans run a little faster to keep 0.20 m/s over the plants (E-482). The coil leaves air about 15 to 16 degC, just below the room dew point, so at peak it dries the room without reheat. Whole-bus restart with the new fans is {K188['K3']['drive']['A']} A against the 1,440 A relay overload limit.", _s8),
    ("Fan powers replace the E-178 planning values, which were scaled from an early study (E-009) whose base flow was too low. Ducted air across each shelf, not along the room, keeps the canopy speed in range; an airflow simulation is still needed.", _s8),
    ("Ethylene filter (E-189): fan FN-TC-Gn (D-310) draws room air through F-TC-Gn, activated carbon then potassium permanganate on alumina, 0.05 m deep at 0.5 m/s, and returns it to A-Gn-01. Crops make ethylene; 50 ppb cut wheat yield in tests, so the design limit is 10 ppb. One charge lasts the mission at the design rate (about 1,200 d); change it when a monthly check reads above 10 ppb, or yearly.", ["E-189"])], w=10.2, size=6.2)
resolved_new(sh, "Per-room light, air, water and feeder tables after wheat moves to G4 (E-482)", "(E-485, DR-199): refitted plan on 15 sheets"); resolved_new(sh, "Growth rooms: cooling pipes of the lamps, CW-Gn-15 to CW-Gn-18, not laid yet (E-563)", "(E-564): laid in all four rooms, see D-427"); sh.hold(11.75, 10.47, "Running load of each room: two estimates differ by up to 8% (E-485)", "OI-591"); sh.t(12.32, 10.47, "running loads only; other per-room figures: refitted crop plan (E-482, E-485)", size=6, role="ref", va="center", src=["E-485"])
save(sh, "D-311_Growth_room_air_and_LED_cold_plates", holdpos=(11.0, 3.45), holdw=[0.6, 4.3, 0.7], keypos=(0.45, 1.15), keycols=3, keycolw=3.4)
