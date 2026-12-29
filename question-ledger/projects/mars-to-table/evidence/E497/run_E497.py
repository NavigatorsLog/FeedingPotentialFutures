"""E-497: posts and a deck over the Moon's blanket. Usage: python3 run_E497.py out.json"""
import json, sys, os, io, contextlib
H = os.path.dirname(os.path.abspath(__file__)); os.chdir(os.path.join(H, "../E494")); s = open("run_E494.py", encoding="utf-8").read(); N = {"__file__": os.path.abspath("run_E494.py")}
with contextlib.redirect_stdout(io.StringIO()): exec(s[:s.index("DAYS = ")], N)
os.chdir(H); G, W, J, RU, aged, A = N["G"], N["W"], N["J"], N["RU"], N["aged"], N["A"]; sim = G["sim"]; G["world"](-170); k, rc = J["moon"]["soil_k"]["pess"], J["moon"]["soil_rc"]["pess"]; U0, S, P = G["U0"], G["S"], G["P"]; L = J["soil_m"]["pess"]; b = J["bare"]["pess"]; f = 1 - b; sl = RU["slip_share"]; KP = .6
def post(p, MPa, h): return p / (MPa * 1e6) * KP / h
def parts(MPa, h, slip=0.):
    g = f - slip; q = [(b, U0, 0, 0, 0, None)] + [(g * S[x], U0 + (post(P[x], MPa, h) if MPa else 0), k, rc, L, None) for x in S]; return q + ([(slip, U0, 0, 0, 0, None)] if slip else [])
out = {}
for MPa in (2, 5, 10, 20):
    for h in (.10, .15, .20):
        R = {}
        for g in W:
            N["wl"] = g; us = U0 + sum(S[x] * post(P[x], MPa, h) for x in S)
            r = dict(settled_h=round(sim(W[g], parts(MPa, h)), 1), slip_h=round(sim(W[g], parts(MPa, h, sl)), 1), day14_h=aged(parts(MPa, h), -170, 14)[0], day90_h=aged(parts(MPa, h), -170, 90)[0], start_heat_kW=round(A * 180 * us / 1000, 2), start_hold_h=round(sim(W[g], [(1., us, 0, 0, 0, None)]), 1))
            r["PASS"] = r["settled_h"] >= 100 and r["slip_h"] >= RU["slip_h"] and r["day90_h"] >= 100 and r["start_heat_kW"] <= 25.9 and r["start_hold_h"] >= RU["slip_h"]; R[g] = r
        out[f"{MPa} MPa, {h:.2f} m"] = dict(rooms=R, PASS=all(r["PASS"] for r in R.values()))
pick = next((n for n, v in out.items() if v["PASS"]), None); N["wl"] = "G1"; no = sim(W["G1"], parts(None, .1)); m2 = 1837 * .75
c = out["2 MPa, 0.10 m"]["rooms"]["G1"]["settled_h"]; res = dict(options=out, pick=pick, no_posts_h=round(no, 1), deck_t=[round(m2 * d * 1.03 / 1000, 1) for d in (3, 6)], controls=dict(E492=abs(c - 72.1) <= .2, decoy=no > max(v["rooms"]["G1"]["settled_h"] for v in out.values())))
res["controls"]["all_pass"] = all(res["controls"].values()); json.dump(res, open(sys.argv[1], "w"), indent=1)
for n, v in out.items(): print(n, v["PASS"], v["rooms"]["G1"])
print(pick, res["no_posts_h"], res["deck_t"], res["controls"]); print(out[pick]["rooms"] if pick else "")
