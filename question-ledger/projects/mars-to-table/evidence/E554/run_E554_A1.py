"""E-554. python3 run_E554.py   AI safety gate not yet passed; human review required (DR-25)."""
import json, math, numpy as np
I = json.load(open("inputs_E554_A1.json")); v = lambda k: I[k]["v"]; O = {}
W = v("wall"); ax = W["axis_y"]; R = W["corridor_inside_r"]
j = json.load(open("/home/claude/e549w/doors/HT-SP-01.json")); P = np.load("/home/claude/e549w/doors/HT-SP-01.npy"); i = 0; leaf = {}
for q in j:
    t = P[i:i + q["n"]].reshape(-1, 3); i += q["n"]
    if q["leaf"]:
        out = t[t[:, 0] < -.03]
        if len(out): leaf[q["deg"]] = max(leaf.get(q["deg"], (0, 0))[0], float(np.hypot(out[:, 1] - ax, out[:, 2]).max())), max(leaf.get(q["deg"], (0, 0))[1], float(-out[:, 0].min()))
O["leaf_reach_m"] = {k: [round(a, 3), round(b, 3)] for k, (a, b) in sorted(leaf.items())}; far = max(a for a, _ in leaf.values()); deep = max(b for _, b in leaf.values())
L = v("lines_at_wall"); g = v("hole_gap_m")
def holes(inner):      # every line outside a neck of this inner radius, or inside the wide lock
    bad = []
    for n, (y, z, d, f) in L.items():
        r = math.hypot(y - ax, z); h = d / 2 + f + .008
        if r + h > R + 1e-9 - 0 and r + h > R: bad.append([n, "rim", round(R - r - h, 3)])
        if inner and n not in v("through_adapter") and r - h < inner + v("seam_m") + g: bad.append([n, "seam", round(r - h - inner - v("seam_m"), 3)])
        if inner and n in v("through_adapter") and r + h > inner - g: bad.append([n, "not inside the lock", round(inner - r - h, 3)])
        for m, (y2, z2, d2, f2) in L.items():
            if m > n: 
                e = math.hypot(y - y2, z - z2) - h - (d2 / 2 + f2 + .008)
                if e < g: bad.append([n, m, round(e, 3)])
    return bad
# rules 5 to 9: sizes
kg_s = v("heat_kW") / 4.186 / v("rise_K"); od, wl = v("pipe")["od"], v("pipe")["wall"]; A = math.pi / 4 * (od - 2 * wl) ** 2; sp = kg_s / 1000 / A; O["water"] = dict(kg_s=round(kg_s, 2), m_s=round(sp, 2), joint_kPa=round(v("joint_K") * .5 * sp ** 2, 2))
def hold(mm, T): 
    r1 = od / 2; q = 2 * math.pi * v("k_aerogel") * (0 - T) / math.log((r1 + mm / 1000) / r1) * v("shorts") if mm else 5 * math.pi * od * (0 - T); m = A * 1000; return m * (4.186 * v("supply_C") + 334 * v("ice_most")) * 1000 / q / 3600, q
