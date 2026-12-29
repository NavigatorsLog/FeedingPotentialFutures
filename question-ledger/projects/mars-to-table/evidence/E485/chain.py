"""E-485: the whole room-table chain for one room split. Original scripts run unchanged in a sandbox; lost ones from rebuilt.py.
AI safety gate not yet passed; human review required (DR-25)."""
import copy, json, os, shutil, subprocess, sys, tempfile
import rebuilt as B
from build_leg import J, P
sys.path.insert(0, P + "E344"); import mapping as MP
R = "/home/claude/m2t_recovered/"; O = lambda f: json.load(open(f)); G = B.G; W = lambda p, d: json.dump(d, open(p, "w"), indent=1)
E49 = J("E340/E049_results_P10.json"); FL = E49["rules"]["R1"]["floor_by_crop_m2"]; I49 = O(R + "E049/inputs_frozen.json"); VR = I49["volume_rule"]
E5 = O(R + "E032/e005_inputs_frozen.json"); C = dict(E5["from_E004"]["from_E003"]["from_E002"]["crops"]); C.update(E5["new_crops"]); LT = E5["from_E004"]["from_E003"]["from_E002"]["lighting"]; FLOW = E5["bvad_table_4_91_flows"]; NL = O(R + "E048/E048_results.json")["nonlighting_kW_per_m2"]
PLACES = {g: v for g, v in J("E482/results_E482_A2.json")["plan"].items()}
def floors_from_places(pl):
    tot = {c: sum(v.get(c, 0) for v in pl.values()) for c in FL}; return {g: {c: FL[c] * n / tot[c] for c, n in v.items()} for g, v in pl.items()}
def split(crops):
    """E-049 R1 and R2 for given crop floor per room (its own formulas; only the fill order is replaced)."""
    out = copy.deepcopy(E49); lit = lambda c, f: f * VR["levels"][c] * (1 - VR["aisle_frac"])
    kw = {c: (28 if c == "kale" else C[c]["dli_mol_m2_d"]) / (LT["led_efficacy_umol_per_J"] * 1e-6 * LT["delivery_fraction"]) / 3.6e6 / 24 for c in FL}; tr = {c: (1.77 if c == "kale" else FLOW["transpiration_kg_m2_d"][c]) for c in FL}; o2 = {c: (7.19 if c == "kale" else FLOW["o2_g_m2_d"][c]) for c in FL}
    ms = []
    for g in G:
        a = {c: lit(c, f) for c, f in crops[g].items()}; A = sum(a.values()); L = sum(a[c] * kw[c] for c in a); d = L + NL["design"] * A
        ms.append(dict(name=g, crops=dict(crops[g]), lit_area_m2=A, growth_floor_m2=sum(crops[g].values()), service_floor_m2=128.0 - sum(crops[g].values()), lighting_kW=L, transp_kg_d=sum(a[c] * tr[c] for c in a), o2_kg_d=sum(a[c] * o2[c] for c in a) / 1000, design_kW=d, target_kW=L + NL["target"] * A, heat_rejection_kW_design=d))
    r = out["rules"]["R2"]; r["modules"] = ms; r["totals"] = {k: sum(m[k] for m in ms) for k in r["totals"]}; r["conservation"] = {k: r["totals"][k] / r["reference"][k] - 1 for k in r["totals"]}; r["conservation_ok"] = all(abs(v) <= .001 for v in r["conservation"].values())
    return out
def script(src, files, args, out, edit=None):
    """run an original script in a sandbox; files: {relative path: object or file path}."""
    t = tempfile.mkdtemp(); d = t + "/w/run"; os.makedirs(d)
    s = open(src).read()
    if edit:
        for a, b in edit: assert s.count(a) >= 1, a; s = s.replace(a, b)
    open(d + "/s.py", "w").write(s)
    for f, v in files.items():
        p = os.path.normpath(d + "/" + f); os.makedirs(os.path.dirname(p), exist_ok=True)
        shutil.copy(v, p) if isinstance(v, str) else W(p, v)
    q = subprocess.run(["python3", "s.py"] + args, cwd=d, capture_output=True, text=True); assert q.returncode == 0, q.stderr[-900:]
    r = {f: O(d + "/" + f) for f in out}; shutil.rmtree(t); return r
