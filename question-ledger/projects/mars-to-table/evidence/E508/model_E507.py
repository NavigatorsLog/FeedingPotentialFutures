"""E-507 model, E-506's with a liner resistance added (Rl): one unpowered growth room as eight lumps with soil outside. Imported by run_E506.py.
AI safety gate not yet passed; human review required (DR-25)."""
import json, math, os, sys, io, contextlib
import numpy as np
EV = os.environ.get("M2T_EVIDENCE", "/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/evidence"); HERE = os.getcwd()
os.chdir(EV + "/E501"); _s = open("run_E501.py", encoding="utf-8").read(); Q = {"__file__": os.path.abspath("run_E501.py")}
with contextlib.redirect_stdout(io.StringIO()): exec(_s[:_s.index("def judge(")], Q)
os.chdir(EV + "/E486"); _t = open("run_E486.py", encoding="utf-8").read(); Z6 = {"__file__": os.path.abspath("run_E486.py")}; exec(_t[:_t.index("def lit_by_room")], Z6)
os.chdir(HERE)
R6 = json.load(open(EV + "/E486/results_E486.json"))["rooms"]; J = json.load(open(EV + "/E491/inputs_E491.json"))
CP, AIR_CP, KPA = 4180., 1000., 56.5; SB = 5.670e-8; RG = 8.314 / .02936
A = Q["A"]; R0 = 3.85; FL = 1.27                                       # floor sits 1.27 m below the room's axis (D-400: 4.97 m to a liner of 3.70 m)
TH = math.degrees(math.acos(FL / R0)); BELOW = TH / 180                 # share of the shell below the floor
VOL = Z6["Z"]["vol"]; RHO = Z6["rho"]
G = dict(mars=3.71, moon=1.62)
PN, PA, PB, PT = 91, .56, .86, .10; AP = PN * (PA - .006) * (PB - .006); PE = PN * 2 * (PA + PB) * PT; LP = PA * PB / (2 * (PA + PB))
AF = 6.94 * 13.67; LF = AF / (2 * (6.94 + 13.67)); ATR = 256 * .46 * 2.; LT = .19; AEN = 150.
def film(dT, L, g, how):
    """W/m2K for still gas; how: 'open' (warm below or cold above), 'shut' (the stable way round), 'wall'"""
    dT = max(abs(dT), .05); T = 285.; rho = KPA * 1e3 / (RG * T); mu, k, Pr = 1.79e-5, .0255, .72; Ra = g / T * dT * L ** 3 * (rho / mu) ** 2 * Pr
    Nu = {"open": max(.54 * Ra ** .25, .15 * Ra ** (1 / 3)), "shut": .27 * Ra ** .25, "wall": max(.59 * Ra ** .25, .10 * Ra ** (1 / 3))}[how]; return max(Nu, 1.) * k / L
def hr(a1, e1, a2, e2): return 4 * SB * 285. ** 3 * a1 / (1 / e1 + a1 / a2 * (1 / e2 - 1))
def split(world, soil=True, corner="pess", room="G1", aero=50):
    """the shell's parts above and below the floor, as E-491/E-496 (Mars) and E-501 (Moon) have them"""
    b = J["bare"][corner]; f = 1 - b; L = J["soil_m"][corner]; up, dn = [], []
    if world == "mars":
        U = J["mars"]["k_ins"] / (aero / 1000); k, rc = J["mars"]["soil_k"][corner], J["mars"]["soil_rc"][corner]
        for q, s_ in ((up, 1 - BELOW), (dn, BELOW)): q.append((b * s_, U, 0, 0, 0)); q.append((f * s_, U, k, rc, L) if soil else (f * s_, U, 0, 0, 0))
        return up, dn
    k, rc = J["moon"]["soil_k"][corner], J["moon"]["soil_rc"][corner]; S, P = Q["zones"](Q["W"][room]); U0 = Q["U0"]; bed = math.degrees(math.asin(3. / R0)); lo = (TH - bed) / (90 - bed)
    up.append((b * (1 - BELOW), U0, 0, 0, 0)); dn.append((b * BELOW, U0, 0, 0, 0))
    for x in S:
        U = U0 + (Q["post"](2 * P[x], 5, .15, .66) if x in Q["TOP"] else Q["post"](P[x], 5, .15, .66) if x == "bed" else 0.); z = (k, rc, L) if soil else (0, 0, 0)
        for q, w in ((up, 1. if x in Q["TOP"] else 0. if x == "bed" else 1 - lo), (dn, 0. if x in Q["TOP"] else 1. if x == "bed" else lo)):
            if w: q.append((f * S[x] * w, U) + z)
    return up, dn
class Soil:
    def __init__(s, Uin, k, rc, L, sink, dt, n=40):
        dx = L / n; a = lambda x: 1 + x / R0; m = [(i + .5) * dx for i in range(n)]; cap = np.array([rc * dx * a(x) for x in m]); g = [k / dx * a((i + 1) * dx) for i in range(n - 1)]
        s.g0 = 1 / (1 / Uin + dx / 2 / k); gL = 2 * k / dx * a(L); K = np.zeros((n, n))
        for i in range(n):
            gl = s.g0 if i == 0 else g[i - 1]; gr = gL if i == n - 1 else g[i]; K[i, i] = cap[i] / dt + gl + gr
            if i: K[i, i - 1] = -g[i - 1]
            if i < n - 1: K[i, i + 1] = -g[i]
        s.M = np.linalg.inv(K); s.c = cap / dt; s.end = np.zeros(n); s.end[-1] = gL * sink; al = np.array([s.g0] + g + [gL]); s.T = 20 - (20 - sink) * np.cumsum(1 / al)[:-1] / np.sum(1 / al)
    def pre(s): s.b = s.M @ (s.c * s.T + s.end); return s.g0 * (1 - s.g0 * s.M[0, 0]), s.g0 * s.b[0]      # heat out per m2 = first * T - second
    def step(s, x): s.T = s.b + s.M[:, 0] * s.g0 * x
