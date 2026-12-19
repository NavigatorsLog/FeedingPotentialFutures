"""E-431 comparison of two blind mappings (rule in prereg_E431.md). AI safety gate not yet passed; human review required (DR-25)."""
import json
A = json.load(open("map_sonnet.json"))["map"]; B = json.load(open("map_opus.json"))["map"]
tests = [t["id"] for t in json.load(open("tests_pack.json"))]
gaps = {g["id"]: g for g in json.load(open("nasa_gaps_pack.json"))}
rank = {"DIRECT": 2, "PARTIAL": 1}
def pairs(M): return {(t, e["gap"].strip()): e["grade"].upper() for t in tests for e in M.get(t, []) if e.get("grade","").upper() in rank}
pa, pb = pairs(A), pairs(B)
inter, union = set(pa) & set(pb), set(pa) | set(pb)
jac = len(inter) / len(union) if union else 1.0
grade_agree = sum(pa[k] == pb[k] for k in inter) / len(inter) if inter else None
cons = {k: min(pa[k], pb[k], key=lambda g: rank[g]) for k in inter}
disputed = {k: {"sonnet": pa.get(k), "opus": pb.get(k)} for k in union - inter}
decoy = {"sonnet": [k for k in pa if k[0] == "TP-D"], "opus": [k for k in pb if k[0] == "TP-D"]}
by_test = {t: sorted([[g, cons[(t, g)]] for (tt, g) in cons if tt == t], key=lambda x: -rank[x[1]]) for t in tests}
unknown = sorted({k[1] for k in union if k[1] not in gaps})
touched = {k[1] for k in cons}
out = {"pairs_sonnet": len(pa), "pairs_opus": len(pb), "shared": len(inter), "jaccard": round(jac, 3),
  "grade_agreement_on_shared": None if grade_agree is None else round(grade_agree, 3),
  "maturity": 2 if jac >= 0.5 else 1, "decoy_hits": {k: [list(x) for x in v] for k, v in decoy.items()},
  "unknown_gap_ids": unknown, "consensus_by_test": by_test,
  "tests_with_no_consensus": [t for t in tests if not by_test[t] and t != "TP-D"],
  "disputed": [[t, g, v["sonnet"], v["opus"]] for (t, g), v in sorted(disputed.items())],
  "gaps_touched": sorted(touched), "crop_gaps_touched": sorted(g for g in touched if g.split()[0] in ("ULP-9","ULP-10","DN-055","DN-056","DN-057","TG-0305"))}
json.dump(out, open("results_E431.json", "w"), indent=1)
print(json.dumps({k: out[k] for k in ["pairs_sonnet","pairs_opus","shared","jaccard","grade_agreement_on_shared","maturity","decoy_hits","unknown_gap_ids","tests_with_no_consensus","crop_gaps_touched"]}, indent=1))