def chain(crops, floor=None, water_only=False):
    o = {}; s49 = split(crops); o["E049"] = s49; M = {m["name"]: m for m in s49["rules"]["R2"]["modules"]}; com = s49["rules"]["R3"]["commons_kW"]
    o["peaks"] = script(P + "E340/s2_peaks.py", {"in.json": s49, "R/E071/peaks_e058.json": R + "E063/peaks_e058.json", "R/E032/e005_inputs_frozen.json": R + "E032/e005_inputs_frozen.json", "R/E049/inputs_frozen.json": R + "E049/inputs_frozen.json"}, ["in.json", "o.json"], ["o.json"], [('R = "/home/claude/m2t_research"', 'R = "R"')])["o.json"]; PK = o["peaks"]["peaks"]
    o["e062"] = script(R + "E062/e062_calc.py", {"../E049/E049_results.json": s49, "peaks_e058.json": o["peaks"], "../E048/E048_results.json": R + "E048/E048_results.json", "sizing_e059.json": R + "E062/sizing_e059.json"}, ["o.json"], ["o.json"])["o.json"]; A = o["e062"]["partA"]["modules"]; allow = {g: A[g]["nonlight_design"] for g in G}
    i = J("E340/e205_inputs_P10.json"); i.update(areas_m2=crops, nonlight_kW={g: M[g]["design_kW"] - M[g]["lighting_kW"] for g in G}, lighting_avg_kW={g: M[g]["lighting_kW"] for g in G}, commons_kW=com, E058_peak_connected_kW=sum(v["peak_design"] for v in PK.values()) + com); o["E205"] = B.e205(i); o["E205_in"] = i
    al = J("E340/inputs_al160_reconstructed.json"); o["E150"], u = B.e150(al, {g: PK[g]["peak_light"] for g in G}, allow, com); F = {f["feeder"].split()[0]: f["kW"] for f in o["E150"]["feeders"]}
    c177 = J("E340/results_E177_P10.json")["R2"]["E-C1-01"]["kW"]; t = u["tot"] - u["c1"] + c177; a = t * 1000 / al["V_min"]; need = a * al["cont_factor"] / al["k_breaker"]; o["E342"] = dict(kW=round(t, 1), A=round(a), main_breaker_A=B.nxt(al["std_ratings"], need), need_A=round(need)); bus = round(sum(F[f"E-{g}-02"] for g in G), 1); o["bus_kW"] = bus
    o["E178_in"] = MP.e178_inputs(J("E344/inputs_E178_P10.json"), s49, o["e062"]); o["E178"] = B.e178(o["E178_in"]); o["E179_in"] = MP.e179_inputs(J("E344/inputs_E179_P10.json"), o["E178"], allow, o["E150"], None); o["E179"] = B.e179(o["E179_in"])
    o["E180_in"] = MP.e180_inputs(J("E344/inputs_E180_P10.json"), o["E178"], allow, o["E150"], o["E179"]); o["E180"] = B.e180(o["E180_in"])
    i = J("E344/e151_inputs_P10_E344.json"); LN = {k: v["L_m"] for k, v in J("E344/asdrawn_C_P10_E344.json")["options"]["C_as_drawn"]["runs"].items()}; i["loads_kW"] = {k: F[k] for k in i["loads_kW"]}; i["main_kW"] = o["E342"]["kW"]; i["bus_kW"] = bus
    for g in ("G1", "G2"):
        for k in ("02", "03"): i["loads_kW"][f"E-{g}-{k}"] = o["E180"]["K3"][g]["section_kW"]
    x = B.e151_runs(i, LN); full = J("E344/asdrawn_C_P10_E344.json"); c = full["options"]["C_as_drawn"]; c["runs"] = x["runs"]; c["R1"] = dict(pass_=x["runs_pass"], runs_size=True, worst_path=x["worst_path"]); c["R4_kg"] = x["kg"]; o["E151"] = full; o["E151_in"] = i
    d = J("E344/dr69_rebuild_E344.json"); r = d["rows_P10"]
    for g in G: s = max(F[f"E-{g}-02"], o["E180"]["K3"][g]["section_kW"]); r[g] = dict(normal_kW=F[f"E-{g}-01"], A_kW=s, B_kW=s, dor_A=o["E180"]["K2"][g]["new_rating_A"])
    o["DR69"] = dict(rows_P10=r, feeders_P10={f"E-{g}-{k}": {q: x["runs"][f"E-{g}-{k}"][q] for q in ("kW", "A", "breaker_A", "size", "sets", "L_m", "vd_pct", "kg")} for g in ("G1", "G2") for k in ("02", "03")})
    i = J("E344/inputs_E161_P10.json"); i["P_preshed_kW"] = bus; o["E161"] = B.e161(i)
    i = J("E374/p10/E188/inputs_frozen.json"); E = o["E178"]
    i.update(heat_peak_kW={g: round(A[g]["peak_design"], 1) for g in G}, heat_avg_kW={g: round(A[g]["design_kW"], 1) for g in G}, allowance_kW=allow, latent_avg_kW={g: round(M[g]["transp_kg_d"] * 2450 / 86400, 1) for g in G}, light_peak_kW={g: round(PK[g]["peak_light"], 1) for g in G}, lit_area_m2={g: round(M[g]["lit_area_m2"], 1) for g in G},
             transp_kg_d={g: round(M[g]["transp_kg_d"], 2) for g in G}, o2_kg_d={g: round(M[g]["o2_kg_d"], 3) for g in G}, planned_fan_kW={g: E["equipment"][g]["motors_kW"][f"FN-{g}-A"] for g in G}, planned_running_kW={g: E["K1"][g]["running_kW"] for g in G})
    o["E188_in"] = i; o["E188"] = B.e188(i, floor); o["E188k"] = B.e178(o["E178_in"], {g: o["E188"]["options"]["B"]["rooms"][g]["fan_kW_each"] for g in G})
    i = J("E374/p10/E166/inputs_frozen.json"); i["o2_kg_d"] = {g: round(M[g]["o2_kg_d"], 3) for g in G}; i["lit_m2"] = {g: round(M[g]["lit_area_m2"], 2) for g in G}; o["E166_in"] = i; o["E166"] = B.e166(i, x["runs"])
    i = J("E366/run_P10/inputs_frozen.json"); i["heat_peak_kW"] = {g: round(A[g]["peak_design"], 1) for g in G}; i["fluids"] = {k: v for k, v in i["fluids"].items() if k in ("W", "EG40") or not water_only}; o["E195_in"] = i; o["E195"] = B.e195(i)
    o["E141"] = B.e141(J("E369/sb_P10/E141/inputs_frozen.json"), crops); T = o["E141"]["T2_T5"]
    # water: E-185, E-186, E-187 as E-372 ran them (E-371's mapping)
    w = P + "E372/water/"; i = J("E372/water/E185/inputs_frozen.json"); mo = i["moisture"]; ro = {g: {c: [T[g]["lump"][c]["kg"], T[g]["lump"][c]["days_of_room_output"]] for c in T[g]["lump"]} for g in G}; i["transp_kg_d"] = {g: M[g]["transp_kg_d"] for g in G}; i["food_water_total_kg_d"] = 13.0 * sum(kg / d * mo[c] for g in ro for c, (kg, d) in ro[g].items()) / S_OLD; i["room_output_kg_d"] = ro; o["E185_in"] = i
    q = script(w + "E185/e185_run.py", {"inputs_frozen.json": i}, [], ["results_E185.json"]); o["E185"] = q["results_E185.json"]; o["E185p"] = script(w + "E185/posthoc_e185.py", {"inputs_frozen.json": i, "results_E185.json": o["E185"], "e185_run.py": w + "E185/e185_run.py"}, [], ["posthoc_E185.json"])["posthoc_E185.json"]
    i = J("E372/water/E186/inputs_frozen.json"); i["modules"] = {g: dict(crops_floor_m2=M[g]["crops"], lit_area_m2=M[g]["lit_area_m2"], floor_m2=M[g]["growth_floor_m2"], o2_kg_d=M[g]["o2_kg_d"]) for g in G}; i["plant_every_d"] = {g: T[g]["plant_every_d"] for g in G}; i["blocks"] = {g: {c: b for c, b in T[g]["blocks"].items() if b} for g in G}; o["E186_in"] = i
    o["E186"] = script(w + "E186/e186_run.py", {"inputs_frozen.json": i}, [], ["results_E186.json"])["results_E186.json"]; o["E186p"] = script(w + "E186/posthoc_e186.py", {"inputs_frozen.json": i, "results_E186.json": o["E186"]}, [], ["posthoc_E186.json"])["posthoc_E186.json"]
    i = J("E372/water/E187/inputs_frozen.json"); r = o["E185"]; i["cond_kg_d"] = r["split"]["plan"]["cond"]; i["growth_makeup_plan_kg_d"] = r["C1"]["makeup"]; i["growth_makeup_bound_kg_d"] = sum(r["split"]["bound"]["makeup"].values()); i["reserve_m3"] = r["reserve_tank_m3"]; i["e185_reported_autonomy_d"] = o["E185p"]["autonomy_days_700L"]["A"]["plan_d"]; o["E187_in"] = i
    o["E187"] = script(w + "E187/e187_run.py", {"inputs_frozen.json": i}, [], ["results_E187.json"])["results_E187.json"]
    i = J("E372/e196_p10/inputs_frozen.json"); i["inventory_L"] = {g: round(v) for g, v in o["E195"]["inventory_L_per_half_loop"].items()}; i["design_flow_L_min"] = {g: round(o["E195"]["fluids"]["W"]["by_module"][g]["V_L_min"]) for g in G}; o["E196_in"] = i; o["E196"] = script(P + "E372/e196_p10/e196_run.py", {"inputs_frozen.json": i}, [], ["results_E196.json"])["results_E196.json"]
    return o
