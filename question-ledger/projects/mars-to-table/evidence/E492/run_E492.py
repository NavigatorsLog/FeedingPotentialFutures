"""E-492: the Moon's blanket under soil. Usage: python3 run_E492.py out.json"""
import json, math, sys, os
H = os.path.dirname(os.path.abspath(__file__)); I = json.load(open("inputs_E492.json")); os.chdir(os.path.join(H, "../E491"))
src = open("run_E491.py", encoding="utf-8").read(); E = {}; exec(src[:src.index("def steady_W")], E); J = E["I"]; Mo = J["moon"]; os.chdir(H)
A, CP, C_air, r0, W = E["A"], E["CP"], E["C_air"], E["r0"], E["W"]; wl = min(W, key=W.get); SK = Mo["sink_C"]; dT = 20 - SK
M = I["mli"]; (p1, q1), (p2, q2) = M["pts"]; m_lo = math.log((q2 - M["q0_test"]) / (q1 - M["q0_test"])) / math.log(p2 / p1)
def solid10(P, m_hi): s2 = q2 - M["q0_test"]; return s2 * (P / p2) ** (m_lo if P <= p2 else m_hi)
def U_mli(P, m_hi): return (Mo["flux_W_m2"] + (solid10(P, m_hi) * M["N_test"] / M["N"] if P > 0 else 0)) / dT
def simP(litres, parts, n=30, dt=60., tmax=4000):
    """room + several shell parts in parallel; each part (share, U_inside, k, rc, L, U_outside per m2 of shell); L=0 means insulation alone"""
    C = litres * CP + C_air; Tr = 20.; t = 0.; P = []
    for sh, Ui, k, rc, L, Uo in parts:
        if L == 0: P.append([sh, None, Ui]); continue
        cap, g, g0, gL = E["soil"](Ui, k, rc, L, n)
        if Uo: gL = 1 / (1 / gL + 1 / (Uo * (1 + L / r0)))
        a = [g0] + g + [gL]; Rt = sum(1 / x for x in a); acc = 0; T = []
        for x in a[:-1]: acc += 1 / x; T.append(20 - dT * acc / Rt)
        P.append([sh, (cap, g, g0, gL), T])
    while t < tmax * 3600:
        num, den = C / dt * Tr, C / dt; back = []
        for q in P:
            if q[1] is None: num += A * q[0] * q[2] * SK; den += A * q[0] * q[2]; continue
            cap, g, g0, gL = q[1]; T = q[2]; al = [0.] * n; be = [0.] * n   # T_i = al_i*T_{i-1} + be_i, from the outside in (T_-1 = room)
            for i in range(n - 1, -1, -1):
                gl = g0 if i == 0 else g[i - 1]; gr = gL if i == n - 1 else g[i]
                d = cap[i] / dt + gl + gr - (gr * al[i + 1] if i < n - 1 else 0); r = cap[i] / dt * T[i] + (gr * SK if i == n - 1 else gr * be[i + 1]); al[i] = gl / d; be[i] = r / d
            num += A * q[0] * g0 * be[0]; den += A * q[0] * g0 * (1 - al[0]); back.append((q, al, be))
        Tn = num / den
        for q, al, be in back:
            x = Tn
            for i in range(n): x = al[i] * x + be[i]; q[2][i] = x
        if Tn <= 5: return (t + dt * (Tr - 5) / (Tr - Tn)) / 3600
        Tr = Tn; t += dt
    return float("inf")
gS = I["rho"] * I["g"]; crown = gS * I["crown_m"]; side = I["side_K"] * gS * I["side_h_m"] / 2
under = (I["room_t"] * 1000 + W[wl] + I["rho"] * I["crown_m"] * I["width_m"] * I["length_m"]) * I["g"] / (I["strip_m"] * I["length_m"])
S = I["share"]; po = I["post"]; out = dict(loads_Pa=dict(crown=round(crown), side=round(side), under=round(under)), m_measured=round(m_lo, 2), options={})
U0 = U_mli(0, .5); post = lambda P: P / (po["MPa"] * 1e6) * po["k"] / po["h_m"]
for c, mh in (("mid", m_lo), ("pess", M["m_high"])):
    k, rc, L, b = Mo["soil_k"][c], Mo["soil_rc"][c], J["soil_m"][c], J["bare"][c]; f = 1 - b; bare = (b, U0, 0, 0, 0, None); o = out["options"][c] = {}
    u = {x: round(U_mli(P, mh) * dT, 2) for x, P in (("crown", crown), ("side", side), ("under", under))}; o["blanket_flux_under_load_W_m2"] = u
    pt = lambda x, Ui, Uo=None, LL=L: (f * S[x], Ui, k, rc, LL, Uo)
    o["A_bags_on_blanket_h"] = simP(W[wl], [bare] + [pt(x, U_mli(P, mh)) for x, P in (("crown", crown), ("side", side), ("under", under))])
    o["B_blanket_outside_h"] = simP(W[wl], [bare, pt("crown", None, U0), pt("side", None, U0), pt("under", None)])
    o["C_deck_on_posts_h"] = simP(W[wl], [bare, pt("crown", U0 + post(crown)), pt("side", U0 + post(side)), pt("under", U0 + post(under))])
    o["decoy_unloaded_h"] = simP(W[wl], [bare] + [pt(x, U0) for x in S])
    LL = None
    for cm in range(20, 1001, 10):
        if simP(W[wl], [bare] + [pt(x, None, None, cm / 100) for x in S]) >= 100: LL = cm / 100; break
    o["D_soil_alone_needs_m"] = LL
    for q in list(o):
        if q.endswith("_h"): o[q] = round(o[q], 1)
h0 = simP(W[wl], [(1., U0, 0, 0, 0, None)]); law = [M["q0_test"] + solid10(p, .5) for p in (p1, p2)]
C = dict(no_soil_h=round(h0, 1), C1=abs(h0 / E["ns"]["moon"](W[wl]) - 1) < .01, C2=abs(law[0] / q1 - 1) < .02 and abs(law[1] / q2 - 1) < .02, matches_E491=round(simP(W[wl], [(.15, U0, 0, 0, 0, None), (.85, None, .030, 9e5, .4, None)]), 1), decoy=all(out["options"][c]["decoy_unloaded_h"] > out["options"][c]["A_bags_on_blanket_h"] for c in ("mid", "pess")))
C["all_pass"] = C["C1"] and C["C2"] and C["decoy"]; p = out["options"]["pess"]; out["controls"] = C; out["PASS"] = {x: p[y] >= 100 for x, y in (("A", "A_bags_on_blanket_h"), ("B", "B_blanket_outside_h"), ("C", "C_deck_on_posts_h"))}
out["deck_t_low_high"] = [round(d * A * 4 * (S["crown"] + S["side"]) / 1000, 1) for d in I["deck_kg_m2"]]
json.dump(out, open(sys.argv[1], "w"), indent=1); print(json.dumps(out, indent=1))
