"""E-553 A3: the final set with mixed sizes, judged by run_E553's own functions. python3 final3_E553.py OUT.json   AI safety gate not yet passed; human review required (DR-25)."""
import json, sys
src = open("run_E553.py").read(); exec(src[:src.index('out = {"dew point')])
CO = json.load(open("coolers_A3.json"))["coolers"]; heat = v("heat_kW"); o = {}; plant = sys.argv[2] if len(sys.argv) > 2 else ""
if plant == "small": CO["04"]["type"] = "D11"; CO["05"]["type"] = "D11"
def per_group(ids, loop, fa, w):
    bl = hang(w, v("fins")["gap_mm"]) / v("fins")["coil_mm"]; T = v("water_in_C")[loop]; K = {}; m = {}
    for i in ids: t = CO[i]["type"]; m[i] = flow(t, len(ids), True, T, fa, bl); K[i] = per_K(t, m[i], fa, bl)[0]
    return K, m
for w in ("Moon", "Mars"):
    for fa in (.6, .8, .9):
        J = {}; kg = W_ = 0.
        for loop in "HE":
            for pc in (1, 2, 3):
                G = {}; [G.setdefault(c["group"], []).append(i) for i, c in CO.items() if c["loop"] == loop and c["piece"] == pc]; K, m = {}, {}
                for g, ids in G.items(): a, b = per_group(ids, loop, fa, w); K.update(a); m.update(b)
                T = v("water_in_C")[loop]; S = sum(K.values()); assert all(sum(m[i] for i in ids) <= mgmax * 1.001 for ids in G.values())
                j = J[f"{loop}{pc}"] = dict(coolers={i: CO[i]["type"] for i in K}, kW_each_at_27={i: round(k * (27 - T) / 1e3, 2) for i, k in K.items()}, kg_min={i: round(x * 60, 2) for i, x in m.items()})
                if loop == "H":
                    j["all"] = round(Tair(T, heat[pc - 1], S), 2); j["one_out"] = round(Tair(T, heat[pc - 1], S - max(K.values())), 2); j["group_out"] = round(Tair(T, heat[pc - 1], S - max(sum(K[i] for i in ids) for ids in G.values())), 2); j["ok"] = j["all"] <= 27 and max(j["one_out"], j["group_out"]) <= 30
                else: j["all"] = round(Tair(T, v("heat_survival_kW")[pc - 1], S), 2); j["ok"] = j["all"] <= 30
        L = {k: x[5] for k, x in C.items()}; over = [i for i, c in CO.items() for a, z, q in v("boards_x").values() if q == c["side"] and c["x"] + L[c["type"]] / 2 > a - .3 + 1e-9 and c["x"] - L[c["type"]] / 2 < z + .3 - 1e-9]
        g = g1("B", "H", 20, w, v("fins")["gap_mm"]); o[f"{w} {fa}"] = dict(G1=g, G2=J, G3=not over, over=over, PASS=g[0] and all(j["ok"] for j in J.values()) and not over)
cool = sum(C[c["type"]][4] for c in CO.values()); fan = sum(C[c["type"]][3] for c in CO.values()); n = len({c["group"] for c in CO.values()}); kg = cool * v("mount") + n * v("branch")["kg_a_group"] + len(CO) * (.25 + .5) + 30 * .30; W_ = fan
o["set"] = dict(coolers=len(CO), kg_coolers=cool, kg_mounted=round(cool * v("mount"), 1), fans_W=fan, kg_with_pipes_pumps_drain=round(kg, 1), moon=round(kg + W_ / 1e3 * 178, 1), mars=round(kg + W_ / 1e3 * 231, 1)); o["PASS"] = all(x["PASS"] for k, x in o.items() if "." in k); json.dump(o, open(sys.argv[1], "w"), indent=1)
for k in ("Moon 0.6", "Moon 0.8"): print(k, {a: (b["all"], b.get("one_out"), b.get("group_out"), b["ok"]) for a, b in o[k]["G2"].items()}, o[k]["over"])
print({k: x["PASS"] for k, x in o.items() if "." in k}, o["set"], "PASS" if o["PASS"] else "FAIL")
