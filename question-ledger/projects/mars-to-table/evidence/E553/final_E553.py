"""E-553 A1: judges the final set with run_E553's own functions. python3 final_E553.py OUT.json   AI safety gate not yet passed; human review required (DR-25)."""
import json, sys
src = open("run_E553.py").read(); exec(src[:src.index('out = {"dew point')])
SET = {"H": [("D24", 4), ("D15", 2), ("D15", 2)], "E": [("D24", 2), ("D15", 1), ("D15", 1)]}; X = {k: x for k, x in v("cooler_x").items() if k not in ("1", "7", "10", "16")}; X["12"] = [8.05, 1]; heat = v("heat_kW"); o = {}; HL = {k: (.753 if k in ("2", "3", "4", "5", "12", "13") else .57) / 2 for k in X}
for w in ("Moon", "Mars"):
    for fa in (.6, .8, .9):
        s = []; J = {}
        for loop in "HE":
            for i, (t, n) in enumerate(SET[loop]):
                p = piece(loop, "B", t, n, fa, 20, w, v("fins")["gap_mm"]); s.append((loop, i, t, p)); J[f"{loop}{i + 1}"] = dict(cooler=t, n=n, groups=p["groups"], kW_each_at_27=round(p["K"][0] * (27 - p["T_in"]) / 1e3, 2), kg_min_each=round(p["flows"][0] * 60, 2), **judge(loop, p, i, heat))
        g = {l: g1("B", l, 20, w, v("fins")["gap_mm"]) for l in "HE"}; over = [k for k, (x, q) in X.items() for a, z, r in v("boards_x").values() if q == r and x + HL[k] > a - .3 and x - HL[k] < z + .3]
        o[f"{w} {fa}"] = dict(G1=g, G2=J, G3=not over, over=over, **weigh("B", s)); o[f"{w} {fa}"]["PASS"] = all(x[0] for x in g.values()) and all(j["ok"] for j in J.values()) and not over
# afterwards, not judged: dry stations with the emergency coolers helping
dry = {}
for i in range(3):
    P = [piece(l, "C", t, n, .8, 20, "Moon", 2.1) for l in "HE" for t, n in [v("drawn")[l][i]]]; K = sum(p["sum"] for p in P); big = max(k * g for p in P for k, g in zip(p["K"], p["groups"])); dry[i + 1] = dict(all_running=round(Tair(20, heat[i], K), 1), biggest_group_out=round(Tair(20, heat[i], K - big), 1))
o["dry, emergency coolers helping, not judged"] = dry; o["drain"] = {g: dict(head_mm_to_start_a_16_mm_tube=round(4 * W["sigma"] / (W["rho"] * a * .016) * 1e3, 1), held_between_fins_mm=round(hang(g, 2.1), 1)) for g, a in v("gravity").items()}
o["PASS"] = all(x["PASS"] for k, x in o.items() if isinstance(x, dict) and "PASS" in x); json.dump(o, open(sys.argv[1], "w"), indent=1); print(json.dumps(o["Moon 0.8"], indent=0)); print({k: (x["PASS"], x["moon"], x["mars"]) for k, x in o.items() if isinstance(x, dict) and "PASS" in x}); print(dry, o["drain"], o["PASS"])
