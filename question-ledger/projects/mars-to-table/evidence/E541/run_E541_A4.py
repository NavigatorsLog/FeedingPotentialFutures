"""E-541: fire water worked out. Reads inputs_E541.json only. AI safety gate not yet passed; human review required (DR-25)."""
import json, math, sys
I = json.load(open("inputs_E541.json")); I["spaces"]["growth room, above the lights"] = dict(n=4, L=14.5, lines=2, m2=60.0, line_gap=2.1, wall=1.4, free_m3=520., src="room.js; A3"); BUILT = {"growth room, between the racks": 15, "growth room, above the upper trays": 8, "growth room, above the lights": 8, "growth room, under the floor at the pumps": 2, "commons floor": 8, "mushroom room": 1, "repair room": 1, "cellar": 4, "cooking line": 3, "corridor piece": 3, "Lookout room": 1}   # A4: as drawn in the 3D model
v = lambda *p: __import__("functools").reduce(lambda o, k: o[k], p, I)["v"]; O = {}
ceil = lambda x: math.ceil(x - 1e-9)
# R1 drops
need = v("drop", "margin") * I["drop"]["high"]["bar"][0]; low = I["drop"]["low"]; old = v("old", "pipe_bar")
near = low["um"][min(range(3), key=lambda i: abs(low["bar"][i] - old))]
O["R1"] = dict(nozzle_bar_needed=need, as_drawn_bar=old, as_drawn_um=near, goal_um=v("drop", "goal_um"), as_drawn_passes=near <= v("drop", "goal_um"), high_um=I["drop"]["high"]["um"], high_passes=I["drop"]["high"]["um"] <= v("drop", "goal_um"))
q = v("nozzle", "K") * math.sqrt(need)
# R2 nozzles
S, a, w, m = {}, v("nozzle", "spacing_m"), v("nozzle", "wall_m"), v("nozzle", "apart_m")
for n, s in I["spaces"].items():
    per = max(1, ceil((s["L"] - 2 * w) / a) + 1) if s["L"] > 2 * w else 1
    per = max(per, ceil(s.get("least", 1) / s["lines"])); 
    if s.get("double"): per = max(per, s["now"])
    N = BUILT[n]; per = N // s["lines"]; step = (s["L"] - 0) / per; ql = s["m2"] / N * v("nozzle", "cellar_L_m2_min") if s.get("double") else q
    S[n] = dict(rooms=s["n"], nozzles=N, along_m=step, m2_each=s["m2"] / N, L_min_each=ql, L_m2_min=ql * N / s["m2"], ok=step <= a and s["line_gap"] <= a and s["wall"] <= w and (per == 1 or step >= m) and (s["lines"] == 1 or s["line_gap"] >= m))
O["spaces"] = S; old_n = v("old", "growth_nozzles"); g = I["spaces"]["growth room, between the racks"]
O["R2"] = dict(all_ok=all(x["ok"] for x in S.values()), growth_room=sum(x["nozzles"] for k, x in S.items() if k.startswith("growth")), base=sum(x["nozzles"] * x["rooms"] for x in S.values()), old_eight="cover_E541_built.json")
# R3 water
two = {n: v("demand", "open_no_power") * x["L_min_each"] if x["nozzles"] > 1 else x["L_min_each"] for n, x in S.items()}
many = {n: min(v("demand", "open_many"), x["nozzles"]) * x["L_min_each"] for n, x in S.items()}
A = max(two.values()) * v("demand", "min_minutes"); B = max(many.values()) * v("demand", "many_one_loss_min"); C = max(many.values()) * v("demand", "min_minutes") / 2; W = max(A, B, C)
nb = ceil(W / v("bottle", "usable") / v("bottle", "water_L")); gross = nb * v("bottle", "water_L"); use = gross * v("bottle", "usable")
O["R3"] = dict(a_two_ten_min_L=A, a_worst=max(two, key=two.get), b_many_five_min_L=B, c_many_ten_min_half_L=C, need_L=W, water_bottles=nb, set_L=gross, usable_L=use, flow_many=max(many.values()), minutes={n: dict(two_one_set=use / two[n], many_one_set=use / many[n], many_both=2 * use / many[n]) for n in S})
# check against E-538's own sum
O["control_E538"] = {str(r): max(2 * r * m2 / math.ceil(m2 / 9.0) * 10 for m2 in (114.0, 107.0, 25.8, 25.0, 4.0)) for r in (.9, 5.0)}
# driving gas, per set
def gas(water, P):
    r = (v("bottle", "gas_bar") / v("gas", "Z300") / P) ** (1 / v("gas", "n")); V = water / (r - 1); n = ceil(V / v("bottle", "gas_L")); return dict(L=V, bottles=n, gross=n * v("bottle", "gas_L"), kg=n * v("bottle", "gas_L") * v("gas", "kg_L_300"), MJ=v("bottle", "gas_bar") * 1e5 * n * v("bottle", "gas_L") / 1e3 / .4 * (1 - (.565 / v("bottle", "gas_bar")) ** (.4 / 1.4)) / 1e6)
