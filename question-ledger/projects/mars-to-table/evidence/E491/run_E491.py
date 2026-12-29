"""E-491: soil cover as insulation. Usage: python3 run_E491.py out.json"""
import json, math, sys
I = json.load(open("inputs_E491.json")); src = open("../E486/run_E486.py", encoding="utf-8").read(); ns = {"__file__": "../E486/run_E486.py"}; exec(src[:src.index("def lit_by_room")], ns)
A, CP, C_air = ns["A"], ns["CP"], ns["C_air"]; r0 = I["radius_m"]; T0, TE = 20.0, 5.0
R6 = json.load(open("../E486/results_E486.json"))["rooms"]; W = {g: R6[g]["added_L"] + R6[g]["tray_low_L"] + I["tank_L"] for g in R6}
def soil(U_in, k, rc, L, n):
    """conductances between node centres per m2 of shell, and capacities; node 0 faces the insulation"""
    dx = L / n; a = lambda x: 1 + x / r0; m = [(i + .5) * dx for i in range(n)]
    cap = [rc * dx * a(x) for x in m]; g = [k / dx * a((i + 1) * dx) for i in range(n - 1)]
    g0 = 1 / ((1 / U_in if U_in else 0) + dx / 2 / k); gL = 2 * k / dx * a(L); return cap, g, g0, gL
def steady_R(U_in, k, L): return (1 / U_in if U_in else 0) + r0 / k * math.log(1 + L / r0)
def sim(litres, sink, U_in, k, rc, L, U_bare, bare, n=40, dt=30., thin=None, slip=0., tmax=4000):
    """hours from 20 to 5 degC; soil part (1-bare-slip), bare part, slipped part with the thin insulation alone. Implicit soil, exact order-1 room."""
    C = litres * CP + C_air; s = 1 - bare - slip; Ub = U_bare * bare + (thin or 0) * slip
    if s <= 0: cap = None
    else:
        cap, g, g0, gL = soil(U_in, k, rc, L, n); T = []; q = (T0 - sink)
        a = [g0] + g + [gL]; Rt = sum(1 / x for x in a); acc = 0
        for x in a[:-1]: acc += 1 / x; T.append(T0 - q * acc / Rt)
    Tr = T0; t = 0.
    while t < tmax * 3600:
        if s > 0:   # one implicit solve for room and soil together (Thomas algorithm)
            N = n + 1; lo = [0.] * N; di = [0.] * N; up = [0.] * N; rh = [0.] * N
            di[0] = C / dt + A * s * g0 + A * Ub; up[0] = -A * s * g0; rh[0] = C / dt * Tr + A * Ub * sink
            for i in range(n):
                gl = g0 if i == 0 else g[i - 1]; gr = gL if i == n - 1 else g[i]
                lo[i + 1] = -gl; di[i + 1] = cap[i] / dt + gl + gr; rh[i + 1] = cap[i] / dt * T[i] + (gL * sink if i == n - 1 else 0)
                if i < n - 1: up[i + 1] = -gr
            for i in range(1, N): w = lo[i] / di[i - 1]; di[i] -= w * up[i - 1]; rh[i] -= w * rh[i - 1]
            x = [0.] * N; x[-1] = rh[-1] / di[-1]
            for i in range(N - 2, -1, -1): x[i] = (rh[i] - up[i] * x[i + 1]) / di[i]
            Tn, T = x[0], x[1:]
        else: Tn = (C / dt * Tr + A * Ub * sink) / (C / dt + A * Ub)
        if Tn <= TE: return (t + dt * (Tr - TE) / (Tr - Tn)) / 3600
        Tr = Tn; t += dt
    return float("inf")
