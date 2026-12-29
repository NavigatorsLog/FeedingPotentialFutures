"""Read the E-514 runs. Usage: python3 read_E514.py [folder with N A B C]. AI safety gate not yet passed; human review required (DR-25)."""
import json, glob, os, sys
W = sys.argv[1] if len(sys.argv) > 1 else "/tmp/e514"; out = {"runs": {}}
for p in sorted(glob.glob(f"{W}/*/hourly_*.json")):
    h = json.load(open(p)); a = os.path.basename(p)[7:-5]; end = 480 + (2160 if a[0] == "B" else 168); cut = [x for x in h if 480 <= x["h"] < end]; d = [x for x in h if x["alive"] < 15]; f = lambda k, s: round(sum(x[k] for x in s), 1); wk = [x for x in h if 312 <= x["h"] < 480]
    out["runs"][a] = dict(first_death_h_after_cut=(d[0]["h"] - 480) if d else None, alive_end_of_cut=cut[-1]["alive"], alive_day_120=h[-1]["alive"], potable_at_cut_L=round(cut[0]["potable"]), potable_lowest_during_cut_L=round(min(x["potable"] for x in cut)), potable_end_of_cut_L=round(cut[-1]["potable"]), grey_lowest_during_cut_L=round(min(x["grey"] for x in cut), 1),
        crops_grey_L=f("crop_grey", cut), crops_drinking_water_L=f("crop_pot", cut), crew_drank_L=f("crew_pot", cut), makeup_L=f("makeup", cut), week_before=dict(crops_grey_L=f("crop_grey", wk), crops_drinking_water_L=f("crop_pot", wk), crew_drank_L=f("crew_pot", wk), makeup_L=f("makeup", wk)))
R = out["runs"]; g = lambda a: [R[k] for k in R if k[0] == a]
if all(len(g(a)) == 2 for a in "NABC"):
    out["control_ok"] = all(x["alive_day_120"] == 15 for x in g("N")); A = [x["alive_end_of_cut"] for x in g("A")]
    out["D1_review_reading"] = "RIGHT" if all(v == 15 for v in A) else "WRONG" if all(v < 15 for v in A) else "SPLIT"
    out["D2_runner_must_change"] = sorted(A) != sorted(x["alive_end_of_cut"] for x in g("B")); out["D3_holds_90_days"] = all(x["potable_lowest_during_cut_L"] > 0 for x in g("B")); out["D4_grey_water_stays_on"] = all(x["crops_grey_L"] > 0 for x in g("A"))
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "results_E514.json"), "w"), indent=1); print(json.dumps(out, indent=0))