O["hold_h"] = {w: {mm: [round(x, 1) for x in hold(mm, T)] for mm in v("insulation_mm")} for w, T in v("night_C").items()}; O["insulation_mm"] = {w: next((mm for mm in v("insulation_mm") if hold(mm, T)[0] >= v("hold_h")), None) for w, T in v("night_C").items()}
s = v("stretch"); T_ = (v("move_mm") + s["alpha"] * s["dT"] * s["run_m"] * 1000) / 1000; Lh = math.sqrt(6 * v("hose_R_m") * T_ + T_ ** 2); O["hose"] = dict(offset_mm=round(T_ * 1000, 1), live_m=round(Lh, 2), room_m=v("hose_room_m"), ok=Lh <= v("hose_room_m") and T_ <= v("hose_R_m") / 4)
M = v("meteoroid"); F = lambda m: (2.2e3 * m ** .306 + 15) ** -4.38 + 1.3e-9 * (m + 1e11 * m ** 2 + 1e27 * m ** 4) ** -.36 + 1.3e-16 * (m + 1e6 * m ** 2) ** -.85
def chance(mm):
    if mm: d = 3.918 * (M["wall_mm"] / 10) ** (2 / 3) * M["rho_p"] ** (-1 / 3) * M["rho_b"] ** (-1 / 9) * M["V"] ** (-2 / 3) * M["gap_cm"] ** (1 / 3) * (M["sigma_ksi"] / 70) ** (1 / 3)
    else: d = (M["wall_mm"] / 10 / 1.8 / (5.24 * 95 ** -.25 * (M["rho_p"] / 8.0) ** .5 * (M["V"] / 5.0) ** (2 / 3))) ** (18 / 19)
    if mm and mm / 10 / d < .1: d = min(d, mm / 10 / .1)      # a skin thinner than a tenth of the grain does not break it up
    m = math.pi / 6 * d ** 3 * M["rho_p"]; return 1 - math.exp(-F(m) * 3.156e7 * M["years"] * M["area_m2"]), d * 10
O["meteoroid"] = {mm: [round(chance(mm)[0], 5), "grain mm", round(chance(mm)[1], 2)] for mm in M["outer_mm"]}; O["skin_mm"] = next((mm for mm in M["outer_mm"] if chance(mm)[0] < v("meteoroid_most")), None)
p = v("power"); ea = p["A"] / p["cables"]; heat = 2 * p["cables"] * ea ** 2 * p["ohm_m"]; per = 2 * sum(p["leg_box_m"]); box = ((heat / per / p["eps"] / 5.67e-8) + (p["T_hot_env"] + 273) ** 4) ** .25 - 273; core = box + heat / per / 2.0; drop = 2 * p["A"] / p["cables"] * p["ohm_m"] * p["run_out_m"] / p["volts"] * 100
O["cables"] = dict(W_m=round(heat, 1), leg_C=round(box, 1), cable_C=round(core, 1), drop_pct=round(drop, 2), whole_pct=round(drop + p["drop_now_pct"], 2), kg=round(p["kg_m_pair"] * p["run_out_m"], 1)); st = v("studs"); n = math.ceil(p["A"] * st["margin"] / st["A_mm2"] / (math.pi / 4 * st["d_mm"] ** 2)); O["studs_a_pole"] = n
a = v("air"); vel = a["m3_h"] / 3600 / (a["lines"] / 2 * math.pi / 4 * a["d"] ** 2); O["air"] = dict(m_s=round(vel, 1), add_Pa=round(2 * (a["K"] + a["f"] * a["length_m"] / a["d"]) * .5 * a["rho"] * vel ** 2, 1))
D = v("dust"); purge = lambda V, g_, q: V / q * math.log(g_ * 1000 / V / D["limit_mg_m3"]); V0 = math.pi * v("lock_drawn")["inside_r"] ** 2 * v("lock_drawn")["length_m"]; O["control_dust_min"] = [round(purge(V0, D["routine_g"], D["flow_m3_min"]), 1), round(purge(V0, D["upset_g"], D["flow_m3_min"]), 1)]
S = v("stand_m"); gy = W["ground_y"]; ms = v("mass"); O["ways"] = {}
def common(world): 
    b = []
    if O["insulation_mm"][world] is None: b.append("5 freezes")
    if not O["hose"]["ok"]: b.append("6 hose")
    if world == "Moon" and O["skin_mm"] is None: b.append("7 meteoroid")
    if sp > v("speed_most") or O["water"]["joint_kPa"] > v("joint_kPa_most"): b.append("8 water")
    if core > p["T_most"] or drop + p["drop_now_pct"] > p["drop_most_pct"]: b.append("8 power")
    if O["air"]["add_Pa"] > a["add_Pa_most"]: b.append("8 air")
    return b
