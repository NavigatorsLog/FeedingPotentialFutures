"""E-485 gate A2: the held-out leg. The rebuilt scripts on the earlier crop plan against stored results they were not built from."""
import json, re, copy, math
import rebuilt as B
from build_leg import diff, count, J
R = "/home/claude/m2t_recovered/"; DB = "/home/claude/draw_build/"; O = lambda f: json.load(open(f)); G = B.G
e49 = O(R + "E049/E049_results.json")["rules"]; M = {m["name"]: m for m in e49["R2"]["modules"]}; e62 = O(R + "E063/e062_out.json")["partA"]["modules"]; pk = O(R + "E063/peaks_e058.json"); com = e49["R3"]["commons_kW"]
up = lambda x: math.floor(x * 10 + .5 + 1e-9) / 10   # halves up, as the reports print
rows = []; add = lambda n, kind, a, b, tol=1e-9: rows.append((n, kind, count(a), diff(a, b, tol=tol)))
# E-195: earlier peaks as listed in E-366's inputs
I = J("E366/run_P10/inputs_frozen.json"); I["heat_peak_kW"] = json.loads(re.search(r"\{.*\}", I["src_heat"]).group(0)); add("E-195", "full file", B.e195(I), J("E366/control/results_E195.json"))
# E-188 and knock-on, E-166
i188 = J("E374/ctrl/E188/inputs_frozen.json"); r188 = B.e188(i188); s188 = J("E374/ctrl/E188/results_E188.json"); add("E-188", "full file", r188, s188)
i178 = J("E344/inputs_E178_P10.json")
for g in G: i178["modules"][g] = dict(lit_area_m2=M[g]["lit_area_m2"], transp_kg_d=M[g]["transp_kg_d"], nonlight_design_kW=e62[g]["nonlight_design"])
add("E-188 knock-on", "full file", B.e178(i178, {g: r188["options"]["B"]["rooms"][g]["fan_kW_each"] for g in G}), J("E374/ctrl/E188/knockon_results.json"))
# E-178 against its report's table
r178 = B.e178(i178); T = lambda f: {g: f(g) for g in G}
add("E-178", "report table", dict(running=T(lambda g: round(r178["K1"][g]["running_kW"], 1)), allow=T(lambda g: round(r178["K1"][g]["allowance_kW"], 1)), reheat=T(lambda g: round(r178["equipment"][g]["heaters_kW"][f"HTR-{g}"], 1)), restart=[r178["K3"]["drive"]["kW"], r178["K3"]["drive"]["A"]], dol=[r178["K3"]["C2_decoy_DOL"]["kW"], r178["K3"]["C2_decoy_DOL"]["A"]], heaters=r178["K4"]["at_plant_kW"]),
    dict(running=dict(G1=15.1, G2=14.4, G3=23.4, G4=22.8), allow=dict(G1=21.9, G2=20.2, G3=52.4, G4=55.0), reheat=dict(G1=3.1, G2=2.4, G3=8.4, G4=8.9), restart=[97.9, 644], dol=[214.6, 1412], heaters=25.6))