def steady_W(T, sink, U_in, k, L, U_bare, bare): return A * (T - sink) * ((1 - bare) / steady_R(U_in, k, L) + bare * U_bare)
Ma, Mo, RU = I["mars"], I["moon"], I["rules"]; U = lambda mm: Ma["k_ins"] / (mm / 1000) if mm else None; Ub = U(I["bare_mm"]); Um = Mo["flux_W_m2"] / (20 - Mo["sink_C"])
wl = min(W, key=W.get); out = {"water_L": W, "coldest_room": wl, "shell_m2": round(A, 1), "mars": {}, "moon": {}}
# ---- controls
h_m = ns["mars"](W[wl]); h_o = ns["moon"](W[wl]); s_m = sim(W[wl], Ma["sink_C"], None, 1, 1, 1, Ub, 1.0); s_o = sim(W[wl], Mo["sink_C"], None, 1, 1, 1, Um, 1.0)
C1 = abs(s_m / h_m - 1) < .01 and abs(s_o / h_o - 1) < .01
def steady_num(U_in, k, L, n=40): cap, g, g0, gL = soil(U_in, k, 1, L, n); return 1 / sum(1 / x for x in [g0] + g + [gL])
C2 = all(abs(steady_num(U(mm), k, L) * steady_R(U(mm), k, L) - 1) < .005 for mm in (0, 20, 50) for k in (.039, .085, .013) for L in (.4, .5))
base_W = steady_W(10, Ma["sink_C"], None, 1, 1, Ub, 1.0); out["steady_heat_50mm_no_soil_kW"] = round(base_W / 1000, 2)
for c in ("mid", "pess"):
    k, rc, L, b = Ma["soil_k"][c], Ma["soil_rc"][c], I["soil_m"][c], I["bare"][c]; o = out["mars"][c] = {}
    for mm in I["aerogel_mm"]:
        q = steady_W(20, Ma["sink_C"], U(mm), k, L, Ub, 0.0) / A
        o[f"{mm}mm"] = dict(hold_h=round(sim(W[wl], Ma["sink_C"], U(mm), k, rc, L, Ub, b), 1), steady_heat_kW=round(steady_W(10, Ma["sink_C"], U(mm), k, L, Ub, b) / 1000, 2),
            soil_face_C=round(20 - q * (1 / U(mm) if mm else 0), 1), aerogel_t=[round(d * mm / 1000 * a / 1000, 1) for d, a in zip(I["aerogel_kg_m3"], (1837, 3069))])
    k, rc = Mo["soil_k"][c], Mo["soil_rc"][c]
    out["moon"][c] = dict(blanket_flat_h=round(sim(W[wl], Mo["sink_C"], None, k, rc, L, Um, b), 1), blanket_kept_h=round(sim(W[wl], Mo["sink_C"], Um, k, rc, L, Um, b), 1), steady_heat_flat_kW=round(steady_W(10, Mo["sink_C"], None, k, L, Um, b) / 1000, 2), no_soil_h=round(h_o, 1))
P = out["mars"]["pess"]; k, rc, L, b = Ma["soil_k"]["pess"], Ma["soil_rc"]["pess"], I["soil_m"]["pess"], I["bare"]["pess"]
out["mars"]["no_soil_50mm_h"] = round(h_m, 2)
C3 = all(abs(sim(W[wl], sk, u, kk, rr, L, ub, b, 80, 15.) / sim(W[wl], sk, u, kk, rr, L, ub, b) - 1) < .01 for sk, u, kk, rr, ub in ((Ma["sink_C"], U(20), k, rc, Ub), (Ma["sink_C"], None, k, rc, Ub), (Mo["sink_C"], None, Mo["soil_k"]["pess"], Mo["soil_rc"]["pess"], Um)))
R1 = P["50mm"]["hold_h"] >= RU["hold_repair_h"]; ok = [mm for mm in I["aerogel_mm"] if P[f"{mm}mm"]["hold_h"] >= RU["hold_repair_h"] and P[f"{mm}mm"]["steady_heat_kW"] <= base_W / 1000]
pick = min(ok) if ok else None; d_h = sim(W[wl], Ma["sink_C"], None, I["decoy_k"], rc, L, Ub, b); d_W = steady_W(10, Ma["sink_C"], None, I["decoy_k"], L, Ub, b) / 1000
decoy = (d_h < RU["hold_repair_h"] or d_W > base_W / 1000) and d_h < P["0mm"]["hold_h"]
slip = {}
for mm in I["aerogel_mm"]:
    if mm: slip[f"{mm}mm"] = round(sim(W[wl], Ma["sink_C"], U(mm), k, rc, L, Ub, b, thin=U(mm), slip=RU["slip_share"]), 1)
out.update(controls=dict(C1=C1, C2=C2, C3=C3, decoy_caught=decoy, decoy=[round(d_h, 1), round(d_W, 1)], all_pass=C1 and C2 and C3 and decoy), R1_PASS=R1, R2_thinnest_mm=pick, slip_h=slip, R4_PASS=(slip.get(f"{pick}mm") or 0) >= RU["slip_h"] if pick else None,
           R3_PASS=out["moon"]["pess"]["blanket_flat_h"] >= RU["moon_h"])
json.dump(out, open(sys.argv[1], "w"), indent=1); print(json.dumps(out, indent=1))
