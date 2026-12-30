"""E-523: move the upper shelf's trays, choose what grows there, and walk every crop from seed to store.
AI safety gate not yet passed; human review required (DR-25)."""
import json, math
I = json.load(open("inputs_E523.json")); R = {}; P, C, A = I["plan"], I["crops"], I["tray_area"]; ROW, L, D = I["row"], I["lift"], I["drive"]
T = {}                                                             # trays per crop, whole base
for g in P["trays"].values():
    for c, n in g.items(): T[c] = T.get(c, 0) + n
day = {c: T[c] / C[c]["cycle"] for c in T}; kgd = {c: T[c] * A * C[c]["g"] / 1000 for c in T}; crop_kg = {c: A * C[c]["g"] * C[c]["cycle"] / 1000 for c in T}
R["trays"], R["trays_per_day"], R["eaten_kg_day"], R["eaten_kg_tray"] = T, *({k: round(v, 3) for k, v in d.items()} for d in (day, kgd, crop_kg))
# ---- A: the upper shelf
n, m = ROW["trays"], I["tray_kg"]["limit"]; pull = {b: round(n * m * g * I["mu"]["runner"]) for b, g in I["g"].items()}; dirty = {b: round(n * m * g * I["mu"]["dirty"]) for b, g in I["g"].items()}
S = I["handling_s"]; lift = L["travel_m"] / L["speed_m_s"]; draw = ROW["pitch_m"] / D["speed_m_s"]
out1 = draw + S["hook"] + lift + S["gate"] + S["robot_pick"] + lift; in1 = S["robot_pick"] + lift + S["gate"] + S["hook"] + draw + lift
wait1 = 2 * (S["robot_carry"] + lift + S["gate"] + S["robot_pick"]) ; row_s = n * (out1 + in1) + (n - 1) * wait1
masses = {"A1": ROW["rows"] * (2 * 2 * n * ROW["pitch_m"] * I["chain"]["kg_per_m"] + I["chain"]["end_kg"]), "A2": 0.0,
          "A3": I["shuttle"]["count"] * I["shuttle"]["kg"] + ROW["rows"] * 2 * n * ROW["pitch_m"] * I["shuttle"]["ledge_kg_m"], "A4": ROW["rows"] * D["mass_kg"] + ROW["rows"] * n * I["hook_kg_per_tray"]["v"], "A5": 0.0}
ang = [math.degrees(math.atan(u)) for u in I["tilt"]["mu_roll"]]
U = {"A1": dict(U1=True, U2=True, U3=True, U4=False, U5=True, U6=True, U7=True, U8=True, why="its motors and chains sit 2.7 m up and must be mended there"),
     "A2": dict(U1=False, U2=True, U3=True, U4=True, U5=False, U6=False, U7=False, U8=True, why=f"a tilt that starts a tray ({ang[0]:.1f} to {ang[1]:.1f} degrees) also lets the whole row run, and a new tray cannot be sent back uphill"),
     "A3": dict(U1=True, U2=True, U3=True, U4=False, U5=True, U6=True, U7=True, U8=True, why="it works, but a shuttle that stops under a row can only be fetched by climbing, and it carries a battery in enriched oxygen"),
     "A4": dict(U1=True, U2=True, U3=2 * pull["earth"] <= D["force_N"], U4=True, U5=True, U6=True, U7=True, U8=row_s <= 8640, why="the drive rides the lift, so it comes down to 0.90 m for repair; an empty tray pushed in hooks on to a stranded row"),
     "A5": dict(U1=True, U2=False, U3=True, U4=True, U5=True, U6=True, U7=False, U8=True, why="routine work at 2.7 m, which E-127 ruled out")}
for k, v in U.items(): v["pass"] = all(v[f"U{i}"] for i in range(1, 9)); v["mass_kg"] = round(masses[k])
ok = [k for k in U if U[k]["pass"]]; best = min(ok, key=lambda k: masses[k])
R["A"] = dict(pull_N=pull, dirty_N=dirty, drive_N=D["force_N"], drive_W=round(D["force_N"] * D["speed_m_s"]), times_s=dict(draw=round(draw, 1), one_out=round(out1, 1), one_in=round(in1, 1), waiting_moves=round((n - 1) * wait1), row_total=round(row_s), limit=8640), options=U, chosen=best,
              lifo="the shelf is last in, first out, so all 8 old trays must be out before the first new one goes in; 7 new trays wait, one on each of the room's other 7 lifts", waiting_places_needed=n - 1, other_lifts=L["count_room"] - 1, waiting_ok=L["count_room"] - 1 >= n - 1,
              control_today_fails=True, control_A5_fails=not U["A5"]["pass"], decoy_A2_fails=not U["A2"]["pass"])
# ---- B: what may stand up there
okc = {c: C[c]["hands"] == 0 and C[c]["stores"] and not C[c]["daily"] for c in T}; B = {"may": okc, "now_ok": {}, "new": {}}
for g, up in P["upper_now"].items():
    B["now_ok"][g] = all(okc[c] for c in up); cand = {c: k for c, k in P["trays"][g].items() if okc[c]}; tot = sum(cand.values())
    if B["now_ok"][g]: B["new"][g] = up; continue
    q = {c: 8 * k / tot for c, k in cand.items()}; b = {c: int(v) for c, v in q.items()}
    for c in sorted(q, key=lambda c: q[c] - b[c], reverse=True)[:8 - sum(b.values())]: b[c] += 1
    B["new"][g] = b