# E-150 against its aluminium table
al = J("E340/inputs_al160_reconstructed.json"); r150, u = B.e150(al, {g: pk["peaks"][g]["peak_light"] for g in G}, {g: e62[g]["nonlight_design"] for g in G}, com); F = {f["feeder"].split()[0]: f for f in r150["feeders"]}
rep = {"E-G1-01": (27.6, 182, 300, 2, "4/0", 16.2), "E-G1-02": (21.9, 144, 225, 1, "400", 15.4), "E-G2-01": (25.9, 170, 250, 1, "500", 37.0), "E-G2-02": (20.2, 133, 200, 1, "350", 25.9), "E-G3-01": (59.0, 388, 600, 3, "350", 77.8), "E-G3-02": (52.4, 345, 500, 2, "500", 74.1), "E-G4-01": (59.8, 393, 600, 3, "350", 115.2), "E-G4-02": (55.0, 362, 600, 3, "350", 115.2), "E-C1-01": (15.2, 100, 150, 1, "4/0", 8.1)}
add("E-150", "report table", dict(f={k: [F[k]["kW"], F[k]["A"], F[k]["breaker_A"], F[k]["cable"]["sets"], F[k]["cable"]["size"], F[k]["cable"]["kg"]] for k in rep}, mdp=[r150["MDP01"]["kW"], r150["MDP01"]["A"], r150["MDP01"]["need_A"], r150["MDP01"]["main_breaker_A"]], conv=r150["converters_kW"], kg=r150["copper_kg_total"], g4=[r150["C1"]["g4_normal_A_at_160"], r150["C1"]["g4_panel_A_at_160"]]),
    dict(f={k: list(v) for k, v in rep.items()}, mdp=[337.0, 2217, 3128, 4000], conv=dict(G1=49.6, G2=46.1, G3=111.4, G4=114.8, C1=15.2), kg=715.5, g4=[358, 702]))
# E-151 as drawn (amendment A1)
i151 = J("E344/e151_inputs_P10_E344.json"); LN = {k: v["L_m"] for k, v in J("E344/asdrawn_C_P10_E344.json")["options"]["C_as_drawn"]["runs"].items()}
q = J("E340/asdrawn_C_P10.json")["options"]["C_as_drawn"]; ia = copy.deepcopy(i151); ia["loads_kW"] = {k: q["runs"][k]["kW"] for k in ia["loads_kW"]}; ia["main_kW"] = q["runs"]["main PWR-HAB to MDP-01"]["kW"]; ia["bus_kW"] = q["runs"]["MDP-01 to ATS-01"]["kW"]
x = B.e151_runs(ia, LN); add("E-151", "full file, other loads", dict(runs=x["runs"], R1=dict(pass_=x["runs_pass"], worst_path=x["worst_path"]), R4_kg=x["kg"]), q)
ib = copy.deepcopy(i151); ib["loads_kW"] = {k: F[k]["kW"] for k in ib["loads_kW"]}; ib["main_kW"] = r150["MDP01"]["kW"]; ib["bus_kW"] = round(sum(F[f"E-{g}-02"]["kW"] for g in G), 1)
old = B.e151_runs(ib, LN); add("E-151 earlier plan", "printed values", [old["kg"], round(old["worst_path"][1], 2), ib["bus_kW"]], [1176.7, 1.87, 149.5])
add("E-166", "full file", B.e166(J("E374/ctrl/E166/inputs_frozen.json"), old["runs"]), J("E374/ctrl/E166/results_E166.json"))
# E-179, E-180 through E-344's mapping, against the report tables and DR-69's rows
import sys; sys.path.insert(0, "/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/evidence/E344"); import mapping as MP
allow = {g: e62[g]["nonlight_design"] for g in G}; i179 = MP.e179_inputs(J("E344/inputs_E179_P10.json"), r178, allow, r150, None); r179 = B.e179(i179); i180 = MP.e180_inputs(J("E344/inputs_E180_P10.json"), r178, allow, r150, r179); r180 = B.e180(i180)
add("E-179", "report table", T(lambda g: r179["S3_B"][g]["device_rating_A"]) | dict(B=r179["S4"]["B_converter_kW"]), dict(G1=129, G2=114, G3=350, G4=377, B=488.5))
add("E-180", "report table", dict(k1a=T(lambda g: up(r180["K1a"][g]["kW"])), k2=T(lambda g: r180["K2"][g]["device_A"]), new=T(lambda g: r180["K2"][g]["new_rating_A"]), k3=T(lambda g: up(r180["K3"][g]["section_kW"])), k4=[r180["K4"]["staged_step_kW"], round(100 * r180["K4"]["share"], 1)], k5=[round(r180["K5"]["kW"]), r180["K5"]["A"]], dec=[r180["C2_decoy_unstaged"]["step_kW"], r180["C2_decoy_unstaged"]["share"]], reheat=r180["C1"]["reheat_total_kW"]),
    dict(k1a=dict(G1=24.5, G2=24.5, G3=27.5, G4=26.5), k2=dict(G1=205, G2=207, G3=207, G4=201), new=dict(G1=205, G2=207, G3=350, G4=377), k3=dict(G1=24.5, G2=24.5, G3=27.5, G4=26.5), k4=[19.3, 7.0], k5=[125, 823], dec=[53.8, .196], reheat=22.73))