def hold(world, up, down, room, eps, strong=1., metal=True, tank=256., loop=0., H=1.5, fan=0., water=None, dt=60., sink=None, tmax=400, trace=None, Rl=0.):
    """up, down: lists of (share of the shell, U inside, k, rc, L) for the parts above and below the floor. Returns hours to 5 degC and to 0 for the gas among the crops, and the heat check."""
    g = G[world]; sink = sink if sink is not None else (-170. if world == "moon" else -100.); el, ef, ep = eps; w = R6[room]["added_L"] if water is None else water
    rho = RHO; Vu = 168.; Va = VOL - Vu; n = 8; W, N, GU, F, LL, GA, I, LU = range(8); mt = 8600. * 900 if metal else 0
    C = np.array([w * CP, tank * CP, rho * Vu * AIR_CP, (9.3 * AF * 900 if metal else 1.), mt * BELOW + 1, rho * Va * AIR_CP, R6[room]["tray_low_L"] * CP + (730 * 900 if metal else 0) + 1, mt * (1 - BELOW) + 1]); T = np.full(n, 20.); t = 0.; out = {}; lost = 0.
    S = []
    for node, parts in ((LU, up), (LL, down)):
        for sh, U, k, rc, L in parts: S.append((node, sh * A, U, None if L == 0 else Soil(U, k, rc, L, sink, dt)))
    aLL, aLU = A * BELOW * .92, A * (1 - BELOW) * .92                    # liner is a little smaller than the shell
    Ri = PT / 2 / (3 * .58); rad = [(W, F, hr(AP, ep, AF, ef)), (W, LL, hr(AP, ep, aLL, el)), (F, LL, hr(AF - AP, ef, aLL, el)), (F, I, hr(AF / 2, .85, AEN, .85)), (F, LU, hr(AF / 2, .85, aLU, el)), (I, LU, hr(AEN, .85, aLU, el)), (N, LL, hr(2.5, ep, aLL, el))]
    while t < tmax * 3600:
        K = np.diag(C / dt); b = C / dt * T
        def link(i, j, c): K[i, i] += c; K[j, j] += c; K[i, j] -= c; K[j, i] -= c
        hwu, hwd, he = film(T[W] - T[GU], LP, g, "open"), film(T[W] - T[GU], LP, g, "shut"), film(T[W] - T[GU], PT, g, "wall")
        cw = AP / (1 / hwu + Ri) + AP / (1 / hwd + Ri) + PE / (1 / he + Ri); link(W, GU, cw * strong)
        lin = {LL: Rl / aLL, LU: Rl / aLU}
        for i, j, c in rad: link(i, j, 1 / (1 / c + (Ri / AP if i == W else 0.) + lin.get(j, 0.)) * strong)
        link(N, GU, 2.5 * film(T[N] - T[GU], .3, g, "wall") * strong); link(F, GU, AF * film(T[F] - T[GU], LF, g, "open" if T[GU] > T[F] else "shut") * strong); link(LL, GU, 1 / (1 / (aLL * film(T[LL] - T[GU], 1., g, "wall")) + lin[LL]) * strong)
        link(F, GA, AF * film(T[F] - T[GA], LF, g, "open" if T[F] > T[GA] else "shut") * strong); link(I, GA, ATR * film(T[I] - T[GA], LT, g, "wall") * strong); link(LU, GA, 1 / (1 / (aLU * film(T[LU] - T[GA], 2., g, "wall")) + lin[LU]) * strong)
        m = 0.
        if loop and T[GU] > T[GA]: m = .6 * loop / math.sqrt(2) * math.sqrt(2 * g * H * (T[GU] - T[GA]) / 285.)
        if fan: m = max(m, fan)
        if m: link(GU, GA, m * rho * AIR_CP * strong)
        for node, a, U, s in S:
            if s is None: K[node, node] += a * U; b[node] += a * U * sink
            else: c1, c2 = s.pre(); K[node, node] += a * c1; b[node] += a * c2
        X = np.linalg.solve(K, b)
        for node, a, U, s in S:
            if s is None: lost += a * U * (X[node] - sink) * dt
            else: lost += a * (s.g0 * (X[node] - (s.b[0] + s.M[0, 0] * s.g0 * X[node]))) * dt; s.step(X[node])
        for lim in (5., 0.):
            if lim not in out and X[GA] <= lim: out[lim] = (t + dt * (T[GA] - lim) / (T[GA] - X[GA])) / 3600; out.setdefault("T_at_5", [round(v, 1) for v in X] if lim == 5 else None)
        T = X; t += dt
        if trace is not None: trace.append([t / 3600] + [round(v, 2) for v in T])
        if 0. in out: break
    gave = float(np.sum(C * (20 - T))); return dict(h5=round(out.get(5., tmax), 1), h0=round(out.get(0., tmax), 1), T_at_5=out.get("T_at_5"), balance=round(lost / gave - 1, 5), first_kW=None)