P = need + v("pipe", "loss_bar"); Gs = gas(gross, P)
def stored(water, P):
    x = gas(water, P); return [water + water * v("bottle", "water_kg_L")[i] * (1 + v("bottle", "frame")) + x["gross"] * v("bottle", "gas_kg_L")[i] * (1 + v("bottle", "frame")) + x["kg"] for i in (0, 1)], x
kwm = max(many.values()) * v("pump", "bar") * v("pump", "kW_per_L_min_bar"); pmp = [v("pump", "kg") + v("pump", "motor_kg")[i] + v("pump", "feeder_kg") for i in (0, 1)]
H, _ = stored(gross, P); first = ceil(A / v("bottle", "usable") / v("bottle", "water_L")) * v("bottle", "water_L"); rest = max(0, W - first * v("bottle", "usable")); M0, gm = stored(first, P); Mx = [M0[i] + rest * (1 + v("pump", "tank_kg_L")) + pmp[i] for i in (0, 1)]; Pm = [W * (1 + v("pump", "tank_kg_L")) + pmp[i] for i in (0, 1)]
opt = {"high pressure, all stored": dict(kg=H, drops=True, no_power=True, MJ=Gs["MJ"]), "high pressure, stored for two nozzles, pump for more": dict(kg=Mx, drops=True, no_power=True, MJ=gm["MJ"]), "high pressure, pump only": dict(kg=Pm, drops=True, no_power=False, MJ=0.), "as drawn, 16 bar": dict(kg=None, drops=O["R1"]["as_drawn_passes"], no_power=True, MJ=None)}
ok = {k: x for k, x in opt.items() if x["drops"] and x["no_power"]}; best = min(ok, key=lambda k: sum(ok[k]["kg"])); near10 = [k for k in ok if sum(ok[k]["kg"]) <= 1.1 * sum(ok[best]["kg"])]; pick = min(near10, key=lambda k: ok[k]["MJ"]) if len(near10) > 1 else best
if len(near10) > 1 and abs(ok[pick]["MJ"] - ok[best]["MJ"]) < 1e-6: pick = best
O["R8"] = dict(options=opt, pump_kW=kwm, pick=pick); O["gas"] = Gs; O["set_bar"] = P
# R4 gas into a room
O["R4"] = {n: dict(rise_kPa=v("bottle", "gas_bar") / v("gas", "Z300") * Gs["gross"] / 1e3 / s["free_m3"] * 100, ) for n, s in I["spaces"].items()}
for x in O["R4"].values(): x["below_relief"] = v("cabin", "kPa") + x["rise_kPa"] + v("cabin", "fire_kPa") < v("cabin", "relief_kPa")
O["R4_passes_without_stop"] = all(x["below_relief"] for x in O["R4"].values())
# R5 pipe
def loss(L, Q, d):  # bar; Haaland
    d = d / 1e3; u = Q / 6e4 / (math.pi / 4 * d * d); Re = u * d / 1.0e-6; f = (-1.8 * math.log10((v("pipe", "rough_mm") / 1e3 / d / 3.7) ** 1.11 + 6.9 / Re)) ** -2; return f * L / d * 500 * u * u / 1e5
def wall(od):
    for t in v("pipe", "walls_mm"):
        if 2 * v("pipe", "Fu_MPa") * t / (od * v("pipe", "design_bar") / 10) >= v("pipe", "burst"): return t
Lm = {k: x["v"] for k, x in I["lengths_m"].items()}; Lm["set_to_header"] = 6.0   # A1; F = max(many.values()); big_m = 2 * (Lm["set_to_header"] + Lm["spine"] + 5 * Lm["branch"]); small_m = 4 * (Lm["room_main"] + Lm["room_crown"] + Lm["room_low"]) + Lm["commons"] + Lm["cellar"] + Lm["galley"] + Lm["lookout"] + 10; best_p = None; tab = []
kgm = lambda od, t: math.pi * (od - t) * t * 1e-6 * v("pipe", "rho") * (1 + v("pipe", "extra_kg"))
F = max(many.values()); big_m = 2 * (Lm["set_to_header"] + Lm["spine"] + 5 * Lm["branch"]); small_m = 4 * (Lm["room_main"] + Lm["room_crown"] + Lm["room_low"] + 14) + Lm["commons"] + Lm["cellar"] + Lm["galley"] + Lm["lookout"] + 10; best_p = None; tab = []; kgm = lambda od, t: math.pi * (od - t) * t * 1e-6 * v("pipe", "rho") * (1 + v("pipe", "extra_kg"))
for P1 in (60, 62, 64, 66, 68, 70):   # A1: set pressure and pipe chosen together
    x = gas(gross, P1); gm_ = 2 * sum(x["gross"] * k * (1 + v("bottle", "frame")) for k in v("bottle", "gas_kg_L")) / 2 + 2 * x["kg"]
    for od in v("pipe", "od_mm"):
        for od2 in v("pipe", "od_mm"):
            t, t2 = wall(od), wall(od2)
            if t is None or t2 is None or od2 > od: continue
            dp = loss((Lm["set_to_header"] + Lm["spine"] + Lm["branch"]) * v("pipe", "fittings"), F, od - 2 * t) + loss(Lm["room_main"] / 2 * v("pipe", "fittings"), F / 2, od2 - 2 * t2); kg = big_m * kgm(od, t) + small_m * kgm(od2, t2); r = dict(set_bar=P1, header=[od, t], room=[od2, t2], loss_bar=dp, pipe_kg=kg, gas_kg=gm_, kg=kg, whole=kg + gm_, ok=dp <= P1 - need); tab.append(r)
            if r["ok"] and (best_p is None or r["whole"] < best_p["whole"]): best_p = r