S_OLD = 9.8877   # E-371: harvested water of the earlier plan's lumps, as printed in its inputs; recomputed below
_i = J("E372/water/E185/inputs_frozen.json"); S_OLD = 13.0 / _i["food_water_total_kg_d"] * sum(kg / d * _i["moisture"][c] for g in _i["room_output_kg_d"] for c, (kg, d) in _i["room_output_kg_d"][g].items())
STORED = dict(E049="E340/E049_results_P10.json", peaks="E340/peaks_P10.json", e062="E340/e062_out_P10.json", E205="E340/results_E205_P10.json", E205_in="E340/e205_inputs_P10.json", E150="E340/results_E150_P10_al.json", E178_in="E344/inputs_E178_P10.json", E178="E344/results_E178_P10.json", E179_in="E344/inputs_E179_P10.json", E179="E344/results_E179_P10.json", E180_in="E344/inputs_E180_P10.json", E180="E344/results_E180_P10.json",
              E151_in="E344/e151_inputs_P10_E344.json", E151="E344/asdrawn_C_P10_E344.json", DR69="E344/dr69_rebuild_E344.json", E161="E344/results_E161_P10.json", E188_in="E374/p10/E188/inputs_frozen.json", E188="E374/p10/E188/results_E188.json", E188k="E374/p10/E188/knockon_results.json", E166_in="E374/p10/E166/inputs_frozen.json", E166="E374/p10/E166/results_E166.json", E195_in="E366/run_P10/inputs_frozen.json", E195="E366/run_P10/results_E195_P10.json", E141="E369/sb_P10/E141/results_E141.json",
              E185_in="E372/water/E185/inputs_frozen.json", E185="E372/water/E185/results_E185.json", E185p="E372/water/E185/posthoc_E185.json", E186_in="E372/water/E186/inputs_frozen.json", E186="E372/water/E186/results_E186.json", E186p="E372/water/E186/posthoc_E186.json", E187_in="E372/water/E187/inputs_frozen.json", E187="E372/water/E187/results_E187.json", E196_in="E372/e196_p10/inputs_frozen.json", E196="E372/e196_p10/results_E196.json")
if __name__ == "__main__":
    from build_leg import diff, count
    o = chain({m["name"]: m["crops"] for m in E49["rules"]["R2"]["modules"]}); res = {}
    for k, f in STORED.items(): d = diff(o[k], J(f)); res[k] = dict(values=count(o[k]), differ=len(d), first=[list(map(str, x)) for x in d[:6]]); print(k, res[k]["values"], len(d), d[:4] if d else "")
    print("total", sum(v["values"] for v in res.values()), "differ", sum(v["differ"] for v in res.values())); W("results_C0_chain_control.json", res)
