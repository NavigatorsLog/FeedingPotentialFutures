"""E-499: a closed, ring-stiffened drum under bagged soil. Usage: python3 run_E499.py out.json"""
import json, math, sys, numpy as np
RHO, G, T, R = 1500., dict(Moon=1.62, Mars=3.71), .5, 3.85; E, NU = 76e9, .33; WELD = .6 * 538e6; L0 = 13.67 + 2 * 1.925 / 3; ROOM = 20000 / 17.52; BED = 3.
def tring(t, depth=.10, tw=.008, bf=.06, tf=.016, k=1.):
    t, tw, tf = t * k, tw * k, tf * k; b = min(1., 1.56 * math.sqrt(R * t)); P = [(b * t, t / 2, b * t ** 3 / 12), (tw * (depth - tf), t + (depth - tf) / 2, tw * (depth - tf) ** 3 / 12), (bf * tf, t + depth - tf / 2, bf * tf ** 3 / 12)]
    A = sum(p[0] for p in P); y = sum(p[0] * p[1] for p in P) / A; I = sum(p[2] + p[0] * (p[1] - y) ** 2 for p in P); return dict(t=t, EI=E * I, Aring=P[1][0] + P[2][0], c=max(y, t + depth - y), I=I)
def Kmn(S, n, lam, rings=True):
    """energy matrix for u=U cos(lx)cos(nθ), v=V sin sin, w=W sin cos (w outward), per unit area/4"""
    t = S["t"]; C = E * t / (1 - NU ** 2); Gt = E * t / 2 / (1 + NU); D = E * t ** 3 / 12 / (1 - NU ** 2); Dr = S["EI"] if rings else 0.; Ar = E * S["Aring"] if rings else 0.
    ex = np.array([-lam, 0, 0.]); et = np.array([0, n / R, 1 / R]); ga = np.array([-n / R, lam, 0.]); kx = np.array([0, 0, lam ** 2]); kt = np.array([0, n / R ** 2 * 0, (n * n - 1) / R ** 2]); kxt = np.array([0, lam / R, n * lam / R])
    K = C * (np.outer(ex, ex) + np.outer(et, et) + NU * (np.outer(ex, et) + np.outer(et, ex))) + Gt * np.outer(ga, ga) + Ar * np.outer(et, et)
    K += D * (np.outer(kx, kx) + np.outer(kt, kt) + NU * (np.outer(kx, kt) + np.outer(kt, kx)) + 2 * (1 - NU) * np.outer(kxt, kxt)) + Dr * np.outer(kt, kt); return K, et, kt
def load(site, case, NT=2880):
    """radial (outward +) and hoop (counter-clockwise +) load per m2 round the shell; angle from the crown"""
    th = (np.arange(NT) + .5) * 2 * math.pi / NT - math.pi; W = RHO * G[site] * T; q = np.zeros(NT); s = np.zeros(NT); up = np.abs(th) < math.pi / 2; cap = np.abs(th) <= math.pi / 4; d = 2 * math.pi / NT
    if case in "SC": k = up if case == "S" else cap; q[k] -= W * np.cos(th[k]); s[k] += W * np.sin(th[k])          # straight down
    if case == "L": q[up] -= W * np.cos(th[up])
    f = ROOM * G[site] / 2; a = math.acos(-1.275 / R)
    for sd in (1, -1): k = np.argsort(np.abs(th - sd * a))[:8]; q[k] -= f * math.cos(a) / (8 * d * R); s[k] += f * np.sin(sd * a) / (8 * d * R)
    down = -np.sum((q * np.cos(th) - s * np.sin(th)) * d * R); bed = np.abs(np.abs(th) - math.pi) <= math.asin(BED / 2 / R); g = np.sum(bed * np.abs(np.cos(th)) * d * R)
    g = np.sum(bed) * d * R; p = down / g; q[bed] += p * np.cos(th[bed]); s[bed] -= p * np.sin(th[bed])          # straight up
    return th, d, q, s, down
def respond(S, site, case, L, fac=1., NN=40, MM=9):
    th, d, q, s, down = load(site, case); net = float(np.sum((q * np.cos(th) - s * np.sin(th)) * d * R)); w = np.zeros((3, len(th))); Nt = np.zeros_like(w); Kt = np.zeros_like(w)
    for n in list(range(0, NN + 1)):
        if n == 1: continue                                              # rigid shift, carried by the bed all along
        cn = (1 if n else .5) / math.pi; qn = cn * np.sum(q * np.cos(n * th)) * d; sn = cn * np.sum(s * np.sin(n * th)) * d
        for m in range(1, 2 * MM, 2):
            lam = m * math.pi / L; K, et, kt = Kmn(S, n, lam); am = 4 / (m * math.pi); X = np.linalg.lstsq(K, fac * am * np.array([0, sn, qn]), rcond=None)[0]
            for i, x in enumerate((.5, .3, .1)):
                sx = math.sin(m * math.pi * x); w[i] += X[2] * sx * np.cos(n * th); eps = et @ X; Nt[i] += eps * sx * np.cos(n * th); Kt[i] += (kt @ X) * sx * np.cos(n * th)
    sig = np.abs(E * Nt) + np.abs(E * Kt * S["c"]); return dict(shift_mm=round(1000 * float(np.abs(w).max()), 2), MPa=round(float(sig.max()) / 1e6, 1), net=net / max(down, 1e-9), w=w, sig=sig, th=th)
