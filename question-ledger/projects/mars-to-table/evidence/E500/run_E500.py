"""E-500: the Moon's blanket with the soil where it sits. Usage: python3 run_E500.py out.json"""
import json, sys, os, math, io, contextlib
H = os.path.dirname(os.path.abspath(__file__)); os.chdir(os.path.join(H, "../E497")); s = open("run_E497.py", encoding="utf-8").read(); Q = {"__file__": os.path.abspath("run_E497.py")}
with contextlib.redirect_stdout(io.StringIO()): exec(s[:s.index("out = {}")], Q)
os.chdir(H); W, J, RU, aged, A, sim, U0, k, rc, L, b, f, sl, G = (Q[x] for x in ("W", "J", "RU", "aged", "A", "sim", "U0", "k", "rc", "L", "b", "f", "sl", "G")); N = Q["N"]
U_mli = None
for g in (G, G.get("G", {}), N["G"], N["G"].get("G", {})):
    if isinstance(g, dict) and "U_mli" in g: U_mli = g["U_mli"]; break
R, g_m, rho = 3.85, 1.62, 1500.; cyl = 2 * math.pi * R * 13.67; share_cyl = cyl / A; BED = 6.; arc = 2 * math.asin(BED / 2 / R); s_bed = arc / (2 * math.pi) * share_cyl
def zones(litres):
    band = [(math.sin(math.radians(b2)) - math.sin(math.radians(b1))) / math.radians(b2 - b1) for b1, b2 in ((0, 30), (30, 60), (60, 90))]; w = rho * .5 * g_m
    down = (20000 / 17.52 + litres / 17.52 + rho * .5 * math.pi * R) * g_m; S = {"top1": 1 / 6, "top2": 1 / 6, "top3": 1 / 6, "bed": s_bed, "lower": .5 - s_bed}
    P = {"top1": w * band[0], "top2": w * band[1], "top3": w * band[2], "bed": down / BED, "lower": 0.}; return S, P
def post(p, MPa, h, KP): return p / (MPa * 1e6) * KP / h
def parts(litres, opt, KP=.66, slip=0.):
    S, P = zones(litres); kind, MPa, h = opt; q = [(b, U0, 0, 0, 0, None)]
    for x in S:
        if kind == "none": U = U0
        elif x == "bed": U = U_mli(P[x], .5) if kind == "A0" else U0 + post(P[x], MPa, h, KP)
        else: U = U_mli(P[x], .5) if kind in ("A", "A0") else U0 + post(P[x], MPa, h, KP)
        q.append(((f - slip) * S[x], U, k, rc, L, None))
    return q + ([(slip, U0, 0, 0, 0, None)] if slip else [])
def judge(opt, KP):
    R_ = {}
    for r in W:
        N["wl"] = r; pr = parts(W[r], opt, KP); us = sum(p[0] * p[1] for p in parts(W[r], opt, KP)[1:]) / f; v = dict(settled_h=round(sim(W[r], pr), 1), slip_h=round(sim(W[r], parts(W[r], opt, KP, sl)), 1), day14_h=aged(pr, -170, 14)[0], day90_h=aged(pr, -170, 90)[0])
        S, P = zones(W[r]); u0 = U0 + (S["bed"] * post(P["bed"], opt[1], opt[2], KP) if opt[0] != "A0" else 0) + (sum(S[x] * post(P[x], opt[1], opt[2], KP) for x in ("top1", "top2", "top3")) if opt[0] == "P" else 0)
        v["start_heat_kW"], v["start_hold_h"] = round(A * 180 * u0 / 1000, 2), round(sim(W[r], [(1., u0, 0, 0, 0, None)]), 1)
        v["PASS"] = v["settled_h"] >= 100 and v["slip_h"] >= RU["slip_h"] and v["day90_h"] >= 100 and v["start_heat_kW"] <= 25.9 and v["start_hold_h"] >= RU["slip_h"]; R_[r] = v
    return dict(rooms=R_, PASS=all(v["PASS"] for v in R_.values()))
S, P = zones(W["G1"]); out = dict(zones={x: [round(S[x], 3), round(P[x])] for x in S}, options={}); print(out["zones"])
opts = {"A bags on the blanket, pads under the room": ("A", 5, .20), "A0 bags on the blanket, no pads": ("A0", 5, .20)}; opts.update({f"P {m} MPa, {h:.2f} m": ("P", m, h) for m in (5, 10) for h in (.10, .15, .20)})
for n, o in opts.items(): out["options"][n] = judge(o, .66); v = out["options"][n]; print(n, v["PASS"], {r: (x["settled_h"], x["day14_h"], x["day90_h"], x["slip_h"], x["start_hold_h"]) for r, x in v["rooms"].items()})
out["pick"] = None
for n, o in opts.items():
    if o[0] == "P" and out["options"][n]["PASS"]:
        hot = judge(o, .86); lo = min(x["settled_h"] for x in hot["rooms"].values())
        if lo >= 95: out["pick"], out["pick_at_0_86"] = n, hot; break
if any(out["options"][n]["PASS"] for n in opts if n[0] == "A"): out["pick"] = "today's plan"
N["wl"] = "G1"; old = sim(W["G1"], Q["parts"](5, .20)); no = sim(W["G1"], parts(W["G1"], ("none", 5, .2))); out["no_load_h"] = round(no, 1)
out["controls"] = dict(E497=round(old, 1), E497_ok=abs(old - 103.6) <= .2, decoy=no > max(v["rooms"]["G1"]["settled_h"] for v in out["options"].values())); out["controls"]["all_pass"] = out["controls"]["E497_ok"] and out["controls"]["decoy"]
json.dump(out, open(sys.argv[1], "w"), indent=1); print(out["pick"], out["no_load_h"], out["controls"], {r: x["settled_h"] for r, x in out.get("pick_at_0_86", {"rooms": {}})["rooms"].items()})
