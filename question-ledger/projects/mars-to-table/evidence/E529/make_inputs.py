"""E-529: writes inputs_E529.json. Every number has its source beside it (DR-136). AI safety gate not yet passed; human review required (DR-25)."""
import json
H = "usual handbook value, not looked up again"
I = dict(note="E-529 inputs. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Written BEFORE the freeze (DR-136).")
I["cabin"] = dict(kPa=dict(v=56.5, src="REQ-011, D-310"), O2_pct=dict(v=34, src="REQ-011, D-310"), need_pct=dict(v=37, src="D-611: maximum oxygen concentration at least 36% at 56.5 kPa, tested at 37%"), dew_C=dict(v=17.2, src="D-311"), room_C=dict(v=23, src="D-311"), O2_partial_kPa=dict(v=19.2, src="D-310"))
# metals: rho kg/m3, E GPa, Fy MPa, Fu MPa (Fu_w after welding), a 1e-6/K, bad = share by weight of Zn Cd Ni Cr Cu Co Ag Pb Al, percent (upper composition limit)
I["metals"] = {
 "Ti-2": dict(name="titanium grade 2 (UNS R50400)", rho=4510, E=103, Fy=275, Fu=345, Fu_w=345, a=8.6, bad=.4, Tmax=315, src="Fine Tubes, Smiths and Alleima data sheets, ASTM B338 minimums (SRC-428); residuals 0.4% total; Tmax " + H),
 "316L": dict(name="stainless steel 316L (UNS S31603)", rho=8000, E=193, Fy=170, Fu=485, Fu_w=485, a=16.0, bad=32., Tmax=371, src="ASTM A269 minimums, " + H + "; NASA-STD-6016C MPR 60: unstabilized austenitic steel not above 371 degC (SRC-425)"),
 "6061-T6": dict(name="aluminium 6061-T6", rho=2700, E=68.9, Fy=241, Fu=290, Fu_w=165, a=23.6, bad=98., Tmax=150, src="E-503 (241 MPa), E-527 (290 MPa); welded 165 MPa " + H),
 "Cu": dict(name="copper C12200", rho=8940, E=117, Fy=62, Fu=207, Fu_w=207, a=17., bad=99.9, Tmax=200, src=H + "; decoy"),
 "N04400": dict(name="nickel-copper alloy 400 (UNS N04400)", rho=8800, E=179, Fy=170, Fu=480, Fu_w=480, a=13.9, bad=97., Tmax=480, src=H),
 "N06230": dict(name="nickel alloy 230 (UNS N06230)", rho=8970, E=211, Fy=310, Fu=760, Fu_w=760, a=13.0, bad=85., Tmax=1150, src=H)}
# plastics: NASA maximum oxygen concentration at each pressure (kPa: percent)
S = "Hirsch and others, NASA White Sands, NTRS 20160001047, Table 2 (SRC-422)"
I["plastics"] = {
 "PTFE": dict(name="PTFE", moc={"48.3": 53, "85.2": 46, "101.4": 42}, src=S, rho=2160), "PCTFE": dict(name="PCTFE (Kel-F 81)", moc={"48.3": 76, "85.2": 56, "101.4": 53}, src=S, rho=2130),
 "PVDF pipe": dict(name="PVDF pipe (Sygef)", moc={"70.3": 34, "101.4": 34}, src=S, rho=1780), "PVDF foam": dict(name="PVDF foam (Zotek F30)", moc={"48.3": 47, "101.4": 37.5}, src=S, rho=30),
 "PTFE-glass": dict(name="PTFE-coated glass cloth (Armalon TG4060)", moc={"48.3": 50, "101.4": 35}, src=S, rho=2100), "PE": dict(name="polyethylene", moc={"48.3": 18, "85.2": 18, "101.4": 17}, src=S, rho=950),
 "EPDM": dict(name="EPDM rubber", moc={"48.3": 18, "85.2": 16, "101.4": 16}, src=S, rho=1150), "silicone": dict(name="silicone rubber", moc={"48.3": 28, "85.2": 23, "101.4": 21}, src=S, rho=1150),
 "Viton": dict(name="fluoroelastomer (Viton-A)", moc={"48.3": 29, "85.2": 21, "101.4": 21}, src=S, rho=1850), "nylon": dict(name="nylon (Zytel 42)", moc={"48.3": 25, "85.2": 23, "101.4": 23}, src=S, rho=1140),
 "acetal": dict(name="acetal (Delrin)", moc={"48.3": 13, "85.2": 12, "101.4": 11}, src=S, rho=1410), "PEI": dict(name="polyetherimide (Ultem 1000)", moc={"70.3": 24, "101.4": 21}, src=S, rho=1270),
 "aramid": dict(name="aramid cloth (Nomex 90-40)", moc={"70.3": 37, "101.4": 31.5}, src=S, rho=1380), "PVC": dict(name="hard PVC", moc={}, src="not in the table read; NASA-STD-6016C MPR 93 keeps it at or below 49 degC and in pressurized rooms", rho=1400), "ETFE": dict(name="ETFE", moc={}, src="not in the table read; D-611 TP-03 tests wire insulation", rho=1750)}
