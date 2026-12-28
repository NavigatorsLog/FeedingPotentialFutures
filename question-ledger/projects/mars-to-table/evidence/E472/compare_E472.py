"""E-472 comparison from the per-run files (amendment A2). Usage: python3 compare_E472.py. AI safety gate not yet passed; human review required (DR-25)."""
import json, os, subprocess, sys, hashlib, statistics as st
import run_E472 as M
d = f"{M.W}/main"; rec = json.load(open(f"{M.EV}/E289/results_E289.json"))
new = {f"{a}_r{i}": json.load(open(f"{d}/run_{a}_r{i}.json")) for a in ("D1", "D2") for i in (1, 2, 3)}
rules_ok = lambda b: dict(R1=b["alive_end"] == 15, R2=b["grown_rose"] and b["grown_fell"], R3p=b["o2_alive"] is not None and 16 <= b["o2_alive"][0] and b["o2_alive"][1] <= 23, R4=b["potable_min"] > 0, R5=b["co2_alive_max"] is not None and b["co2_alive_max"] <= 1.0, R6=b["o2_pct_max"] is not None and b["o2_pct_max"] <= 35.0)
rr = {l: rules_ok(x) for l, x in new.items()}; same_rules = all(rules_ok(rec["runs"][l]) == rec["rules"][l] for l in rec["runs"])
verdict = {a: "PASS" if all(all(rr[f"{a}_r{i}"].values()) for i in (1, 2, 3)) else "FAIL" for a in ("D1", "D2")}
out = {"jar_sha256": hashlib.sha256(open(M.JAR, "rb").read()).hexdigest(), "rules_function_reproduces_recorded_rules": same_rules, "verdict_recorded": rec["verdict"], "verdict_rerun": verdict, "alive_end_rerun": {l: x["alive_end"] for l, x in new.items()}, "outcomes": {}}
for arm in ("D1", "D2"):
    for k in M.KEYS:
        o = [rec["runs"][f"{arm}_r{i}"][k] for i in (1, 2, 3)]; n = [new[f"{arm}_r{i}"][k] for i in (1, 2, 3)]; lo, hi = M.band(o)
        out["outcomes"][f"{arm}.{k}"] = dict(recorded=o, rerun=n, band=[lo, hi], match=lo <= st.mean(n) <= hi)
m = sum(x["match"] for x in out["outcomes"].values()); out["matches"] = f"{m} of 10"; out["PASS"] = verdict["D2"] == rec["verdict"]["D2"] and m >= 9
dd = M.prep("decoy"); q = subprocess.run([sys.executable, "run_e289.py", "worker", "D2_r1", "pkg/params_p10.json", "132.0", "8390", "WE", "1.0"], cwd=dd, capture_output=True, text=True)
f = f"{dd}/run_D2_r1.json"
if os.path.exists(f):
    x = json.load(open(f)); lo, hi = out["outcomes"]["D2.kcal_per_person_day"]["band"]; out["decoy"] = dict(kcal=x["kcal_per_person_day"], caught=not lo <= x["kcal_per_person_day"] <= hi)
else: out["decoy"] = "did not run: " + q.stderr[-300:]
json.dump(out, open(f"{M.HERE}/results_E472.json", "w"), indent=1)
print(json.dumps({k: v for k, v in out.items() if k != "outcomes"}, indent=1)); [print(k, [round(x, 3) for x in v["recorded"]], [round(x, 3) for x in v["rerun"]], v["match"]) for k, v in out["outcomes"].items()]