def pcr(S, L, rings=True):
    best = (9e99, 0)
    for n in range(2, 30):
        for m in (1, 2, 3):
            K, _, _ = Kmn(S, n, m * math.pi / L, rings); kw = K[2, 2] - K[2, :2] @ np.linalg.solve(K[:2, :2], K[:2, 2]); best = min(best, (kw * R / (n * n - 1), n))
    return best
if __name__ == "__main__":
    S6, S45 = tring(.006), tring(.0045); out = dict(controls={}); c = out["controls"]
    # V1 long shell, two opposite line loads P (N/m): compare with ring 0.1488 P R3/EI (shift under the load is half: 0.0744)
    P = 100.; L = 4000.; tot = 0.; ex = math.pi / 4 - 2 / math.pi
    for n in range(2, 200, 2):
        K, _, _ = Kmn(S6, n, math.pi / L); X = np.linalg.solve(K, np.array([0, 0, -P * 2 / (math.pi * R)])); tot += -X[2]
    c["V1"] = tot / ((math.pi / 8 - 1 / math.pi) * P * R ** 3 / S6["EI"])
    t = .006; D = 2 * R; WT = 2.42 * E * (t / D) ** 2.5 / ((1 - NU ** 2) ** .75 * (L0 / D - .45 * (t / D) ** .5)); c["V2"] = pcr(S6, L0, rings=False)[0] / WT
    a, b = respond(S45, "Mars", "S", L0, 1.), respond(S45, "Mars", "S", L0, 1., NN=80, MM=18); c["V3_net"] = a["net"]; c["V3_waves"] = [round(b[k] / a[k], 3) for k in ("shift_mm", "MPa")]
    thin = tring(.0045, k=.1); r = respond(thin, "Mars", "S", L0, 2.); c["decoy_fails"] = r["MPa"] * 1e6 > WELD or pcr(thin, L0)[0] < 4 * RHO * G["Mars"] * T
    c["all_pass"] = bool(abs(c["V1"] - 1) <= .02 and abs(c["V2"] - 1) <= .15 and abs(c["V3_net"]) < 1e-3 and all(abs(x - 1) <= .03 for x in c["V3_waves"]) and c["decoy_fails"]); print(c)
    out["beds"] = {}
    for BED in (3., 4., 5., 6.):
        cases = {}
        for ln, L in (("plain", L0), ("harsh", 2 * L0)):
            for tn, S in (("4.5 mm", S45), ("6.0 mm", S6)):
                pc, n = pcr(S, L)
                for site in G:
                    need = 4 * RHO * G[site] * T
                    for case in "SLC":
                        a, b = respond(S, site, case, L, 1., 80, 18), respond(S, site, case, L, 2., 80, 18); v = dict(shift_mm=a["shift_mm"], MPa_at_2x=b["MPa"], gives_way_kPa=round(float(pc) / 1000, 1), waves=n, need_kPa=round(need / 1000, 2)); v["R1"], v["R2"], v["R3"] = bool(b["MPa"] * 1e6 <= WELD), bool(pc >= need), bool(a["shift_mm"] <= 19.); v["PASS"] = v["R1"] and v["R2"] and v["R3"]; cases[f"{ln} | {tn} | {site} | {case}"] = v
        # R4 rolling about the edge of the bed: both sides filled to angle a0 from the widest line, one side ahead by an arc
        roll = {}
        for kg, nm in ((ROOM, "furnished room, 20 t"), (ROOM / 2, "bare room, 10 t [CL]")):
            lim = 0.
            for ahead in np.arange(.1, R * math.pi / 2, .1):
                worst = 9.
                for a0 in np.arange(0, math.pi / 2 - ahead / R + 1e-9, .05):
                    x = float((R * np.cos(np.linspace(a0, a0 + ahead / R, 50))).mean()); push = 1.5 * RHO * T * ahead * max(x - BED / 2, 0.); hold = (kg + RHO * T * a0 * R * 2) * BED / 2; worst = min(worst, hold / push if push > 0 else 9.)
                if worst < 1.: break
                lim = round(float(ahead), 1)
            roll[nm] = lim
        p, h = [v for k, v in cases.items() if k[0] == "p"], [v for k, v in cases.items() if k[0] == "h"]; f = lambda V, st, k: max(v[k] for q, v in cases.items() if q.startswith(V) and st in q)
        out["beds"][f"{BED:.0f} m"] = dict(plain=all(v["PASS"] for v in p), harsh=all(v["PASS"] for v in h), one_side_ahead_max_m=roll, cases=cases)
        print(BED, {f"{V} {st}": (f(V, st, "shift_mm"), f(V, st, "MPa_at_2x")) for V in ("plain", "harsh") for st in G}, out["beds"][f"{BED:.0f} m"]["plain"], out["beds"][f"{BED:.0f} m"]["harsh"], roll)
    out["pick"] = next((k for k, v in out["beds"].items() if v["plain"]), None)
    json.dump(out, open(sys.argv[1], "w"), indent=1, default=float); print(out["pick"])
