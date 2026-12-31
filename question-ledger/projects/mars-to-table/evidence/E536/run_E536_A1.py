"""E-536: a place for five machines, and room for the food. python3 run_E536.py [inputs] [solids] -> results_E536_A1.json
AI safety gate not yet passed; human review required (DR-25)."""
import json, math, sys
import numpy as np
from scipy.ndimage import distance_transform_edt, label
I = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "inputs_E536_A1.json")); S = json.load(open(sys.argv[2] if len(sys.argv) > 2 else "solids_before.json"))
R, AX, HL = I["shell"]["liner_r"], I["shell"]["axis_y"], I["shell"]["cyl_len"] / 2; L = I["layout"]; M = I["machines"]; G9 = 9.81
sh = lambda x: AX - math.sqrt(R * R - x * x)                       # height of the shell's inside below, at x
rect = lambda s: [s["x"] - s["w"] / 2, s["x"] + s["w"] / 2, s["z"] - s["d"] / 2, s["z"] + s["d"] / 2]
over = lambda a, b, e=1e-6: a[0] < b[1] - e and b[0] < a[1] - e and a[2] < b[3] - e and b[2] < a[3] - e
st = [s for s in S if s["name"].startswith("STORES")]; other = {s["name"]: rect(s) for s in S if not s["name"].startswith(("STORES", "FLR", "PNL-C1")) and s["y"] - s["h"] / 2 < 1.9 and s["name"] != "HD-C1"}
out = {}
# ---- food volume
q = I["stores"]; res = q["reserve_t"] * q["reserve_m3_per_t"]; need = {"Mars": q["earth_food_m3"] + res + q["crop_buffer_m3"] + q["bridge_m3"], "Moon": q["earth_food_moon_m3"] + res + q["crop_buffer_m3"] + q["bridge_m3"]}
need["inside_min_F"] = res + q["crop_buffer_m3"] + q["bridge_m3"] + q["earth_food_m3"] * I["days_inside_min"]["v"] / I["stay_d"]["v"]; need["E049_was"] = q["earth_food_m3"] + 3.68784 + q["crop_buffer_m3"] + q["bridge_m3"]
drawn = sum(s["w"] * s["d"] * s["h"] for s in st); rho = q["earth_food_kg"] / q["earth_food_m3"]
out["need_m3"] = need; out["drawn_m3"] = drawn; out["drawn_share_Mars"] = drawn / need["Mars"]; out["drawn_share_E049"] = drawn / need["E049_was"]; out["kg_per_m3"] = rho
keep = L["up_keep_racks"]; hu = I["rack"]["h_up"]; vol = {k: (r[1] - r[0]) * (r[3] - r[2]) * hu for k, r in keep.items()}; up = sum(vol.values()); out["kept_up_m3"] = up
# ---- floor plan checks
mach = {k: L[k] for k in M}; front = {"dryer": "-x", "root_store": "-x", "thresher": "-x", "mill_lathe": "+x", "bench": "+z", "printer_later": "-z"}; sd = I["stand_m"]["v"]
def stand(r, f): return {"-x": [r[0] - sd, r[0], r[2], r[3]], "+x": [r[1], r[1] + sd, r[2], r[3]], "+z": [r[0], r[1], r[3], r[3] + sd], "-z": [r[0], r[1], r[2] - sd, r[2]]}[f]
rr = L["repair_room"]; dz = L["repair_door_z"]; t = .04; walls = {"wall far": [rr[0], rr[1], rr[3] - t, rr[3]], "wall aisle 1": [rr[1] - t, rr[1], rr[2], dz[0]], "wall aisle 2": [rr[1] - t, rr[1], dz[1], rr[3]]}
solid = {**other, **{"rack " + k: v for k, v in keep.items()}, **mach, **walls}; bad = []
N = list(solid); 
for i, a in enumerate(N):
    for b in N[i + 1:]:
        if ((a in other) and (b in other)) or (a in walls and b in walls): continue
        if over(solid[a], solid[b]): bad.append([a, b])
for k, r in mach.items():
    s = M[k]; assert abs((r[1] - r[0]) * (r[3] - r[2]) - s["w"] * s["d"]) < .012, k
    for b in N:
        if b != k and over(stand(r, front[k]), solid[b]): bad.append(["stand of " + k, b])
    x = max(abs(r[0]), abs(r[1])); top = AX + math.sqrt(R * R - min(x, R - .001) ** 2)
    if top < s["h"] + .05 or x > 3.45: bad.append([k, "shell"])
