"""E-555: warm part of the root store. python3 run_E555.py   AI safety gate not yet passed; human review required (DR-25)."""
import json, math
I = json.load(open("inputs_E555_A1.json")); v = lambda k: I[k]["v"]
psat = lambda T: 610.94 * math.exp(17.625 * T / (T + 243.04)); wv = lambda T, rh: rh / 100 * psat(T) / (461.5 * (T + 273.15))   # kg water a m3
dew = lambda T, rh: (lambda x: 243.04 * x / (17.625 - x))(math.log(rh / 100 * psat(T) / 610.94))
a, b, c = v("box_m"); w = v("wall_m"); k = v("k"); h = v("film"); m7 = v("sweet_kg_d") * v("cure_days")[1]; mall = (v("sweet_kg_d") + v("white_kg_d")) * v("stock_days"); mcool = mall - m7; ia, ib, ic = a - 2 * w, b - 2 * w, c - 2 * w; W1 = v("heat_per_ml") * 4184 / 86400 / 1000   # W a kg for each ml
U = lambda t: 1 / (t / k + 1 / h); cr = v("crate_m"); lev = math.ceil(v("cure_days")[1] / (math.floor(ib / cr[1] + 1e-9) * math.floor(ia / cr[0] + 1e-9))); hw = lev * cr[2] + .02; fg = lambda T: 2.501e6 - 2361 * T
def geometry(way):
    if way == "own box": x, y, z = ia + .12, ib + .12, hw + .12; A = 2 * (x * y + x * z + y * z); return dict(out=A * U(.06), cold=0, cool_h=ic, kg=A * v("skin_kg_m2") + sum(v("parts_kg").values()) + v("own_box_kg"), part=.06, floor=x * y)
    side = 2 * (a + b) * (hw + w) + a * b; return dict(out=side * U(w), cold=ia * ib * U(v("mix_m")), cool_h=ic - hw - v("mix_m"), kg=ia * ib * v("skin_kg_m2") + sum(v("parts_kg").values()), part=v("mix_m"), floor=0)
def steady(G, room, resp, heat, vent):      # warm part with a heater heat and a vent flow m3/h of room air
    lo, hi = -20., 200.
    def net(T): return resp * W1 * m7 + heat - G["out"] * (T - room) - G["cold"] * (T - v("set_C")) - v("sweet_kg_d") * v("cp") * 1000 * max(0, T - room) / 86400 - vent / 3600 * max(0, wv(T, v("RH_design")) - wv(room, 45)) * fg(T)
    for _ in range(60): mid = (lo + hi) / 2; lo, hi = (mid, hi) if net(mid) > 0 else (lo, mid)
    return lo
def cool_load(G, room, resp, warm):
    A = 2 * (a * b + a * (G["cool_h"] + 2 * w) + b * (G["cool_h"] + 2 * w)) - (a * b if warm else 0); leak = A * k / w * (room - v("set_C")); own = resp * W1 * mcool
    fresh = (v("white_kg_d") * (room - v("set_C")) + v("sweet_kg_d") * ((v("cure_C")[1] if warm or G["cold"] == 0 else room) - v("set_C"))) * v("cp") * 1000 / 86400; return dict(leak=leak, own=own, fresh=fresh, from_warm=G["cold"] * (v("cure_C")[1] - v("set_C")), total=leak + own + fresh + G["cold"] * (v("cure_C")[1] - v("set_C")), UA=A * k / w)
def hours(UA, m, T0, T1, W, room, q):
    C = m * v("cp") * 1000; T, t = T0, 0.
    while (T < T1 if T1 > T0 else T > T1) and t < 2400 * 3600: T += 60 * (UA * (room - T) + q - W) / C; t += 60
    return t / 3600
