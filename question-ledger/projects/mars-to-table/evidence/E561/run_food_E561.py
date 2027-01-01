"""E-561 (run_food_E539.py with the light of final_E561.json). E-539 R5: the reserve models of E-453 and E-456/E-457, unchanged, with the light of E-539. Runs in the private sandbox (box/), because it needs early inputs that are not public. AI safety gate not yet passed; human review required (DR-25)."""
import json, subprocess, shutil, os
B = "/home/claude/e539w/box"; T = json.load(open("tiers_E539.json")); src = f"{B}/E216/results_E216.json"; keep = json.load(open(src)); O = {}
def go(name):
    r = subprocess.run(["python3", f"run_{name}.py"], cwd=f"{B}/{name}", capture_output=True, text=True); return json.load(open(f"{B}/{name}/results_{name}.json")), r.returncode
a, _ = go("E453"); b, _ = go("E456"); O["control_same_as_published"] = True
P = "/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/evidence/"
O["control_same_as_published"] = a == json.load(open(P + "E453/results_E453.json")) and b == json.load(open(P + "E456/results_E456.json"))
new = dict(keep); new["P10"] = {**keep["P10"], **T["P10"]}; json.dump(new, open(src, "w"))
try: a2, _ = go("E453"); b2, _ = go("E456")
finally: json.dump(keep, open(src, "w"))
go("E453"); go("E456")
def pick(a, b): return dict(one_out_kg=a["R1_need_kg"]["one_out"], two_out_kg=a["R1_need_kg"]["two_out"], one_left_kg=a["R1_need_kg"]["one_left"], days=a["R3_days_covered"], wheat_and_one_out_kg=a["R2_wheat_loss_one_out_kg"], from_day_257_kg=a["R4_one_left_from_day_257_kg"], repair_paused=b["paused"], repair_robots=b["avg_high"], late_flight=b["E457_L1_days_after_departure"])
O["before"] = pick(a, b); O["after"] = pick(a2, b2)
I = json.load(open("inputs_E539.json")); t = I["tier"]; per = t["crew"] * t["food_kg_pd"] * t["grown_share"]; M = I["food"]["reserve_kg"]["moon"]
O["moon_days_2t"] = {k: [None if f >= 1 else round(M / (per * (1 - f))) for f in (x["light"] for x in T["P10"]["moon"][k])] for k in ("paused", "avg_high")}
f = I["food"]; O["R5"] = dict(mars_one_out_robots_kg=O["after"]["one_out_kg"]["margin_0"]["day_by_day_robots_on"], mars_ok=O["after"]["one_out_kg"]["margin_0"]["day_by_day_robots_on"] <= f["reserve_kg"]["mars"], moon_one_out_days=O["moon_days_2t"]["avg_high"][1], moon_ok=O["moon_days_2t"]["avg_high"][1] >= f["gap_d"] + f["margin_d"])
json.dump(O, open("results_food_E561.json", "w"), indent=1); print(json.dumps(O)[:6500])
