"""E-553: see prereg_E553.md. python3 run_E553.py OUT.json   AI safety gate not yet passed; human review required (DR-25)."""
import json, math, sys, itertools
I = json.load(open("inputs_E553.json")); v = lambda k: I[k]["v"]; W = v("water"); BR = v("branch"); ST = v("station"); DR = v("drain"); C = v("coolers"); ESM = v("esm_kg_kW")
sat = lambda T: 611.2 * math.exp(17.62 * T / (243.12 + T)); vap = lambda T, RH: sat(T) * RH / 100
def dew(T, RH): x = math.log(vap(T, RH) / 611.2); return 243.12 * x / (17.62 - x)
grams = lambda T, RH: vap(T, RH) * 18.015 / (8.314 * (T + 273.15))   # g/m3
def rh_drip(Tw, T): return 100 * sat(Tw) / sat(T)
def eps(NTU, Cr): return 1 - math.exp(-NTU) if Cr < 1e-6 else 1 - math.exp((math.exp(-Cr * NTU ** .78) - 1) * NTU ** .22 / Cr)
def ntu(e, Cr):
    lo, hi = .01, 30
    for _ in range(80): m = (lo + hi) / 2; lo, hi = (m, hi) if eps(m, Cr) < e else (lo, m)
    return (lo + hi) / 2
def per_K(t, mw, fa, blocked=0.):   # W per K between the air and the water going in, in the cabin
    Va, Qs, Qt, *_ = C[t]; d, cp = v("air_density"), v("cp_air"); Car = Va / 3600 * d["rated"] * cp["rated"]; mwr = Qt * 1e3 / (5 * W["cp"]); Cwr = mwr * W["cp"]; UA = ntu(Qs * 1e3 / 20 / Car, Car / Cwr) * Car
    Ca = Va * (1 - blocked) / 3600 * d["cabin"] * cp["cabin"]; Cw = mw * W["cp"]; R = fa / (d["cabin"] / d["rated"]) ** v("air_power") + (1 - fa) * (mwr / mw) ** .8; U = UA * (1 - blocked) / R
    a, b = min(Ca, Cw), max(Ca, Cw); return eps(U / a, a / b) * a, Cw
