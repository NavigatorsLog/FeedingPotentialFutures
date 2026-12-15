"""E-406 night operating rule. Usage: python3 run_E406.py out.json. AI safety gate not yet passed; human review required (DR-25)."""
import json, os, sys, math, io, contextlib, importlib.util
H = os.path.dirname(os.path.abspath(__file__)); I = json.load(open(os.path.join(H, "inputs_E406.json")))
spec = importlib.util.spec_from_file_location("e405", os.path.join(H, I["e405"]["path"])); m = importlib.util.module_from_spec(spec)
argv = sys.argv; sys.argv = ["x", "/tmp/_e406_405.json"]; cwd = os.getcwd(); os.chdir(os.path.join(H, "..", "E405"))
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(m)
os.chdir(cwd); sys.argv = argv
G = ["G1", "G2", "G3", "G4"]; R = {}
R["control"] = dict(limit=m.R["rule"]["limit_from_O2"], G2_empty=m.R["design"]["G2"]["empty_room_min_mmHg"], PASS=m.R["rule"]["limit_from_O2"] == 0 and abs(m.R["design"]["G2"]["empty_room_min_mmHg"] - 127.04) < 0.005)
B = I["boost"]; g_ = I["gate"]
R["R1"] = {g: m.nmax(g, Q=B["design_m3_h"])["N_max"] for g in G}; R["R1"]["PASS"] = all(R["R1"][g] >= B["crew"] for g in G)
R["R2"] = dict(unboosted={g: m.nmax(g, x0=g_["night_unboosted_true_pct"] / 100)["N_max"] for g in G},
               boosted={g: m.nmax(g, x0=g_["boosted_true_pct"] / 100, Q=B["design_m3_h"])["N_max"] for g in G},
               read_unboosted_pct=round(g_["night_unboosted_true_pct"] + g_["sensor_error_pct"], 2), read_boosted_pct=round(g_["boosted_true_pct"] + g_["sensor_error_pct"], 2))
R["R2"]["PASS"] = all(R["R2"]["unboosted"][g] >= 2 for g in G) and all(R["R2"]["boosted"][g] >= B["crew"] for g in G)
D = I["duct"]; lim = D["spine_capacity_m3_h"] * (1 - D["margin"])
both = B["design_m3_h"] + D["meal_boost_m3_h"] + D["trunk_m3_h"]
Dbr = math.sqrt(4 * B["design_m3_h"] / 3600 / (math.pi * D["v_m_s"]))
R["R3"] = dict(boost_plus_trunk=B["design_m3_h"] + D["trunk_m3_h"], limit_with_margin=lim, fits=B["design_m3_h"] + D["trunk_m3_h"] <= lim,
               with_meal_boost=both, capacity=D["spine_capacity_m3_h"], interlock_needed=both > D["spine_capacity_m3_h"], branch_D_m=round(Dbr, 3),
               branch_now_m=D["branch_D_now_m"], branch_fits=Dbr <= D["overhead_limit_m"])
F = I["fan"]; q = B["design_m3_h"] / 3600
R["R4"] = dict(fan_kW=[round(q * F["dp_Pa"][0] / F["eta"][1] / 1000, 3), round(q * F["dp_Pa"][1] / F["eta"][0] / 1000, 3)])
C = I["co2"]; crew_kg_h = C["crew_kg_d"] * C["crew_n"] / 24; crop_kg_h = C["crop_dark_mol_h_max"] * 44.01 / 1000
R["R5"] = dict(crop_co2_kg_h=round(crop_kg_h, 3), limit_kg_h=round(C["export_limit_frac"] * crew_kg_h, 3), share=round(crop_kg_h / crew_kg_h, 3), PASS=crop_kg_h <= C["export_limit_frac"] * crew_kg_h)
P = I["floor"]; Pm = P["cabin_kPa"] * 1000 / 133.322; x127 = P["inspired_mmHg"] / (Pm - P["water_vapour_mmHg"])
M = I["monitor"]
R["R6"] = dict(sea_level_monitor_shows_pct_at_34=round(34.0 * P["cabin_kPa"] / M["sea_level_kPa"], 1), cabin_vs_sea_level=round(P["cabin_kPa"] / M["sea_level_kPa"], 3),
               outside_normal_range=abs(1 - P["cabin_kPa"] / M["sea_level_kPa"]) > M["normal_range_frac"],
               alarm_ambient_ppO2_mmHg=round(x127 * Pm, 1), alarm_ambient_ppO2_kPa=round(x127 * P["cabin_kPa"], 2))
json.dump(R, open(sys.argv[1], "w"), indent=1); print(json.dumps(R, indent=1))
