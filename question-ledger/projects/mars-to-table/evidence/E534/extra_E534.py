"""E-534 extras, exploratory, after the result; set A only. AI safety gate not yet passed; human review required (DR-25)."""
exec(open('repair_E534.py').read().split('if __name__ == "__main__":')[0])
F = dict(eva_known=True, learn=False, dim=True, floor=.5, here=True)          # F*, as in final_E534.py
import copy
OUT = {}
L15 = [dict(ps=0, pe=514, pn=15, rs=0, re=514, rn=15, ke=514)]
for kind in ("W0", "W1"):
    for h in (0, 4, 8, 12, 16, 24):
        w = dict(S.world(None, kind, 0), eva=h); r = S.run("full", L15, w); OUT[f"fifteen, all rooms, {kind}, {h} h"] = dict(brought_kg=r["brought_kg"], lowest_kg=r["lowest_kg"], food=r["food_share"], let_out=r["let_out_kg"], breath_lost_kg=round(15 * h * S.EVA_KG_H / 7 * 514))
def one2(a):
    (i, site, L, W), _ = a; o = []
    for name, opt, ww in (("F*", F, W), ("F*, breath kept", F, dict(W, eva=0.)), ("everything harvestable", dict(thumb=1e9, tfloor=0., here=True), W)):
        r = S.run("forecast" if name[0] == "F" else "thumb", L, ww, opt); o.append(dict(cal=i, site=site, job=name, food=r["food_share"], brought=r["brought"], pd=r["person_days"], eva=W["eva"], days=sum(1 for x in r["wk"] if x[1]) * 7, ppl=r["person_days"] / max(1, sum(1 for x in r["wk"] if x[1]) * 7), area=[ (x[1], x[4]) for x in r["wk"] if x[1]]))
    return o
if __name__ == "__main__":
    with Pool(2) as p: R = [d for o in p.imap(one2, [(c, None) for c in S.the_set("A")], chunksize=4) for d in o]
    med = lambda x: round(Q.median(x), 3) if x else None
    for site in ("Moon", "Mars"):
        for j in ("F*", "F*, breath kept", "everything harvestable"):
            q = [r for r in R if r["site"] == site and r["job"] == j]; OUT[f"{site}, {j}"] = dict(food=med([r["food"] for r in q]), CO2_kg_person_day=med([r["brought"] / r["pd"] for r in q]), CO2_kg_day=med([r["brought"] / r["days"] for r in q]), CO2_kg_day_p90=round(sorted(r["brought"] / r["days"] for r in q)[int(.9 * len(q))], 2))
    q = [r for r in R if r["job"] == "F*"]
    for a, b in ((0, 8), (8, 16), (16, 24)): OUT[f"F*, outside work {a} to {b} h"] = dict(n=sum(a <= r["eva"] < b for r in q), food=med([r["food"] for r in q if a <= r["eva"] < b]))
    for lo, hi in ((3, 5), (6, 9), (10, 15)):
        z = [y / n for r in q for n, y in r["area"] if lo <= n <= hi]; OUT[f"F*, {lo} to {hi} people there"] = dict(m2_each_median=med(z), weeks=len(z))
    json.dump(OUT, open("extra_E534.json", "w"), indent=1)
    for k, x in OUT.items(): print(k, x)