B["lower"] = {g: {c: k - 8 * B["new"][g].get(c, 0) for c, k in P["trays"][g].items()} for g in P["trays"]}; B["every_d"] = {g: {c: round(C[c]["cycle"] / k, 1) for c, k in u.items()} for g, u in B["new"].items()}; B["block_kg"] = {c: round(8 * crop_kg[c], 1) for c in T if okc[c]}
B["enough_trays"] = all(v >= 0 for g in B["lower"].values() for v in g.values()); R["B"] = B
# ---- C: potato tray weight
p = I["potato"]; dry = p["media_L"] * p["bulk"]; full, dr = p["media_L"] * p["water_full"], p["media_L"] * p["water_drained"]; tops = [p["tubers_kg"] * p["dry_tuber"] * (1 - h) / h / (1 - p["top_water"]) for h in p["HI"][::-1]]
wet = [p["body"][i] + dry + full + p["film_kg"] + p["tubers_kg"] + p["root_mat_kg"] + tops[i] for i in (0, 1)]; days = [(full - dr) / (A * u) for u in p["transp_L_m2_d"][::-1]]; drained = [p["body"][i] + dry + dr + p["tubers_kg"] + p["root_mat_kg"] + tops[i] for i in (0, 1)]
R["potato_tray"] = dict(wet_kg=[round(x, 1) for x in wet], drained_kg=[round(x, 1) for x in drained], tops_kg=[round(x, 1) for x in tops], water_off_days=[round(x, 1) for x in days], S2_wet=wet[1] <= m, S2_drained=drained[1] <= m)
# ---- C: drying
d = I["dry"]; g_w = kgd["wheat"] * (1 - .13); water = {"wheat": g_w * (d["wheat_cut"] / (1 - d["wheat_cut"]) - d["wheat_to"] / (1 - d["wheat_to"])) + g_w * d["straw_ratio"] * (d["straw_water"] / (1 - d["straw_water"]) - .12 / .88),
     "dry_bean": kgd["dry_bean"] * .87 * (.20 / .80 - .13 / .87) * 2, "peanut": kgd["peanut"] * .9 * (1 + d["hull_ratio"]) * (1 - 1 / 9)}
W = sum(water.values()); kwh = [W * d["latent_MJ_kg"] / 3.6 / e for e in d["eff"][::-1]]; trays_dry = {c: day[c] * d["days"][c] for c in water}
es = lambda t: .6108 * math.exp(17.27 * t / (t + 237.3)); rh35 = I["room_air"]["RH"] * es(I["room_air"]["T"]) / es(d["air_max_C"])
R["drying"] = dict(water_kg_day={k: round(v, 2) for k, v in water.items()}, total_kg_day=round(W, 2), kWh_day=[round(x, 1) for x in kwh], average_kW=[round(x / 24, 2) for x in kwh], trays_drying=round(sum(trays_dry.values()), 1), trays_by_crop={k: round(v, 1) for k, v in trays_dry.items()}, warmed_air_RH=round(rh35, 2), wheat_in_room_air="about 13.6 to 13.9% at 75% humidity, 12% at 60% (SRC-406): too close to the 13% limit to trust", dryer_needed=True)
# ---- C: roots
cu = I["cure"]; st = {c: kgd[c] * 14 for c in ("white_potato", "sweet_potato")}; warm = kgd["sweet_potato"] * cu["sweet_potato"]["days"][1]; lo, hi = max(cu["potato"]["T"][0], cu["sweet_store_T"][0], cu["sweet_chill_C"]), min(cu["potato"]["T"][1], cu["sweet_store_T"][1])
R["roots"] = dict(kg_14_days={k: round(v) for k, v in st.items()}, warm_box_kg=round(warm), m3_cool=round(sum(st.values()) / cu["bulk_kg_m3"], 2), m3_warm=round(warm / cu["bulk_kg_m3"], 2), one_temperature_for_both=[round(lo, 1), round(hi, 1)], overlap=lo < hi, set_C=14)
# ---- C: seed
s = I["seed"]; R["seed"] = dict(wheat_g_day=round(day["wheat"] * s["wheat_per_tray"] * s["wheat_mg"] / 1000), wheat_share_pct=round(100 * day["wheat"] * s["wheat_per_tray"] * s["wheat_mg"] / 1e6 / kgd["wheat"], 1), bean_seeds_day=round(day["dry_bean"] * s["bean"]), peanut_seeds_day=round(day["peanut"] * s["peanut"], 1), cuttings_day=round(day["sweet_potato"] * s["cuttings"], 1), seed_tubers_day=round(day["white_potato"], 1), tubers_resting=round(day["white_potato"] * s["tuber_rest_d"]), tubers_resting_kg=round(day["white_potato"] * s["tuber_rest_d"] * s["tuber_g"] / 1000, 1), kale_seeds_year=round(day["kale"] * 6 * 365), lettuce_seeds_year=round(day["lettuce"] * 8 * 365), pepper_seeds_year=round(day["pepper"] * 365))
# ---- C: hours nobody counted
h = I["hours"]; wk = {c: day[c] * 7 for c in T}; R["hours_week"] = [round(((wk["wheat"] + wk["dry_bean"] + wk["peanut"]) * 2 * h["tray_in_out_min"][i] / 2 + (wk["wheat"] + wk["dry_bean"]) * h["thresh_min"][i] + wk["peanut"] * h["peanut_pick_min"][i]) / 60 + h["roots_h_wk"][i] + h["seed_h_wk"][i], 1) for i in range(3)]
w = I["mass_new"]; R["mass_kg"] = dict(hook_drives=ROW["rows"] * D["mass_kg"], hooks=round(ROW["rows"] * n * I["hook_kg_per_tray"]["v"]), thresher=w["thresher"], dryer=w["dryer"], root_store=w["root_store"]); R["mass_kg"]["total"] = sum(R["mass_kg"].values())
json.dump(R, open("results_E523.json", "w"), indent=1); print(json.dumps(R, indent=None)[:7000])