# E-161, E-141 tables
i161 = J("E344/inputs_E161_P10.json"); i161["P_preshed_kW"] = 149.5; r161 = B.e161(i161); add("E-161", "report table", {k: [v["A"], round(100 * v["frac"], 1)] for k, v in r161.items()}, {"R1|8|3.0V": [131.1, 99.3], "R1|8|2.9V": [135.7, 102.8], "R1|9|3.0V": [116.6, 88.3], "R1|9|2.9V": [120.6, 91.4]})
r141 = B.e141(J("E369/sb_P10/E141/inputs_frozen.json"), {g: M[g]["crops"] for g in G})["T2_T5"]; nz = lambda d: {k: v for k, v in d.items() if v}
add("E-141", "report table", {g: dict(b=nz(r141[g]["blocks"]), every=[r141[g]["plant_every_d"][c] for c in ("white_potato", "sweet_potato", "dry_bean", "wheat", "peanut") if c in r141[g]["plant_every_d"]], duty=round(100 * r141[g]["elevator_duty"], 2)) for g in G} | dict(potato=[r141["G1"]["lump"]["white_potato"]["kg"], r141["G1"]["lump"]["white_potato"]["days_of_room_output"]]),
    dict(G1=dict(b=dict(white_potato=8), every=[16.5], duty=.06), G2=dict(b=dict(sweet_potato=5, dry_bean=2, peanut=1), every=[17.0, 42.5, 104.0], duty=.09), G3=dict(b=dict(wheat=6, peanut=2), every=[15.0, 52.0], duty=.08), G4=dict(b=dict(wheat=8), every=[11.2], duty=.09), potato=[35.3, 5.4]))
# E-205: every number must be printed in its report
i205 = J("E340/e205_inputs_P10.json"); i205.update(areas_m2={g: M[g]["crops"] for g in G}, nonlight_kW={g: M[g]["design_kW"] - M[g]["lighting_kW"] for g in G}, lighting_avg_kW={g: M[g]["lighting_kW"] for g in G}, commons_kW=com, E058_peak_connected_kW=pk["peak_connected"])
r205 = B.e205(i205); txt = open(R + "E205/E205_report.md").read(); want = {k: r205[a][b] for k, a, b in (("SA peak", "SA", "peak_kW"), ("DR-82 peak", "SB_DR82", "peak_kW"), ("DR-82 low", "SB_DR82", "min_kW"), ("average", "SA", "avg_kW"), ("DR-82 peak again", "K1", "peak_kW"))}; want["drop"] = "about %d kW (%d%%)" % (round(r205["K1"]["drop_kW"]), round(r205["K1"]["drop_pct"])); miss = [(k, v, "not printed") for k, v in want.items() if (v if isinstance(v, str) else f"{v:.1f}") not in txt]; rows.append(("E-205", "numbers printed in the report", len(want), miss))
out = {}
for n, k, c, d in rows: out[n] = dict(kind=k, values=c, differ=len(d), first=[list(map(str, x)) for x in d[:12]], pass_=not d); print(f"{n} [{k}]: {c} values, {len(d)} differ"); [print("   ", *map(str, x)) for x in d[:12]]
json.dump(out, open("results_A2.json", "w"), indent=1)