for way, r, ln in (("W0 as drawn", v("lock_drawn")["inside_r"], 1.6), ("W1 narrow lock", v("lock_far_end")["inside_r"], 1.6), ("W2 wide lock, lines through its far wall", R, 1.6), ("W3 wide lock, lines down two legs", R, 1.6)):
    bad = {}; k = way[:2]
    if far + v("door_clear_m") > r: bad["1 door"] = round(r - far, 3)
    if deep + .2 > ln + .001: bad["1 length"] = round(ln - deep, 3)
    h = holes(r if k in ("W0", "W1") else None)
    if h: bad["2 and 3 holes"] = h
    if k == "W0": bad["4 no route"] = True
    if k in ("W1", "W2"):
        y = [n_ for n_ in ("CW-SP-01", "CW-SP-02", "CO2-SP-01", "A-SP-03") if not S["joint_low"] <= L[n_][0] - gy <= S["joint_high"]]; bad["4 reach: joint heights above ground m"] = {n_: round(L[n_][0] - gy, 2) for n_ in y}
        if k == "W2": bad["4 free space depends on the neighbour"] = True
    if k == "W3":
        w, t_ = S["leg_box"]; ins = max(O["insulation_mm"].values()) / 1000; need = 2 * (od + 2 * ins) + .1 + 2 * .025 + 3 * .02; bad.update({"4 the pipes do not fit the leg": [round(need, 2), w]} if need > w and 2 * (od + 2 * ins) + .06 > w else {})
    V = math.pi * r ** 2 * ln; q = next((x for x in D["flows"] if purge(V, D["routine_g"], x) <= D["routine_min"] + .05 and purge(V, D["upset_g"], x) <= D["upset_min"]), None)
    if q is None: bad["9 dust"] = True
    for x in ("Mars", "Moon"):
        c = common(x) if k != "W0" else []
        if c: bad["sizes " + x] = c
    skin = 2 * math.pi * r * ln * ms["skin_mm"] / 1000 * ms["alu"]; lo, hi = [skin * f for f in ms["ribs"]]; pl = [x * (r / 1.28) ** 2 for x in ms["hatch_plate_kg_r128"]]; legs = 0; pipe = 0
    if k == "W3":
        hgt = ax - R - gy; per_ = 2 * sum(S["leg_box"]) + 2 * sum(p["leg_box_m"]); legs = per_ * (hgt + .1) * (ms["leg_skin_mm"] / 1000 * ms["alu"]) * 1.4; run = 1.0 + hgt; pipe = 2 * run * (math.pi * od * wl * ms["steel"] * .5 + A * 1000) + 2 * run * math.pi * ((od / 2 + max(O["insulation_mm"].values()) / 1000) ** 2 - od ** 2 / 4) * v("aerogel_kg_m3") + 4 * ms["valve_big_kg"] + 6 * ms["valve_small_kg"] + p["kg_m_pair"] * (run + p["run_out_m"])
    O["ways"][way] = dict(fails=bad, passes=not bad, volume_m3=round(V, 1), fan_m3_min=q, purge_min=[round(purge(V, D["routine_g"], q or 14), 1), round(purge(V, D["upset_g"], q or 14), 1)], kg=[round(lo + pl[0] + ms["stands"][0] + legs + pipe), round(hi + pl[1] + ms["stands"][1] + legs * 1.3 + pipe * 1.3)], of_it_legs_and_lines=[round(legs), round(pipe)])
O["pass"] = [k for k, x in O["ways"].items() if x["passes"]]; O["pick"] = min(O["pass"], key=lambda k: O["ways"][k]["kg"][0]) if O["pass"] else None
O["decoys"] = {"bare pipe": hold(0, -100)[0] >= v("hold_h"), "no outer skin": chance(0)[0] < v("meteoroid_most")}
json.dump(O, open("results_E554_A1.json", "w"), indent=1); [print(k, json.dumps(x)) for k, x in O.items() if k != "ways"]; [print(k, json.dumps(x)) for k, x in O["ways"].items()]