out["clashes"] = bad
def widest(rects, a, b, D=.02):
    X, Z = np.arange(-3.5, 3.5, D), np.arange(-6.33, 4.6, D); B = np.zeros((len(X), len(Z)), bool); B[np.abs(X) > 3.44, :] = True
    for r in rects: B[np.ix_((X > r[0]) & (X < r[1]), (Z > r[2]) & (Z < r[3]))] = True
    P = np.pad(B, 1, constant_values=True); P[:, 0] = P[:, 1]; P[:, -1] = P[:, -2]; dt = distance_transform_edt(~P)[1:-1, 1:-1] * D; ix = lambda p: (int((p[0] + 3.5) / D), int((p[1] + 6.33) / D)); lo, hi = 0, 1.5
    for _ in range(14):
        m = (lo + hi) / 2; lb, _n = label(dt >= m); w = 12; A = set(np.unique(lb[ix(a)[0] - w:ix(a)[0] + w, max(0, ix(a)[1] - w):ix(a)[1] + w])) - {0}; C = set(np.unique(lb[ix(b)[0] - w:ix(b)[0] + w, max(0, ix(b)[1] - w):ix(b)[1] + w])) - {0}
        lo, hi = (m, hi) if A & C else (lo, m)
    return round(2 * lo, 2)
base = list(solid.values()); a, b = (0.0, -6.1), (-.1, 4.4); out["way_m"] = {"covers shut": widest(base, a, b), "cover A open": widest(base + [L["stair_A"]], a, b), "cover B open": widest(base + [L["stair_B"]], a, b), "as drawn before": widest([rect(s) for s in st] + list(other.values()), a, b)}
# ---- cellar
yb, bu, gap = I["deck"]["y"], I["floor"]["beam_under_y"], I["rack_gap_top"]["v"]; ca = I["cellar_aisle_m"]["v"] / 2 + .03; dp = I["rack"]["depth"]; px, pw = I["floor"]["post_x"], I["floor"]["post_w"] / 2
front_ok = ca + dp <= px - pw + .001; h_front = bu - gap - yb; x_b0, x_b1 = px + pw + .01, px + pw + .01 + dp; y_back = sh(x_b1) + .03; h_back = bu - gap - y_back
half = math.sqrt(max(0, R * R - (AX - yb) ** 2)); out["cellar"] = {"headroom_m": bu - yb, "deck_half_width_at_shell_m": half, "aisle_m": 2 * ca, "front_rack_fits": front_ok, "front_rack_h_m": h_front, "back_row_h_m": h_back}
bz = sorted(I["floor"]["beam_z"]); bw = I["floor"]["beam_w"] / 2; deg = math.radians(I["stair"]["use_deg"]); run = -yb / math.tan(deg)
def stair(r):
    cut = [z for z in bz if r[2] - bw < z < r[3] + bw]; Lo = r[3] - r[2]; hd = (bu if False else -.15) + Lo * math.tan(deg); return {"beams_cut": cut, "opening_m": [round(r[1] - r[0], 2), round(Lo, 2)], "run_needed_m": round(run, 3), "whole_stair_in_opening": run <= Lo, "headroom_at_far_edge_m": round(min(hd, bu - yb), 2)}