mgmax = math.pi * (BR["id_mm"] / 2000) ** 2 * BR["speed"] * W["rho"]   # kg/s one 12.7 mm branch may carry
def split(n, k): return [n // k + (i < n % k) for i in range(k)] if n else []
def flow(t, g, direct, T_in, fa, bl):   # water through one cooler of a group of g
    r = C[t][2] * 1e3 / (5 * W["cp"]); m = min(r, mgmax / g)
    if direct:   # straight on the main: the flow follows the 6 K the loop is sized for, at 27 degC
        for _ in range(60): m2 = per_K(t, m, fa, bl)[0] * (27 - T_in) / v("main_rise_K") / W["cp"]; m = min(r, mgmax / g, (m + m2) / 2)
    return m
hang = lambda g, s: 2 * W["sigma"] / (W["rho"] * v("gravity")[g] * s / 1000) * 1000   # mm of water held between fins, wetted
def piece(loop, opt, t, n, fa, T_st, world, gap):
    wet = opt in "AB"; T_in = v("water_in_C")[loop] if wet else T_st; bl = min(.9, hang(world, gap) / v("fins")["coil_mm"]) if wet else 0.; k = min(v("groups"), n); G = split(n, k); ms = [flow(t, g, wet, T_in, fa, bl) for g in G]; K = [per_K(t, m, fa, bl)[0] for m in ms]
    return dict(T_in=T_in, blocked=bl, groups=G, flows=ms, K=K, sum=sum(k_ * g for k_, g in zip(K, G)), worst_cooler=sum(k_ * g for k_, g in zip(K, G)) - max(K), worst_group=min(sum(k_ * g for k_, g in zip(K, G)) - k_ * g for k_, g in zip(K, G)))
def Tair(T_in, Q, K): return T_in + Q * 1e3 / K if K > 0 else 999.
def judge(loop, p, i, heat):
    if loop == "H":
        a, b, c = (Tair(p["T_in"], heat[i], p[x]) for x in ("sum", "worst_cooler", "worst_group")); return dict(all=round(a, 2), one_out=round(b, 2), group_out=round(c, 2), ok=a <= v("air_most")["T"] and b <= v("T_fault_C") and c <= v("T_fault_C"))
    a = Tair(p["T_in"], v("heat_survival_kW")[i], p["sum"]); return dict(all=round(a, 2), ok=a <= v("T_fault_C"))
def pump_W(ms, G, t):   # one station: coils in parallel and 10.5 m of branch
    m = sum(a * g for a, g in zip(ms, G)); u = m / W["rho"] / (math.pi * (BR["id_mm"] / 2000) ** 2); r = C[t][2] * 1e3 / (5 * W["cp"]); dp = C[t][6] * 1e3 * (ms[0] / r) ** 2 + .3164 / (W["rho"] * u * BR["id_mm"] / 1000 / 1e-3) ** .25 * BR["m_a_group"] / (BR["id_mm"] / 1000) * W["rho"] * u * u / 2; return max(ST["pump_least_W"], dp * m / W["rho"] / ST["pump_eff"])
def weigh(opt, sets):   # sets: list of (loop, piece, type, piece dict)
    kg = W_ = 0.; ng = ns = 0; loops = set()
    for loop, i, t, p in sets:
        n = sum(p["groups"]); kg += n * C[t][4] * v("mount") + len(p["groups"]) * BR["kg_a_group"]; W_ += n * C[t][3]; ng += len(p["groups"]); loops.add(loop)
        if opt == "C":
            for m, g in zip(p["flows"], p["groups"]): kg += ST["kg"]; W_ += pump_W([m], [g], t); ns += 1
        if opt == "D": kg += ST["kg"] + ST["kg_second_pump"] + 2 * 4.3 * .45; W_ += pump_W([p["flows"][0]], [p["groups"][0]], t) * len(p["groups"]); ns += 1
        if opt == "B": kg += DR["tube_kg_m"] * (n * DR["m_a_cooler"] + len(p["groups"]) * DR["m_a_group"])
    if opt == "B": kg += 3 * DR["sump_kg"] + DR["line_m"] * DR["tube_kg_m"]; W_ += 3 * DR["sump_W"]
    if opt == "E": kg += len(loops) * (ST["kg"] + ST["kg_second_pump"] + 2 * 22 * .5 + 4 * .5); W_ += len(loops) * 40; ns = len(loops)
    return dict(kg=round(kg, 1), W=round(W_, 1), stations=ns, moon=round(kg + W_ / 1e3 * ESM["moon"], 1), mars=round(kg + W_ / 1e3 * ESM["mars"], 1))
Td = dew(v("air_most")["T"], v("air_most")["RH"]); need = Td + v("dew_margin_K")
def g1(opt, loop, T_st, world, gap):
    T_in = v("water_in_C")[loop] if opt in "AB" else T_st
    if T_in >= need: return True, "dry"
    if opt != "B": return False, "wet, nothing catches it"
    b = hang(world, gap) / v("fins")["coil_mm"]; return b <= v("blocked_most"), f"wet, {100 * b:.0f}% of the coil full"
def drawn(opt, fa, T_st, world, gap, heat):
    s = []; J = {}
    for loop in "HE":
        for i, (t, n) in enumerate(v("drawn")[loop]): p = piece(loop, opt, t, n, fa, T_st, world, gap); s.append((loop, i, t, p)); J[f"{loop}{i + 1}"] = dict(cooler=t, n=n, kW_each_at_27=[round(k * (27 - p["T_in"]) / 1e3, 3) for k in p["K"]], **judge(loop, p, i, heat))
    return s, J
def best(opt, fa, T_st, world, gap, heat):
    s = []
    for loop in "HE":
        for i in range(3):
            B = None
            for t in C:
                for n in range(1, 9):
                    if n * C[t][5] > v("piece")["lengths"][i] / 2: break
                    p = piece(loop, opt, t, n, fa, T_st, world, gap)
                    if judge(loop, p, i, heat)["ok"]:
                        w = weigh(opt if opt in "CD" else "x", [(loop, i, t, p)])[world.lower()]
                        if B is None or w < B[0]: B = (w, loop, i, t, p)
                        break
            if B is None: return None
            s.append(B[1:])
    return s
def run(fa, T_st=None, gap=None, heat=None):
    T_st = T_st or ST["T"]; gap = gap or v("fins")["gap_mm"]; heat = heat or v("heat_kW"); o = {}
    for world in ("Moon", "Mars"):
        R = o[world] = {}
        for opt in "ABCDE":
            r = R[opt] = {"G1": {l: g1(opt, l, T_st, world, gap) for l in "HE"}}; r["G1 ok"] = all(x[0] for x in r["G1"].values()); s, J = drawn(opt, fa, T_st, world, gap, heat); r["as drawn"] = dict(judged=J, ok=all(j["ok"] for j in J.values()), **weigh(opt, s)); b = best(opt, fa, T_st, world, gap, heat)
            r["best set"] = None if b is None else dict(set=[f"{l}{i + 1}: {sum(p['groups'])} x {t}" for l, i, t, p in b], **weigh(opt, b)); wetover = [k for k, (x, s_) in v("cooler_x").items() for m, (a, z, q) in v("boards_x").items() if q == s_ and x + .35 > a - .3 and x - .35 < z + .3]; r["G3"] = opt not in "AB" or not wetover; r["G3 which"] = wetover if opt in "AB" else []
            r["passes"] = r["G1 ok"] and r["G3"] and (r["as drawn"]["ok"] or b is not None)
        ok = {k: min([r["best set"][world.lower()]] if r["best set"] else [9e9]) for k, r in R.items() if r["passes"]}; ok = {k: min(x, R[k]["as drawn"][world.lower()] if R[k]["as drawn"]["ok"] else 9e9) for k, x in ok.items()}
        if ok:
            m = min(ok.values()); near = [k for k, x in ok.items() if x <= 1.1 * m]; ch = min(near, key=lambda k: (k == "B", ok[k])); a = R[ch]["as drawn"]; R["choice"] = dict(option=ch, esm=ok, coolers="as drawn" if a["ok"] and a[world.lower()] <= 1.1 * ok[ch] else "best set")
        else: R["choice"] = None
    return o
out = {"dew point of the wettest allowed air": round(Td, 2), "water must be at least": round(need, 2), "drips above, at 27 degC (% humidity)": {str(T): round(rh_drip(T, 27), 1) for T in (4, 15, 17, 20)}, "drips above, at 22 degC": {str(T): round(rh_drip(T, 22), 1) for T in (4, 15, 17, 20)}}
loss = sum(P * d / 100 * f * f for _, P, d, f in v("feeders")); out["feeder losses today, kW"] = round(loss, 2); heat = v("heat_kW"); f = loss / v("losses_E166_kW"); heat = [h * f for h in heat] if f > 1.05 else heat; out["heat used"] = heat
out["rule of thumb at 17 degC"] = {t: round(C[t][1] * (27 - 17) / 20 * .564, 2) for t in ("D24", "D15", "D11")}
fa = v("air_side_share"); out["main"] = run(fa, heat=heat); out["range"] = {str(I["air_side_share"][k]): {w: x["choice"] for w, x in run(I["air_side_share"][k], heat=heat).items()} for k in ("low", "high")}
out["planted"] = {"station at 16 degC": run(fa, T_st=16, heat=heat)["Moon"]["C"]["G1 ok"], "fins 1.0 mm apart, Moon": run(fa, gap=1.0, heat=heat)["Moon"]["B"]["G1 ok"], "three coolers in piece 1 at 20 degC": judge("H", piece("H", "C", "D24", 3, fa, 20, "Moon", 2.1), 0, heat)}
F = v("foam")
def foam(od, T, Ta, RH):
    r1 = od / 2000; mm = 0; Ts = dew(Ta, RH) + v("dew_margin_K")
    while True:
        mm += 1; r2 = r1 + mm / 1000; hA = F["h"] * r2; k = F["k"] / math.log(r2 / r1)
        if (k * T + hA * Ta) / (k + hA) >= Ts: return mm
out["foam_mm"] = {od: dict(drawn=d, corridor_27_60=foam(float(od), 4, 27, 60), growth_room_23_70=foam(float(od), 4, 23, 70), growth_room_if_8_degC=foam(float(od), 8, 23, 70)) for od, d in F["drawn_mm"].items()}
a, u, r_ = grams(27, 60), grams(22, 50), grams(23, 70); S = v("door_air"); out["water"] = dict(room_g_m3=round(r_, 1), habitat_g_m3=round(u, 1), over_a_4_degC_coil_g_m3=round(grams(8, 100), 1), litres_a_day_through_doors=round(S["m3_each"] * S["openings_a_day"] * (r_ - grams(8, 100)) / 1e3, 1), litres_a_day_if_150_m3_h_from_the_habitat=round(150 * 24 * (u - grams(8, 100)) / 1e3, 1))
q = v("co2"); lim = q["limit_mmHg"] * 133.32 - q["habitat_ppm"] * 1e-6 * q["p_kPa"] * 1e3; g = lim * 44.01 / (8.314 * 295.15); src = q["kg_h_rest"] * q["work_factor"] * q["people"] * 1e3; out["air"] = dict(m3_h_a_piece=round(src / g, 0), three_pieces=round(3 * src / g, 0), ducts_left_without_meal_or_boost=v("duct_m3h")["most"] - v("duct_m3h")["rooms_most"], ducts_left_in_a_meal=v("duct_m3h")["most"] - v("duct_m3h")["rooms_most"] - v("duct_m3h")["meal"], hours_without_air=round(v("piece")["m3"] * g / src, 1))
json.dump(out, open(sys.argv[1], "w"), indent=1); print(json.dumps({k: out[k] for k in out if k not in ("main",)}, indent=0)[:3500]); print(json.dumps({w: x["choice"] for w, x in out["main"].items()}))
