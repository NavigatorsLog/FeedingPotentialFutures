import json, statistics
S = json.load(open("screening_E409.json"))["rows"]
out = {}
# C1 control: reproduce E-132
c1 = [round(x*4*7, 2) for x in (0.4, 0.75, 1.5)]
out["C1"] = {"low_central_high_h_wk": c1, "PASS": c1 == [11.2, 21.0, 42.0]}
inc = []
for r in S:
    ok = r["measured"] and r["handling"]
    r["decision"] = "INCLUDE" if ok else "EXCLUDE"
    if ok:
        v = sum(h/d for h, d in r["parts_h"].values())
        r["value_h_per_cell_day"] = round(v, 3); inc.append(r)
out["screen"] = [{k: r.get(k) for k in ("id", "type", "measured", "handling", "decision", "value_h_per_cell_day", "why", "caveat")} for r in S]
out["D1_decoy"] = {"decision": [r for r in S if r["id"] == "DECOY"][0]["decision"]}
out["D1_decoy"]["PASS"] = out["D1_decoy"]["decision"] == "EXCLUDE"
types = {r["type"] for r in inc}
out["R1"] = {"n_included": len(inc), "n_types": len(types), "PASS": len(inc) >= 3 and len(types) >= 2}
out["R1"]["verdict"] = "SHOWN" if out["R1"]["PASS"] else "NOT SHOWN"
if out["R1"]["PASS"]:
    vals = [r["value_h_per_cell_day"] for r in inc]; med = statistics.median(vals)
    out["R2"] = "E-132 LOW" if med > 1.5 else ("E-132 HIGH" if med < 0.4 else "WITHIN")
else:
    out["R2"] = "not run (R1 NOT SHOWN)"; out["R3"] = "not run (R1 NOT SHOWN)"
# Information only (not a verdict): the single included value
out["info_single_source"] = {r["id"]: r["value_h_per_cell_day"] for r in inc}
# Double count check (stated in prereg): E-132 residual split
sup_clean, maint = 0.5, 0.25
base = 60.5
out["double_count"] = {"cell_total_no_overlap_h_wk": base,
  "cell_total_if_all_supervision_and_cleaning_overlapped_h_wk": round(base - sup_clean*4*7, 1),
  "note": "E-132 does not split supervision from cleaning, so the overlap with E-407's 8.7 h greenhouse cleaning cannot be sized; the lower figure is a bound, not an estimate"}
json.dump(out, open("results_E409.json", "w"), indent=1)
print(json.dumps({k: out[k] for k in ("C1", "D1_decoy", "R1", "R2", "info_single_source", "double_count")}, indent=1))