out["stairs"] = {k: stair(L["stair_" + k]) for k in "AB"}
z0, z1 = -HL + .13, HL - .13; seg = lambda blocks: (z1 - z0) - sum(b[3] - b[2] for b in blocks)
rights = [L["stair_A"], [0, 0, L["stair_B"][2], L["stair_B"][3]]]; lefts = [[0, 0, L["stair_B"][2], L["stair_B"][3]]]       # stair A stands on the right; B in the middle, so racks stop on both sides of it
Lf = seg(rights) + seg(lefts); tz = L["tanks_zone"]; Lb = seg(lefts) + (z1 - z0) - (tz[3] - tz[2]) - (L["stair_A"][3] - L["stair_A"][2]); vf, vb = Lf * dp * h_front, Lb * dp * h_back
short = need["Mars"] - up; use_b = max(0, short - vf); out["cellar"].update(front_len_m=Lf, back_len_m=Lb, front_m3=vf, back_m3=vb, needed_m3=short, back_used_share=use_b / vb, moon_needed_m3=need["Moon"] - up)
rack_new = max(0, (min(short, vf) / (dp * h_front) + use_b / (dp * h_back)) - (drawn - up) / (dp * hu)); w = I["cellar_kg"]; kg = {"deck": 2 * ca * (z1 - z0) * I["deck"]["kg_m2"], "racks beyond those moved": rack_new * I["rack"]["kg_m"], **{k: v for k, v in w.items() if isinstance(v, (int, float))}}
tot = sum(kg.values()); out["cellar_kg"] = {**{k: round(v, 1) for k, v in kg.items()}, "total": tot, "band": [tot * x for x in w["band"]]}
load_m = (2 * dp * h_front + (2 * dp * h_back)) * rho; out["cellar"]["food_kg_per_m"] = load_m
# ---- floor load upstairs, kN per metre of room
def perm(m3_per_m): return {k: m3_per_m * rho * g / 1000 for k, g in (("Earth", 9.81), ("Mars", 3.71), ("Moon", 1.62))}
zs = np.arange(-6.1, .5, .05); dens = lambda racks: max(sum((r[1] - r[0]) * hu for r in racks if r[2] < z < r[3]) for z in zs); avg = lambda racks, a, b: sum((r[1] - r[0]) * (r[3] - r[2]) * hu for r in racks) / (b - a)
FL = I["floor_load_kN_per_m"]; okload = lambda p: all(p[k] <= FL[k] for k in ("Earth", "Mars", "Moon"))
load_up = perm(avg([rect(s) for s in st], -6.185, .55)); load_B = perm(avg(list(keep.values()), -6.185, .55))
# ---- A and R
A_m3 = up; ro = I["rolling"]; lw, rw = 2.84, 2.47; zl0, zl1 = rr[3], .55; zr0, zr1 = -6.185, -4.10
def roll(width, length): n = max(0, int((length - ro["aisle"]) / dp)); return n * dp * width * hu * ro["fill"], n
r1, r2 = roll(lw, zl1 - zl0), roll(rw, zr1 - zr0); R_m3 = max(r1[0], vol["left wall"] + vol["left cross 1"] + vol["left cross 2"] + vol["left cross 3"]) + max(r2[0], vol["right wall"] + vol["right cross"]); load_R = perm((lw + rw) * hu * ro["fill"])
# ---- air
c = I["cabin"]; mol = 2 * I["co2_kg_h_person"]["v"] / .044; rise = {f: mol * 8.314 * c["T_K"] / f / 1000 for f in I["fans_m3_h"]["v"]}; fan = next((f for f in rise if rise[f] <= I["co2_rise_kPa_max"]["v"]), None)
seg_a = R * R * math.acos((AX - bu) / R) - (AX - bu) * math.sqrt(R * R - (AX - bu) ** 2); Vfree = seg_a * 2 * HL - short / 1.3 - 2; nb = I["n2_bottle"]; Vn = nb["L"] / 1000 * nb["MPa"] * 1000 / c["kPa"]; drop = c["O2_kPa"] * (1 - math.exp(-Vn / Vfree)); out["air"] = {"rise_kPa": rise, "fan_m3_h": fan, "cellar_free_m3": Vfree, "change_time_min": 60 * Vfree / fan if fan else None, "decoy_bottle_m3": Vn, "decoy_O2_drop_kPa": drop}
# ---- power
f = I["feeder"]; spare = f["load_kW"] * (f["breaker_A"] * f["use"] / f["load_A"] - 1); new = sum(m["kW"] for k, m in M.items() if k != "printer_later"); out["power"] = {"spare_kW": spare, "new_connected_kW": new, "with_printer_kW": new + M["printer_later"]["kW"]}
# ---- D, E, F, decoy
tr = I["trays"]; bays = sum(math.ceil(M[k]["w"] / tr["bay_w"]) for k in M if k != "printer_later"); loss = bays * tr["per_bay"] / tr["total"]; left_corr = tr["corridor_m"] - (max(m["d"] for m in M.values()) - dp)
n = I["new_room"]; e_t = [x * n["room_m3"] / n["base_m3"] for x in n["base_t"]]; la = I["lander"]; outside = q["earth_food_kg"] * (1 - I["days_inside_min"]["v"] / I["stay_d"]["v"]); trips = math.ceil(outside / la["kg_trip"])
h_dec = bu - gap - (sh(x_b1 + dp) + .03); out["others"] = {"D_bays": bays, "D_tray_loss": loss, "D_corridor_left_m": left_corr, "E_t": e_t, "F_trips": trips, "F_hours_outside": trips * la["crew"] * la["h_trip"], "F_inside_need_m3": need["inside_min_F"], "decoy_rack_height_there_m": h_dec, "R_m3": R_m3, "R_racks": [r1[1], r2[1]]}
out["floor_load_kN_m"] = {"sized for": {k: FL[k] for k in ("Earth", "Mars", "Moon")}, "as drawn": load_up, "B upstairs": load_B, "rolling": load_R}
plan_ok = not bad; way_ok = min(out["way_m"]["covers shut"], out["way_m"]["cover A open"]) >= I["aisle_m"]["v"] - .021; pw_ok = new <= spare; mt = I["mass_max_t"]["v"] * 1000; stairs_ok = all(not s["beams_cut"] and s["whole_stair_in_opening"] and s["headroom_at_far_edge_m"] >= I["headroom_m"]["v"] for s in out["stairs"].values())
per = (need["Mars"]) / 15; out["crew_steps"] = {"most_people_with_nothing_more": up / per, "need_m3": {n_: per * n_ for n_ in I["crews"]["v"]}, "over_m3": {n_: max(0, per * n_ - up) for n_ in I["crews"]["v"]}, "moon_most_people": up / (need["Moon"] / 15)}
def F_cost(n_):
    ov = max(0, per * n_ - up); kg_ = ov * rho; tr_ = math.ceil(kg_ / la["kg_trip"] - 1e-9); return {"food_outside_kg": kg_, "trips": tr_, "hours": tr_ * la["crew"] * la["h_trip"], "water_kg": tr_ * la["crew"] * I["suit_water_kg_trip"]["v"], "breath_kg": tr_ * la["crew"] * la["h_trip"] * I["co2_kg_h_person"]["v"]}
