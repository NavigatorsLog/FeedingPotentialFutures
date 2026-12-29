"""E-496: insulation options against the build order. Usage: python3 run_E496.py out.json"""
import json, sys, os, io, contextlib
H = os.path.dirname(os.path.abspath(__file__)); os.chdir(os.path.join(H, "../E494")); s = open("run_E494.py", encoding="utf-8").read(); N = {"__file__": os.path.abspath("run_E494.py")}
with contextlib.redirect_stdout(io.StringIO()): exec(s[:s.index("DAYS = ")], N)
os.chdir(H); G, W, J, RU, aged, A = N["G"], N["W"], N["J"], N["RU"], N["aged"], N["A"]; sim, U = G["sim"], G["U"]; base = dict(W); sl = RU["slip_share"]; HR, SL, KW = RU["hold_repair_h"], RU["slip_h"], 25.9
out = {"mars": {}, "moon": {}}; G["world"](-100); G["k"], G["rc"] = J["mars"]["soil_k"]["pess"], J["mars"]["soil_rc"]["pess"]; wl = N["wl"]; lim = A * 110 * U(50) / 1000; b = J["bare"]["pess"]; f = 1 - b; k = G["k"]; sR = G["sR"]
for a in (10, 20, 30, 40, 45, 50):
    for o in (0, 10, 20, 30):
        q = A * 110 * (b * U(50) + f * .75 * sR(U(a), U(o), k) + f * .25 * sR(U(a), None, k)) / 1000
        r = dict(settled_h=round(sim(W[wl], G["mars"](a, o)), 1), heat_kW=round(q, 1), slip_h=round(sim(W[wl], G["mars"](a, o, sl)), 1), day90_h=aged(G["mars"](a, o), -100, 90)[0], start_heat_kW=round(A * 110 * U(a) / 1000, 1), start_hold_h=round(sim(W[wl], [(1., U(a), 0, 0, 0, None)]), 1), aerogel_t=[round(d * x * (a + o * .75 * (1 + .5 / 3.85)) / 1e6, 1) for d, x in ((125, 1837), (130, 3069))])
        r["fails"] = [n for n, v in (("T1", r["settled_h"] >= HR), ("T2", q <= lim + 1e-9), ("T3", r["slip_h"] >= SL), ("T4", r["day90_h"] >= HR), ("T5a", r["start_heat_kW"] <= KW), ("T5b", r["start_hold_h"] >= SL)) if not v]; out["mars"][f"{a} in, {o} out"] = r
ok = [(v["aerogel_t"][1], n) for n, v in out["mars"].items() if not v["fails"]]; out["mars_pick"] = min(ok)[1] if ok else None
G["world"](-170); G["k"], G["rc"] = J["moon"]["soil_k"]["pess"], J["moon"]["soil_rc"]["pess"]; U0 = G["U0"]
def parts(inner, sh, slip=0.):
    u = U0 * 30 / sh; p = [(a_, b_, c, d, e, (u if f_ else None)) for a_, b_, c, d, e, f_ in G["moon"](1 if inner else 0, 1, slip)]
    if slip and not inner: p[-1] = (slip, G["MET"] * .5 / .9, 0, 0, 0, None)
    return p
def tests(room, extra, inner, sh):
    N["wl"] = room; W[room] = base[room] + extra; u = U0 if inner else G["MET"] * .3 / .9
    r = dict(settled_h=round(sim(W[room], parts(inner, sh)), 1), slip_h=round(sim(W[room], parts(inner, sh, sl)), 1), day90_h=aged(parts(inner, sh), -170, 90)[0], start_heat_kW=round(A * 180 * u / 1000, 1), start_hold_h=round(sim(W[room], [(1., u, 0, 0, 0, None)]), 1)); W[room] = base[room]
    r["fails"] = [n for n, v in (("T1", r["settled_h"] >= 100), ("T3", r["slip_h"] >= SL), ("T4", r["day90_h"] >= 100), ("T5a", r["start_heat_kW"] <= KW), ("T5b", r["start_hold_h"] >= SL)) if not v]; return r
W95 = {g: v["extra_L"] for g, v in json.load(open("../E495/results_E495.json"))["W"].items()}; m2 = (1837, 3069); lay = lambda n_in, n_out: [round(.937 * x * (n_in + n_out * .75 * (1 + .5 / 3.85)) / 1000, 1) for x in m2]
out["moon"]["a film inside, blanket over"] = dict(rooms={g: dict(extra_L=W95[g], **tests(g, W95[g], 0, 30)) for g in base}, layers_t=lay(0, 1))
for n, sh in (("b blanket inside and over", 30), ("c blanket inside, double over", 60)):
    R = {}
    for g in base:
        x = 0
        while x < 1000 and tests(g, x, 1, sh)["fails"]: x += 50
        R[g] = dict(extra_L=x, **tests(g, x, 1, sh))
    out["moon"][n] = dict(rooms=R, layers_t=lay(1, sh / 30))
out["moon"]["today, blanket under the bags"] = dict(rooms={g: dict(extra_L=0, settled_h=round(sim(base[g], G["moon"](1, 0)), 1)) for g in base}, layers_t=lay(1, 0))
for n, v in out["moon"].items(): v["water_t"] = round(sum(r["extra_L"] for r in v["rooms"].values()) / 1000, 2); v["total_t"] = [round(x + v["water_t"], 1) for x in v["layers_t"]]; v["PASS"] = n[0] != "t" and not any(r["fails"] for r in v["rooms"].values())
okm = [(v["total_t"][1], n) for n, v in out["moon"].items() if v["PASS"]]; out["moon_pick"] = min(okm)[1] if okm else None
c = out["moon"]["a film inside, blanket over"]["rooms"]["G1"]; h0 = sim(base["G1"], [(1., U0, 0, 0, 0, None)])
out["controls"] = dict(E493=abs(out["mars"]["50 in, 0 out"]["settled_h"] - 12.1) <= .15, E495=abs(c["day90_h"] - 100.2) <= .15, E486=abs(h0 - 108.4) <= .2); out["controls"]["all_pass"] = all(out["controls"].values())
json.dump(out, open(sys.argv[1], "w"), indent=1)
for n, v in out["mars"].items(): print(n, v)
for n, v in out["moon"].items(): print(n, v)
print(out["mars_pick"], "|", out["moon_pick"], out["controls"])
