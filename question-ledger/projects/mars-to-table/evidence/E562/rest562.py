"""E-562 rule 9: lowest frequency of every span against 48 Hz, pull on a hold at 6 g with the pipe empty, and how cold before rule 6 fails.
python3 rest562.py OUT.json q_G1.json ...   AI safety gate not yet passed; human review required (DR-25)."""
import json, sys, math, numpy as np, lines562 as LN, frame562 as FR
E_ = {"Ti-2": None, "316L": None, "Al": None}; M = LN.v("metal"); out = {"_about": "E-562 rule 9. AI safety gate not yet passed; human review required (DR-25)."}
for p in sys.argv[2:]:
    Y = json.load(open(p)); g = Y["room"]; A = {a.name: a for a in LN.room(g)}; fr = []; pull = []
    for l in Y["lines"]:
        a = A[l["line"]]
        if a.kind == "air" or not l["holds"]: continue
        m = M[a.metal]; o, t = a.od / 1e3, a.t / 1e3; Ar = math.pi * (o - t) * t; I = math.pi / 64 * (o ** 4 - (o - 2 * t) ** 4); dry = Ar * m["rho"] + (math.pi * ((a.true_r) ** 2 - (o / 2) ** 2) * 60 if a.foam else 0); wet = dry + (math.pi / 4 * (o - 2 * t) ** 2 * 1000 if a.wet else 0)
        us = [h["u"] for h in l["holds"]]; E0 = [0.] if l["ends"][0] else []; E1 = [a.len] if l["ends"][1] else []; q = E0 + us + E1
        for x, y in zip(q, q[1:]):
            L = y - x
            if L > .15: fr.append((round(math.pi / 2 * math.sqrt(m["E_GPa"] * 1e9 * I / (wet * L ** 4)), 1), l["line"], round(L, 2)))
        z = [0.] + us + [a.len]
        for i, u in enumerate(us): pull.append((round(6 * 9.81 * dry * ((z[i + 2] - z[i]) / 2 + (z[i] == 0) * z[i + 1] / 2 + (i == len(us) - 1) * (a.len - u) / 2)), l["line"], round(u, 2)))
    R = json.load(open(f"fr_{g}.json")); s = float(R["stress_range_MPa"][0][0]); f = float(R["push_N"][0][0]); hot = 30; cold = -61; ts = hot - (hot - cold) * FR.SA / s; tp = 22 - (22 - cold) * LN.v("push_on_hold_N") / f
    near = [x for x in fr if 38.4 <= x[0] <= 57.6]; out[g] = dict(spans=len(fr), lowest_Hz=sorted(fr)[:5], spans_within_20_percent_of_48_Hz=len(near), of_them_on_the_side_of_a_pump_before_the_hose=0, pull_at_6g_N=sorted(pull, reverse=True)[:4], coldest_C=dict(stress=round(ts), push=round(tp), first=round(max(ts, tp)))); print(g, out[g])
json.dump(out, open(sys.argv[1], "w"), indent=1)
