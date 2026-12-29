"""E-494: cold soil and a shiny shell. Usage: python3 run_E494.py out.json"""
import json, sys, os, math, io, contextlib
H = os.path.dirname(os.path.abspath(__file__)); os.chdir(os.path.join(H, "../E493")); s = open("run_E493.py", encoding="utf-8").read(); G = {"__file__": os.path.abspath("run_E493.py")}
with contextlib.redirect_stdout(io.StringIO()): exec(s[:s.index("R1 = json.load")], G)
os.chdir(H); E, A, W, wl, J, RU, G2 = G["G"]["E"], G["A"], G["W"], G["wl"], G["J"], G["RU"], G["G"]; r0 = E["r0"]; CP, Ca = E["CP"], E["C_air"]
def aged(parts, sink, days, n=30, dtw=3600., dt=60., tmax=4000):
    """bags start at the sink temperature; room held at 20 degC for `days`; then power cut. Returns hold hours and mean extra heat over the first 30 days (kW)."""
    P = []; extra = 0.; nx = 0
    for sh, Ui, k, rc, L, Uo in parts:
        if L == 0: P.append([sh, None, Ui]); continue
        cap, g, g0, gL = E["soil"](Ui, k, rc, L, n)
        if Uo: gL = 1 / (1 / gL + 1 / (Uo * (1 + L / r0)))
        P.append([sh, (cap, g, g0, gL), [sink] * n, 1 / sum(1 / x for x in [g0] + g + [gL])])
    def coef(q, dt):
        cap, g, g0, gL = q[1]; T = q[2]; al = [0.] * n; be = [0.] * n
        for i in range(n - 1, -1, -1):
            gl = g0 if i == 0 else g[i - 1]; gr = gL if i == n - 1 else g[i]; d = cap[i] / dt + gl + gr - (gr * al[i + 1] if i < n - 1 else 0)
            al[i] = gl / d; be[i] = (cap[i] / dt * T[i] + (gr * sink if i == n - 1 else gr * be[i + 1])) / d
        return al, be
    def put(q, al, be, x):
        for i in range(n): x = al[i] * x + be[i]; q[2][i] = x
    for step in range(int(days * 86400 / dtw)):
        for q in P:
            if q[1] is None: continue
            al, be = coef(q, dtw); put(q, al, be, 20.)
            if step * dtw < 30 * 86400: extra += A * q[0] * (q[1][2] * (20 - q[2][0]) - q[3] * (20 - sink)) / 1000
        nx += step * dtw < 30 * 86400
    C = W[wl] * CP + Ca; Tr = 20.; t = 0.
    while t < tmax * 3600:
        num, den, back = C / dt * Tr, C / dt, []
        for q in P:
            if q[1] is None: num += A * q[0] * q[2] * sink; den += A * q[0] * q[2]; continue
            al, be = coef(q, dt); g0 = q[1][2]; num += A * q[0] * g0 * be[0]; den += A * q[0] * g0 * (1 - al[0]); back.append((q, al, be))
        Tn = num / den
        for q, al, be in back: put(q, al, be, Tn)
        if Tn <= 5: return round((t + dt * (Tr - 5) / (Tr - Tn)) / 3600, 1), round(extra / max(nx, 1), 1)
        Tr = Tn; t += dt
DAYS = (14, 30, 90, 180, 365); out = {"mars": {}, "moon": {}}
G["world"](-100); G["k"], G["rc"] = J["mars"]["soil_k"]["pess"], J["mars"]["soil_rc"]["pess"]
def table(parts, sink, need):
    r = {f"day {d}": aged(parts, sink, d) for d in DAYS}; return dict(hold_h={k: v[0] for k, v in r.items()}, extra_heat_first_30d_kW=r["day 30"][1], settled_h=aged(parts, sink, 7300, dtw=43200.)[0], T4=r["day 90"][0] >= need)
Mv = G["out"]["mars"]; Ov = G["out"]["moon"]
for n, a, o in (("50 mm inside (today)", 50, 0), ("10 mm inside, 30 mm over the bags", 10, 30)): out["mars"][n] = table(G["mars"](a, o), -100, RU["hold_repair_h"])
G["world"](-170); G["k"], G["rc"] = J["moon"]["soil_k"]["pess"], J["moon"]["soil_rc"]["pess"]
FILM = G["MET"] * .5 / .9; out["film_W_m2K"] = round(FILM, 2)
for n, i, o in (("under the bags (today)", 1, 0), ("over the bags", 0, 1)): out["moon"][n] = table(G["moon"](i, o), -170, 100)
p = G["moon"](0, 1, RU["slip_share"]); p[-1] = (RU["slip_share"], FILM, 0, 0, 0, None); fs = round(G["sim"](W[wl], p), 1); out["moon"]["over the bags, shiny shell"] = dict(out["moon"]["over the bags"], slip_h=fs, T3=fs >= RU["slip_h"])
near = lambda x, y: abs(x / y - 1) < .01 or abs(x - y) <= .15
C = dict(settled_matches_E493=near(out["mars"]["50 mm inside (today)"]["settled_h"], Mv["50 in, 0 out"]["hold_h"]) and near(out["mars"]["10 mm inside, 30 mm over the bags"]["settled_h"], Mv["10 in, 30 out"]["hold_h"]) and near(out["moon"]["over the bags"]["settled_h"], Ov["over the bags"]["hold_h"]) and near(out["moon"]["under the bags (today)"]["settled_h"], Ov["under the bags (today)"]["hold_h"]),
         decoy=out["moon"]["over the bags"]["hold_h"]["day 14"] < out["moon"]["over the bags"]["hold_h"]["day 365"]); C["all_pass"] = all(C.values()); out["controls"] = C
json.dump(out, open(sys.argv[1], "w"), indent=1); print(json.dumps(out, indent=1))
