"""E-498: a ring (or arch) one metre wide under bagged soil. Corotational 2-D frame. Usage: python3 run_E498.py out.json"""
import json, math, sys, numpy as np
RHO, G = 1500., dict(Moon=1.62, Mars=3.71); T = .5; R = 3.85; FS = 2.; PIN = 56500.; E_LI, FY_LI = 76e9, 503e6; E_AL, FY_AL, D_AL = 68.9e9, 276e6, 2700.
def tring(t_skin, depth=.10, tw=.008, bf=.06, tf=.016):
    b = min(1., 1.56 * math.sqrt(R * t_skin)); P = [(b * t_skin, t_skin / 2, b * t_skin ** 3 / 12), (tw * (depth - tf), t_skin + (depth - tf) / 2, tw * (depth - tf) ** 3 / 12), (bf * tf, t_skin + depth - tf / 2, bf * tf ** 3 / 12)]
    A = sum(p[0] for p in P); y = sum(p[0] * p[1] for p in P) / A; I = sum(p[2] + p[0] * (p[1] - y) ** 2 for p in P); return dict(EA=E_LI * A, EI=E_LI * I, Z=I / max(y, t_skin + depth - y), A=A, fy=FY_LI, E=E_LI, kg_m=A * 2700)
def corr(t, h, E=E_AL, fy=FY_AL):
    A = 1.25 * t; I = 1.25 * t * h * h / 8; return dict(EA=E * A, EI=E * I, Z=I / (h / 2 + t / 2), A=A, fy=fy, E=E, kg_m2=A * D_AL * 1.15)
def ringmesh(n=120, r=R): a = -math.pi / 2 + 2 * math.pi * np.arange(n) / n; return np.c_[r * np.cos(a), r * np.sin(a)], [(i, (i + 1) % n) for i in range(n)]
def archmesh(r, leg, n=96):
    m = max(4, int(round(leg / (math.pi * r / n)))); L = [(r, -leg + leg * i / m) for i in range(m)]; C = [(r * math.cos(math.pi * i / n), r * math.sin(math.pi * i / n)) for i in range(n + 1)]; Q = [(-r, -leg * i / m) for i in range(1, m + 1)]; X = np.array(L + C + Q); return X, [(i, i + 1) for i in range(len(X) - 1)]
def soil(X0, el, w0, case, room=0.):
    """dead loads (N per m strip) at nodes, loads as in amendment A2; room = weight of the room per metre, at the floor's two edges"""
    F = np.zeros((len(X0), 2)); W = w0 * T
    for i, j in el:
        a, b = X0[i], X0[j]; m = (a + b) / 2; s = float(np.linalg.norm(b - a)); rr = math.hypot(*m); nx, ny = m / rr; side = 1 if m[0] > 0 else -1
        if m[1] <= 0: continue
        if case == "S" or (case == "C" and ny >= math.cos(math.pi / 4)) or (case == "D" and side > 0): F[[i, j], 1] -= W * s / 2
        if case == "L": F[[i, j], 0] -= W * ny * nx * s / 2; F[[i, j], 1] -= W * ny * ny * s / 2
    if case == "D": k = int(np.argmin(np.abs(X0[:, 1]) + (X0[:, 0] < 0) * 99)); F[k, 0] -= .1 * W * R
    if room:
        for sd in (1, -1): k = int(np.argmin(np.hypot(X0[:, 0] - sd * 3.63, X0[:, 1] + 1.275))); F[k, 1] -= room / 2
    return F