I["roots"] = dict(limit_pct=dict(v=1.0, src="CL"), list="Zn Cd Ni Cr Cu Co Ag Pb Al", src="NASA CP-2479 p. 26 (SRC-423): anything touching plant food or coil condensate is to be screened for these; rubber and Tygon toxic; Teflon used with success. NASA ICES-2019-106 p. 11 (SRC-424): bare metal gave nickel to the plant food in the Biomass Production Chamber")
I["oxygen"] = dict(ti_max_kPa=dict(v=35, src="NASA-STD-6016C MPR 67 (SRC-425)"))
I["silver"] = dict(src="SRC-224: titanium strips over 95% of silver biocide, stainless steel under 5%", barred=["Ti-2"])
I["walls_mm"] = dict(v=[.71, .89, 1.24, 1.65, 2.11, 3.05], src="inch tube gauges 0.028 to 0.120; ISS water lines used 0.028 and 0.035 in (SRC-426)")
I["rules"] = dict(burst=dict(v=4.0, src="CL, the 4.0 NASA practice asks of small lines, used for every size; JSC 65828 was read only in part (SRC-429)"), od_over_t=dict(v=120, src="CL, dents"), span_m=dict(v=1.0, src="floor beams every 1.0 m, D-803"), yield_f=dict(v=1.5, src="CL"),
 slope_eaten=dict(v=.0025, src="CL: sag may use a quarter of a 1% fall"), push_N=dict(v=685, src="SRC-390"), push_f=dict(v=1.25, src="CL, as E-512"), fittings=dict(v=[.15, .40], src="CL: joints, clamps, brackets"), water=dict(v=1000, src="textbook"), K=dict(v=2.2e9, src="textbook, bulk modulus of water"), dT=dict(v=30, src="CL: room swings 10 to 40 degC"), run_m=dict(v=6.5, src="longest main, E-527"))
