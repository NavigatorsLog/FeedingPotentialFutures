"""E-472: rerun E-289 on the rebuilt BioSim. Usage: python3 run_E472.py. AI safety gate not yet passed; human review required (DR-25)."""
import json, os, shutil, subprocess, sys, re, statistics as st, hashlib
EV = "/home/claude/feedingpotentialfutures/evidence"; HERE = "/home/claude/m2t_research/E472"; W = "/tmp/e472"; JAR = "/home/claude/biosim_rebuild/biosim_fix10.jar"
def prep(name, edit=lambda s: s):
    d = f"{W}/{name}"; shutil.rmtree(d, ignore_errors=True); shutil.copytree(f"{EV}/E289", d); shutil.copy(JAR, d)
    for ref in set(re.findall(r"\.\./(E\d{3})/", open(f"{d}/run_e289.py").read())):
        if not os.path.exists(f"{W}/{ref}"): shutil.copytree(f"{EV}/{ref}", f"{W}/{ref}")
    s = open(f"{d}/run_e289.py").read(); assert '"run_e289.py",)' in s
    s = edit(s.replace('"run_e289.py",)', '"run_e289.py", "biosim_fix10.jar")')); open(f"{d}/run_e289.py", "w").write(s)
    for f in os.listdir(d):
        if f.startswith(("run_D", "trace_", "results_")) and f.endswith(".json"): os.remove(f"{d}/{f}")
    return d
KEYS = ["cal_share_whole", "kcal_per_person_day", "potable_min", "harvest_kg_md200", "grown_store_at_arrival"]
def band(v): w = max(max(v) - min(v), 0.02 * abs(st.mean(v))); return min(v) - w, max(v) + w
if __name__ == "__main__":
    os.makedirs(W, exist_ok=True); rec = json.load(open(f"{EV}/E289/results_E289.json"))
    d = prep("main"); p = subprocess.run([sys.executable, "run_e289.py"], cwd=d, capture_output=True, text=True)
    if not os.path.exists(f"{d}/results_E289.json"): print(p.stderr[-1500:]); raise SystemExit(1)
    new = json.load(open(f"{d}/results_E289.json")); out = {"jar_sha256": hashlib.sha256(open(JAR, "rb").read()).hexdigest(), "outcomes": {}, "verdict_recorded": rec["verdict"], "verdict_rerun": new["verdict"]}
    for arm in ("D1", "D2"):
        for k in KEYS:
            o = [rec["runs"][f"{arm}_r{i}"][k] for i in (1, 2, 3)]; n = [new["runs"][f"{arm}_r{i}"][k] for i in (1, 2, 3)]; lo, hi = band(o)
            out["outcomes"][f"{arm}.{k}"] = dict(recorded=o, rerun=n, band=[lo, hi], match=lo <= st.mean(n) <= hi)
    out["alive_end_rerun"] = {l: x["alive_end"] for l, x in new["runs"].items()}
    m = sum(x["match"] for x in out["outcomes"].values()); out["matches"] = f"{m} of 10"; out["PASS"] = new["verdict"]["D2"] == rec["verdict"]["D2"] and m >= 9
    json.dump(out, open(f"{HERE}/results_E472.json", "w"), indent=1); print(json.dumps(out, indent=1), flush=True)
    d = prep("decoy", lambda s: s)
    q = subprocess.run([sys.executable, "run_e289.py", "worker", "D2_r1", "pkg/params_p10.json", "132.0", "8390", "WE", "1.0"], cwd=d, capture_output=True, text=True)
    f = f"{d}/run_D2_r1.json"
    if os.path.exists(f):
        x = json.load(open(f)); lo, hi = out["outcomes"]["D2.kcal_per_person_day"]["band"]; out["decoy"] = dict(kcal=x["kcal_per_person_day"], caught=not lo <= x["kcal_per_person_day"] <= hi)
    else: out["decoy"] = "did not run: " + q.stderr[-300:]
    json.dump(out, open(f"{HERE}/results_E472.json", "w"), indent=1); print("decoy", out["decoy"])