P = best_p["set_bar"]; Gs = gas(gross, P); H, _ = stored(gross, P); O["gas"] = Gs; O["set_bar"] = P; O["set_kg"] = H; opt["high pressure, all stored"].update(kg=H, MJ=Gs["MJ"])
for n, s in I["spaces"].items(): O["R4"][n]["rise_kPa"] = v("bottle", "gas_bar") / v("gas", "Z300") * Gs["gross"] / 1e3 / s["free_m3"] * 100
O["R5"] = dict(table=tab, pick=best_p, header_m=big_m, room_m=small_m, as_drawn_burst_x=2 * v("pipe", "Fu_MPa") * v("old", "wall_mm") / (v("old", "od_mm") * v("pipe", "design_bar") / 10))
# R6 cold: corridor as one lump of its own metal and air, then with all the water in it
c = {}; sp = I["heat"]["spine"]
for wld in ("moon", "mars"):
    UA = sp["area"] * v("heat", "U")[wld] * v("heat", "leak"); sk = v("heat", "sink")[wld]; t = lambda C, T: C / UA * math.log((20 - sk) / (T - sk)) / 3600
    metal = sp["shell_kg"] * 900 + 234 * .68 * 1000; wet = metal + (sp["water_L"] + 2 * gross) * 4180
    c[wld] = dict(pipes_to_5C_h=t(metal, 5), pipes_to_0C_h=t(metal, 0), bottles_there_to_5C_h=t(wet, 5), need_h=v("heat", "need_h")[wld], room_h=v("heat", "room")[wld])
O["R6"] = c; id_ = lambda p: p[0] - 2 * p[1]; vol = lambda p, L: math.pi / 4 * id_(p) ** 2 * 1e-3 * L
fill = vol(best_p["header"], Lm["set_to_header"] + Lm["spine"] + Lm["branch"]) + vol(best_p["room"], Lm["room_main"] + Lm["room_crown"] + Lm["room_low"]); O["R6_dry"] = dict(litres=fill, seconds=fill / F * 60, ok=fill / F * 60 <= v("dry", "fill_s"))
# R3 d and R7: one loss after another
sp_ = ["C1 commons", "C1 cellar", "SP1", "SP2", "SP3", "G1", "G2", "G3", "G4", "Lookout"]; gone = lambda place, lost: place == lost or (lost.startswith("C1") and place.startswith("C1"))
P_ = {}
for n, (p1, p2) in I["place"]["options"].items():
    bad = []
    for lost in sp_ + ["set 1", "set 2", "header 1", "header 2", "power"]:
        live = 2 - (lost in ("set 1", "header 1") or gone(p1, lost)) - (lost in ("set 2", "header 2") or gone(p2, lost))
        if live * use < A: bad.append(lost)
    left = 2 * use - F * v("break", "minutes"); warm = {}
    for wld in ("moon", "mars"):
        def h(p): return min(c[wld]["room_h"]) if p.startswith("G") else c[wld]["bottles_there_to_5C_h"] if p.startswith("SP") else None
        warm[wld] = [h(p1), h(p2)]
    needm = dict(moon=v("heat", "need_h")["moon"], mars=v("heat", "need_h")["mars"])
    w_ok = all(all(x is not None and x >= (needm[k] if not (k == "mars" and p.startswith("G")) else v("heat", "room_need_before")) for x, p in zip(warm[k], (p1, p2))) for k in warm)
    P_[n] = dict(one_loss_ok=not bad, fails_on=bad, broken_branch_leaves_L=left, broken_ok=left >= A, gas_allowed=not any(p in I["place"]["no_gas"] for p in (p1, p2)), warm_h=warm, warm_ok=w_ok, ok=not bad and left >= A and not any(p in I["place"]["no_gas"] for p in (p1, p2)) and w_ok)
O["R7"] = P_
O["total_t"] = [(2 * H[i] + best_p["kg"] + O["R2"]["base"] * v("nozzle", "kg") + 10 * 4) / 1000 for i in (0, 1)]
O["listing_30_min_L"] = F * v("demand", "listing_minutes"); O["density"] = {n: x["L_m2_min"] for n, x in S.items()}
json.dump(O, open(sys.argv[1] if len(sys.argv) > 1 else "results_E541_A4.json", "w"), indent=1)