def solve(X0, el, S, F, p=0., bed=None, pins=(), hold=0., steps=20, clamp=None):
    """returns (ok, max stress, max shift). p = air pressure inside (follows the shape). bed = stiffness N/m per node for nodes that rest on the bed (push only). hold = N/m per node, sides, push only."""
    n = len(X0); U = np.zeros(3 * n); L0 = np.array([np.linalg.norm(X0[j] - X0[i]) for i, j in el]); A0 = np.array([math.atan2(*(X0[j] - X0[i])[::-1]) for i, j in el]); out = None
    fixed = [d for k in pins for d in (3 * k, 3 * k + 1)] + ([3 * clamp + 2] if clamp is not None else [])
    bedn = [k for k in range(n) if bed and X0[k, 1] < 0 and abs(X0[k, 0]) <= 1.5]; anchor = None
    if bed: anchor = 3 * bedn[int(np.argmin(np.abs(X0[bedn, 0])))]
    for s in range(1, steps + 1):
        lam = s / steps
        for it in range(60):
            Ktr = np.zeros((3 * n, 3 * n)); Fi = np.zeros(3 * n); Fe = np.zeros(3 * n); Fe[0::3] = lam * F[:, 0]; Fe[1::3] = lam * F[:, 1]; X = X0 + np.c_[U[0::3], U[1::3]]; sm = 0.
            for e, (i, j) in enumerate(el):
                d = X[j] - X[i]; l = math.hypot(*d); a = math.atan2(d[1], d[0]); da = (a - A0[e] + math.pi) % (2 * math.pi) - math.pi; t1, t2 = U[3 * i + 2] - da, U[3 * j + 2] - da
                t1 = (t1 + math.pi) % (2 * math.pi) - math.pi; t2 = (t2 + math.pi) % (2 * math.pi) - math.pi
                N = S["EA"] * (l - L0[e]) / L0[e]; M1 = S["EI"] / L0[e] * (4 * t1 + 2 * t2); M2 = S["EI"] / L0[e] * (2 * t1 + 4 * t2); c, sn = math.cos(a), math.sin(a)
                B = np.array([[-c, -sn, 0, c, sn, 0], [-sn / l, c / l, 1, sn / l, -c / l, 0], [-sn / l, c / l, 0, sn / l, -c / l, 1]]); q = np.array([N, M1, M2]); D = np.array([[S["EA"] / L0[e], 0, 0], [0, 4 * S["EI"] / L0[e], 2 * S["EI"] / L0[e]], [0, 2 * S["EI"] / L0[e], 4 * S["EI"] / L0[e]]])
                r = np.array([-c, -sn, 0, c, sn, 0]); z = np.array([sn, -c, 0, -sn, c, 0]); Kg = N / l * np.outer(z, z) + (M1 + M2) / l ** 2 * (np.outer(r, z) + np.outer(z, r)); ix = [3 * i, 3 * i + 1, 3 * i + 2, 3 * j, 3 * j + 1, 3 * j + 2]
                Fi[ix] += B.T @ q; Ktr[np.ix_(ix, ix)] += B.T @ D @ B + Kg; sm = max(sm, abs(N) / S["A"] + max(abs(M1), abs(M2)) / S["Z"])
                if p:   # pressure on the inside of a counter-clockwise ring pushes to the right of travel; grows with load step only once
                    f = p * np.array([d[1], -d[0]]) / 2 * (1 if p > 0 else lam); Fe[[3 * i, 3 * j]] += f[0]; Fe[[3 * i + 1, 3 * j + 1]] += f[1]; pp = p / 2 * (1 if p > 0 else lam)
                    for k in (i, j): Ktr[3 * k, 3 * j + 1] -= pp; Ktr[3 * k, 3 * i + 1] += pp; Ktr[3 * k + 1, 3 * j] += pp; Ktr[3 * k + 1, 3 * i] -= pp
            for k in bedn:
                y = U[3 * k + 1]
                if y < 0: Fi[3 * k + 1] += bed * y; Ktr[3 * k + 1, 3 * k + 1] += bed
                else: Ktr[3 * k + 1, 3 * k + 1] += bed * 1e-6
            if hold:
                for k in range(n):
                    o = U[3 * k] * (1 if X0[k, 0] > 0 else -1)
                    if o > 0: Fi[3 * k] += hold * U[3 * k]; Ktr[3 * k, 3 * k] += hold
            Rr = Fe - Fi; fr = [d for d in range(3 * n) if d not in fixed and d != anchor]; Kf = Ktr[np.ix_(fr, fr)]
            try: du = np.linalg.solve(Kf, Rr[fr])
            except np.linalg.LinAlgError: return dict(ok=False, at=lam, why="no stiffness left")
            m = np.abs(du).max(); du *= min(1., .15 / m) if m else 1.; U[fr] += du
            if m < 1e-8: break
        else: return dict(ok=False, at=lam, why="no resting shape")
        if np.hypot(U[0::3], U[1::3]).max() > .2 * R: return dict(ok=False, at=lam, why="folds")
        if np.linalg.eigvalsh((Kf + Kf.T) / 2)[0] <= 0: return dict(ok=False, at=lam, why="buckles")
    return dict(ok=True, MPa=sm / 1e6, shift_mm=1000 * float(np.hypot(U[0::3], U[1::3]).max()), U=U)