O = {"warm part inside m": [round(ia, 3), round(ib, 3), round(hw, 3)], "kg healing": round(m7, 1), "kg in the cool part": round(mcool, 1)}
UA0 = 2 * (a * b + a * c + b * c) * k / w; ctl = [hours(UA0, 177, 14, 12, 60, 18, 0), hours(UA0, 177, 14, 18, 0, 27, 0)]; O["control"] = dict(hours=[round(x, 1) for x in ctl], wanted=[7.7, 23.6], ok=abs(ctl[0] / 7.7 - 1) < .02 and abs(ctl[1] / 23.6 - 1) < .02)
O["ways"] = {}
for way in ("W1 at the bottom", "W2 at the top", "W3 own box"):
    G = geometry("own box" if way[1] == "3" else way); R = dict(kg=round(G["kg"], 1), floor_m2=round(G["floor"], 2)); inside = way[1] != "3"; lo, hi = v("cure_C"); bad = []
    need = {}; free = {}
    for room in v("room_C"):
        for q in v("resp_warm"):
            n = G["out"] * (28.2 - room) + G["cold"] * (28.2 - v("set_C")) + v("sweet_kg_d") * v("cp") * 1000 * (28.2 - room) / 86400 - q * W1 * m7; need[f"{room}/{q}"] = round(n, 1); free[f"{room}/{q}"] = round(steady(G, room, q, 0, 0), 1)
    P = next((p for p in v("heater_W") if p >= max(need.values()) * v("heater_margin")), None); R["watts_needed"] = need; R["left_alone_C"] = free; R["heater_W"] = P
    flow = next((f for f in v("vent_m3h") if all(steady(G, room, q, 0, f) <= hi for room in v("room_C") for q in v("resp_warm"))), None); R["vent_m3h"] = flow
    if P is None or flow is None: bad.append("1 temperature")
    # 2 humidity and dripping
    td = dew(hi, v("RH_design")); face = hi - U(G["part"]) * (hi - v("set_C")) / h if inside else hi; side = hi - U(w if inside else .06) * (hi - min(v("room_C"))) / h; above = {"W1": face, "W2": side, "W3": side}[way[:2]]; R["dew_C"] = round(td, 1); R["face_above_C"] = round(above, 1); R["walls_C"] = round(side, 1); R["shelf_C"] = round(face, 1)
    if above < td: bad.append("2 drips on the roots")
    # water lost to the vent: it runs only as long as it must
    best = []   # amendment A1: every room with its own air
    for room in v("room_C"):
        for q in v("resp_warm"):
            extra = max(0, -(G["out"] * (hi - room) + G["cold"] * (hi - v("set_C")) + v("sweet_kg_d") * v("cp") * 1000 * (hi - room) / 86400 - q * W1 * m7)); per = wv(hi, v("RH_design")) - wv(room, 45); f = max(extra / (fg(hi) * per) * 3600, q * 1e-6 * m7 * 101.3 / v("kPa") / v("co2_most")); best.append((f, f * per * 24 * 7 / m7 * 100, room, q))
    f = max(x[0] for x in best); loss = max(x[1] for x in best); R["vent_needed_m3h"] = round(f, 2); R["water_lost_pct"] = round(loss, 1); R["water_lost_kg_d"] = round(loss / 100 * m7 / 7, 2)
    if loss > v("loss_most_pct"): bad.append("6 roots dry out")
    if flow is not None: R["vent_m3h"] = flow = max(flow, next(x for x in v("vent_m3h") if x >= f))
    # 3 room for the crates
    vol = ia * ib * G["cool_h"]; want = mcool / v("bulk") / v("fill"); R["cool_part_m3"] = [round(vol, 3), "needs", round(want, 3)]
    if vol < want: bad.append("3 no room")
    L = [cool_load(G, room, q, inside) for room in v("room_C") for q in v("resp_store")]; big = max(L, key=lambda x: x["total"]); R["cooler_load_W"] = {kk: round(x, 1) for kk, x in big.items()}; cw = next((x for x in range(60, v("cooler_most_W") + 1, 5) if x >= big["total"] * v("margin")), None); R["cooler_W"] = cw
    if cw is None: bad.append("4 cooler")
    # 5 faults
    F = []; C7 = m7
    for m in (m7 / 7, m7):
        for room in v("room_C"):
            for q in v("resp_warm"):
                s = m / m7; UAw = G["out"] + G["cold"]; tenv = (G["out"] * room + G["cold"] * v("set_C")) / UAw; own = q * W1 * m
                if P: ta, te = hours(UAw, m, hi, v("warm_alarm_C")[1], 0, tenv, own + P), hours(UAw, m, hi, v("cure_most_C"), 0, tenv, own + P); F.append(["heater stuck on", round(m), room, q, round(te - ta, 1) if te < 2399 else "never", round(steady(G, room, q, P, 0), 1)])
                ta, te = hours(UAw, m, hi, v("warm_alarm_C")[1], 0, tenv, own), hours(UAw, m, hi, v("cure_most_C"), 0, tenv, own); F.append(["fan dead", round(m), room, q, round(te - ta, 1) if te < 2399 else "never"])
    R["warm_faults_least_h"] = {n: min([x[4] for x in F if x[0] == n and x[4] != "never"] or ["never"]) for n in ("heater stuck on", "fan dead")}; R["heater_stuck_most_C"] = max(x[5] for x in F if x[0] == "heater stuck on") if P else None
    if any(x != "never" and x < v("react_h") for x in R["warm_faults_least_h"].values()) or (R["heater_stuck_most_C"] or 99) > 60: bad.append("5 warm part")
    K = []; UAc = big["UA"]
    for m in (mcool / 2, mcool):
        for q in v("resp_store"):
            if cw: K.append(["cooler stuck on", round(m), q, round(hours(UAc, m, 14, 12, cw, 18, q * W1 * m) - hours(UAc, m, 14, v("alarm_C")[0], cw, 18, q * W1 * m), 1)])
            K.append(["cooler dead", round(m), q, round(hours(UAc, m, 14, 18, 0, 27, q * W1 * m + big["from_warm"]) - hours(UAc, m, 14, v("alarm_C")[1], 0, 27, q * W1 * m + big["from_warm"]), 1)])
    R["cool_faults_least_h"] = {n: min(x[3] for x in K if x[0] == n) for n in ("cooler stuck on", "cooler dead") if any(x[0] == n for x in K)}
    if min(R["cool_faults_least_h"].values()) < v("react_h"): bad.append("5 cool part")
    R["fails"] = bad; R["passes"] = not bad; O["ways"][way] = R
O["decoys"] = {"D1 no warm place": dict(roots_C=14, passes=v("cure_C")[0] <= 14 <= v("cure_C")[1]), "D2 in the dryer": dict(C=35, RH=[20, 30], passes=35 <= v("cure_most_C") and 30 >= v("RH")[0])}
ok = [n for n in O["ways"] if O["ways"][n]["passes"]]; O["pass"] = ok
if ok: least = min(O["ways"][n]["kg"] for n in ok); near = [n for n in ok if O["ways"][n]["kg"] <= least + v("tie_kg")]; O["pick"] = sorted(near, key=lambda n: (n[1] == "1", n))[0]
json.dump(O, open("results_E555_A1.json", "w"), indent=1); print(json.dumps(O, indent=0)[:6000])