# services: wet = what it touches; inside = in the cabin; P kPa; v m/s for the surge; T max degC; tubes (outside mm, metres in the base)
def s(what, wet, inside, P, v, T, tubes, src, **k): return dict(what=what, wet=wet, inside=inside, P=P, v=v, T=T, tubes=tubes, src=src, **k)
I["services"] = {
 "NS": s("plant food, pumped lines and drains", "roots", 1, 200, 1.2, 40, "routes_E527", "P: E-527 pump sums, rounded up [CL]; routes D-303"),
 "CD": s("condensate", "roots", 1, 150, 1.0, 40, [[38.1, 28], [12.7, 40]], "D-301 sizes; lengths 3D model and [CL]"),
 "NSR": s("recovered plant food, commons to rooms", "roots", 1, 200, 1.0, 40, [[12.7, 60]], "D-500; length [CL]"),
 "W": s("drinking-quality make-up water", "silver", 1, 350, 1.2, 40, [[12.7, 110]], "D-301: 100 to 300 kPa, surge under 50; length [CL]"),
 "WW": s("galley waste water", "waste", 1, 200, .65, 60, [[25.4, 45]], "D-301; length [CL]"),
 "CW": s("room cooling water", "water", 1, 500, 1.2, 25, [[38.1, 200], [57.2, 200], [12.7, 480], [101.6, 56]], "D-321 bores; 101.6 for 13.1 kg/s in the corridor [CL]; lengths 3D model (67 m a room under the floor) and [CL]"),
 "EM": s("emergency loop inside, glycol and water", "water", 1, 400, 1.6, 40, [[38.1, 110]], "D-331; length [CL]"),
 "HFE": s("emergency loop outside", "HFE", 0, 400, 1.6, 40, [[44.45, 40]], "D-331; length [CL]"),
 "HW": s("power-free heater loop, glycol", "water", 0, 120, .2, 120, [[25.4, 80]], "D-340; length [CL]; short runs outside"),
 "TM": s("freeze-water loop", "water", 1, 200, .5, 40, [[12.7, 80]], "E-426; length [CL]"),
 "MIST": s("fire mist water", "water", 1, 1600, 1.0, 60, [[19.05, 230]], "D-620; pressure and length [CL]"),
 "CO2": s("carbon dioxide", "dry gas", 1, 700, 0, 40, [[12.7, 110]], "D-310; pressure and length [CL]"),
 "N2": s("nitrogen push gas", "dry gas", 1, 1000, 0, 40, [[6.35, 60]], "D-321; after its regulator [CL]"),
 "AIR": s("breathing air", "dry gas", 1, 1000, 0, 40, [[9.53, 60]], "D-700; after its regulator [CL]"),
 "ME": s("methane, outside", "dry gas", 0, 1000, 0, 60, [[12.7, 100]], "D-340; after its regulator [CL]"),
 "OXL": s("oxygen after its regulator, outside", "pure oxygen", 0, 1000, 0, 60, [[12.7, 90]], "D-340 [CL]"),
 "OXH": s("oxygen before its regulator, outside", "pure oxygen", 0, 30000, 0, 60, [[12.7, 10]], "D-340; bottle pressure [CL], none on record"),
 "OG": s("digester gas with hydrogen sulfide", "wet H2S", 1, 10, 0, 60, [[25.4, 20]], "D-501"),
 "HOT": s("burner box and flue, 850 degC", "hot gas", 1, 10, 0, 850, [[50.8, 8]], "D-501"),
 "VENT": s("relief and vent stubs through the shell", "cabin air", 0, 80, 0, 40, [[101.6, 14]], "D-620; length [CL]")}
I["drain_checks"] = ["NS", "CD"]
I["panel"] = dict(n_room=91, w=.56, l=.86, d={"Moon": .10, "Mars": .05}, t_mm=.5, fittings_kg=1.0, uv_t=.052, HDPE_mm=3.0, src="E-507, E-510 and the 3D model (91 a room); wall and fittings E-423; UV loop E-426")
I["tray"] = dict(w=.55, l=.60, d=.10, t_mm=.5, rim_kg=.3, n=1080, plan_kg=[1.0, 3.0], src="E-400 (tray, 1.0 to 3.0 kg planned, 1,080 trays); wall and rim [CL]")
I["ducts"] = dict(t=[1.28, 1.44], src="E-512"); I["old"] = dict(M41=[2.67, 3.55], NS_Al_kg=1144, src="mass register v1.12; E-527: 286 kg a room")
I["foam"] = dict(k=.036, h=5.0, T_pipe=8, src="k " + H + " for closed-cell foam; air film 5 W/m2K [CL]; coldest supply 8 degC, D-321")
json.dump(I, open("inputs_E529.json", "w"), indent=1)