def judge(r, S): r.pop("U", None); r["PASS"] = bool(r["ok"] and r["MPa"] * 1e6 <= S["fy"]); return {k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items()}
ROOM = 20000 / 17.52
def ring_case(S, site, case, p): X, el = ringmesh(); return judge(solve(X, el, S, FS * soil(X, el, RHO * G[site], case, ROOM * G[site]), p, bed=2e6), S)
def arch_case(S, site, case, r, leg=R): X, el = archmesh(r, leg); return judge(solve(X, el, S, FS * soil(X, el, RHO * G[site], case), 0., pins=(0, len(X) - 1)), S)
if __name__ == "__main__":
    res = dict(controls={}); S6, S45 = tring(.006), tring(.0045)
    # V2: point loads (top and bottom), pinned rigid motion by a stiff bed at the bottom node only
    X, el = ringmesh(); n = len(X); P = 10.; F = np.zeros((n, 2)); F[n // 2, 1] = -P; F[0, 1] = P; u = solve(X, el, S6, F, pins=(0,), steps=1, clamp=0); d = -u["U"][3 * (n // 2) + 1]; res["controls"]["V2_bend"] = d / (.1488 * P * R ** 3 / S6["EI"])
    U = u["U"]; # moment under the load from the stress less the axial part
    res["controls"]["V2_moment"] = u["MPa"] * 1e6 * S6["Z"] / (.3183 * P * R)
    # V1: even squeeze, follows the shape, with a tiny dent
    pc = 3 * S6["EI"] / R ** 3; lo, hi = .5, 1.5; Fd = np.zeros((n, 2)); Fd[0, 1], Fd[n // 2, 1] = pc * 1e-3, -pc * 1e-3
    for _ in range(9):
        m = (lo + hi) / 2; r = solve(X, el, S6, Fd, p=-m * pc, pins=(0,), steps=8, clamp=0); lo, hi = (m, hi) if r["ok"] else (lo, m)
    res["controls"]["V1_ratio"] = (lo + hi) / 2; weak = dict(S6); weak["EI"] /= 10; weak["EA"] /= 10; res["controls"]["decoy_fails"] = not ring_case(weak, "Mars", "S", 0.)["PASS"]
    c = res["controls"]; c["all_pass"] = abs(c["V1_ratio"] - 1) <= .05 and abs(c["V2_bend"] - 1) <= .01 and abs(c["V2_moment"] - 1) <= .01 and c["decoy_fails"]; print(c)
    res["section"] = {k: {a: (b if a != "Z" else b) for a, b in s.items()} for k, s in dict(skin6=S6, skin4_5=S45).items()}; res["ring"] = {}
    for site in G:
        for tn, S in (("4.5 mm", S45), ("6.0 mm", S6)):
            for case in "SLCD":
                for pn, p in (("no air", 0.), ("56.5 kPa", PIN)): r = ring_case(S, site, case, p); res["ring"][f"{site} | {tn} | {case} | {pn}"] = r; print(site, tn, case, pn, r)
    res["arch"] = {}
    for site in G:
        ok = []
        for h in (.055, .075, .1):
            for t in (.0008, .001, .0012, .0015, .002, .0025, .003):
                S = corr(t, h); q = {c: arch_case(S, site, c, R + .20 + h / 2) for c in "SLCD"}
                if all(v["PASS"] for v in q.values()): ok.append(dict(wave_mm=h * 1000, sheet_mm=t * 1000, kg_m2=round(S["kg_m2"], 2), cases=q)); break
        res["arch"][site] = ok; [print(site, "arch", o) for o in ok]
    json.dump(res, open(sys.argv[1], "w"), indent=1)