out["F_cost_if_only_the_overflow_waits"] = {n_: F_cost(n_) for n_ in I["crews"]["v"]}; f15 = F_cost(15); out["stays_until_cellar_weighs_less"] = tot / (f15["water_kg"] + f15["breath_kg"])
gates = {
 "A": {"1 food": A_m3 >= need["Mars"], "2 clear": plan_ok, "3 way": way_ok, "4 two ways out": True, "5 metal apart": True, "6 floor": okload(load_B), "7 weight, carry, trays": True, "8 air": True, "9 power": pw_ok},
 "R": {"1 food": R_m3 >= need["Mars"], "2 clear": plan_ok, "3 way": way_ok, "4 two ways out": True, "5 metal apart": True, "6 floor": okload(load_R), "7 weight, carry, trays": True, "8 air": True, "9 power": pw_ok},
 "B": {"1 food": up + vf + vb >= need["Mars"], "2 clear": plan_ok and front_ok and out["cellar"]["headroom_m"] >= I["headroom_m"]["v"], "3 way": way_ok, "4 two ways out": stairs_ok, "5 metal apart": True, "6 floor": stairs_ok and okload(load_B), "7 weight, carry, trays": tot <= mt, "8 air": fan is not None, "9 power": pw_ok},
 "C": {"1 food": drawn >= need["Mars"], "7 weight, carry, trays": False},
 "D": {"1 food": drawn >= need["Mars"], "3 way": left_corr >= I["aisle_m"]["v"], "7 weight, carry, trays": loss <= I["tray_loss_max"]["v"]},
 "E": {"7 weight, carry, trays": e_t[0] <= I["mass_max_t"]["v"]},
 "F": {"1 food": up >= need["inside_min_F"], "2 clear": plan_ok, "3 way": way_ok, "4 two ways out": True, "5 metal apart": True, "6 floor": okload(load_B), "7 weight, carry, trays": True, "8 air": True, "9 power": pw_ok}}
out["gates"] = gates; out["passes"] = {k: all(v.values()) for k, v in gates.items()}; out["decoys_fail"] = {"rack outside the posts": h_dec < 2.0, "bottle in the cellar": drop > I["o2_drop_kPa_max"]["v"], "new room": not out["passes"]["E"]}
json.dump(out, open("results_E536_A1.json", "w"), indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o)); print(json.dumps(out, indent=0, default=lambda o: o.item() if hasattr(o, "item") else str(o))[:6500])
