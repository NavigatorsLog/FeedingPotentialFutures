"""E-562: three planted faults in the layout of room G1. Each must be caught. AI safety gate not yet passed; human review required (DR-25)."""
import json, copy, numpy as np, judge562 as JD, lines562 as LN
def fall(Y):
    """rule 5 on the holds as placed: the share of the drawn fall that is left between two holds next to each other"""
    L = {a.name: a for a in LN.room(Y["room"])}; o = []
    for l in Y["lines"]:
        a = L[l["line"]]
        if not a.drain: continue
        for x, y in zip(l["holds"], l["holds"][1:]):
            p, q = a.at(x["u"]), a.at(y["u"]); flat = float(np.hypot(*(q - p)[[0, 2]]))
            if flat < .3 or abs(q[1] - p[1]) > .5 * flat or abs(q[1] - p[1]) < 1e-4: continue
            c, d = x["solids"][0]["c"], y["solids"][0]["c"]; o.append((round((d[1] - c[1]) / (q[1] - p[1]), 3), l["line"], round(x["u"], 2), round(y["u"], 2)))
    return sorted(o)
def run(g="G1"):
    Y = json.load(open(f"q_{g}.json")); out = {"_about": "E-562, planted faults. AI safety gate not yet passed; human review required (DR-25)."}; L = {a.name: a for a in LN.room(g)}
    f = fall(Y); out["control_fall"] = dict(pairs=len(f), least_share=f[0][0], caught=f[0][0] < .5)
    # 1 a hold taken out where the span then is longest
    b = max(((l["holds"][i + 1]["u"] - l["holds"][i - 1]["u"]) / l["span"], n, i) for n, l in enumerate(Y["lines"]) for i in range(1, len(l["holds"]) - 1)); Z = copy.deepcopy(Y); h = Z["lines"][b[1]]["holds"].pop(b[2]); json.dump(Z, open("plant1.json", "w"))
    r = JD.run("plant1.json"); out["1 a hold taken out"] = dict(line=Z["lines"][b[1]]["line"], at=round(h["u"], 2), spans=round(b[0], 2), judge=r["too_far_apart"], caught=any(q[0] == Z["lines"][b[1]]["line"] for q in r["too_far_apart"]), other_findings=len(r["bad"]))
    # 2 a bracket in the way of a row of trays
    n, lo, hi = next(q for q in JD.PL_moving(g) if q[0].startswith("row of trays")); Z = copy.deepcopy(Y); l = Z["lines"][0]; x = copy.deepcopy(l["holds"][0]); c = [float(hi[0]) - .010, float(lo[1] + hi[1]) / 2, 3.0]; x["solids"].append(dict(kind="box", c=c, h=[.015, .015, .015], ax=None, role="arm")); l["holds"][0] = x; json.dump(Z, open("plant2.json", "w"))
    r = JD.run("plant2.json"); out["2 a bracket in the way of trays"] = dict(way=n, judge=r["bad"][:3], caught=any(q[2] == n for q in r["bad"]))
    # 3 one hold of a collector 15 mm too low
    Z = copy.deepcopy(Y); w = [(l, i) for l in Z["lines"] if "collector" in l["line"] and len(l["holds"]) > 4 for i in [len(l["holds"]) // 2]][0]; w[0]["holds"][w[1]]["solids"][0]["c"][1] -= .015; f = fall(Z); out["3 a hold of a collector 15 mm too low"] = dict(line=w[0]["line"], at=round(w[0]["holds"][w[1]]["u"], 2), worst=f[:2], caught=f[0][0] < .5 and f[0][1] == w[0]["line"])
    return out
if __name__ == "__main__": o = run(); json.dump(o, open("plants_E562.json", "w"), indent=1, default=str); [print(k, v) for k, v in o.items()]
