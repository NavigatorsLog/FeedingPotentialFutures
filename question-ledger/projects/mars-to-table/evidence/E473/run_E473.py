"""E-473: death rate over repeated BioSim missions. Usage: python3 run_E473.py. AI safety gate not yet passed; human review required (DR-25)."""
import json, os, re, subprocess, sys; sys.path.insert(0, "/home/claude/m2t_research/E472"); import run_E472 as M
HERE = "/home/claude/m2t_research/E473"; I = json.load(open(f"{HERE}/inputs_E473.json")); M.W = "/tmp/e473"; os.makedirs(M.W, exist_ok=True)
d = M.prep("main"); src = open(f"{d}/run_e289.py").read()
jobs = [(f"D1_r{i}", I["lead_days"]["D1"]) for i in range(101, 101 + I["missions"]["D1"])] + [(f"D2_r{i}", I["lead_days"]["D2"]) for i in range(101, 101 + I["missions"]["D2"])]
P = {"D1": "A1", "D2": "WE"}; variants = dict(re.findall(r'\(f"(D\d)_r\{i\}", "pkg/params_p10.json", [\d.]+, "(\w+)"', src)) or P
print("variants from E-289 script:", variants, flush=True); rows = []
def finish(lab):
    x = json.load(open(f"{d}/run_{lab}.json")); dead = []
    for line in open(f"{d}/server_{lab}.log"):
        m = re.search(r"(Crew_\d+|Visitor_\d+) has died from ([a-zA-Z ]+?) on tick (\d+) \(risk was ([0-9.Ee-]+)%\)", line)
        if m: dead.append(dict(cause=m.group(2), tick=int(m.group(3)), risk_pct=float(m.group(4))))
    os.remove(f"{d}/server_{lab}.log"); return dict(run=lab, alive_end=x["alive_end"], first_death_day=x["first_death"], deaths=dead, potable_min=x["potable_min"], cal_share=x["cal_share_whole"], kcal=x["kcal_per_person_day"], co2_max=x["co2_alive_max"], o2=x["o2_alive"])
for k in range(0, len(jobs), 2):
    ps = [subprocess.Popen([sys.executable, "run_e289.py", "worker", l, "pkg/params_p10.json", str(float(ld)), str(8401 + j), variants[l[:2]], str(I["food_scale"]["v"])], cwd=d, stderr=subprocess.DEVNULL) for j, (l, ld) in enumerate(jobs[k:k + 2])]
    codes = [p.wait() for p in ps]
    for (l, _), c in zip(jobs[k:k + 2], codes): rows.append(finish(l) if c == 0 else dict(run=l, failed=c)); print(rows[-1], flush=True)
    json.dump(rows, open(f"{HERE}/missions_E473.json", "w"), indent=1)
from scipy.stats import beta, fisher_exact
def cp(k, n): return [0.0 if k == 0 else float(beta.ppf(.025, k, n - k + 1)), 1.0 if k == n else float(beta.ppf(.975, k + 1, n - k))]
out = {}
for a in ("D1", "D2"):
    r = [x for x in rows if x["run"].startswith(a) and "failed" not in x]; k = sum(x["alive_end"] < 15 for x in r); out[a] = dict(missions=len(r), with_death=k, share=k / len(r), range95=cp(k, len(r)), deaths=[y for x in r for y in x["deaths"]])
out["riskier_called"] = out["D1"]["range95"][0] > out["D2"]["share"]; t = [[out[a]["with_death"], out[a]["missions"] - out[a]["with_death"]] for a in ("D1", "D2")]; out["fisher_p"] = float(fisher_exact(t)[1])
out["prediction_right"] = 0.05 <= out["D1"]["share"] <= 0.30; out["failed_runs"] = [x["run"] for x in rows if "failed" in x]
kp, kq = out["D1"]["with_death"] + 1, out["D2"]["with_death"]; out["pooled_followup"] = {"D1": [kp, out["D1"]["missions"] + 6, cp(kp, out["D1"]["missions"] + 6)], "D2": [kq, out["D2"]["missions"] + 6, cp(kq, out["D2"]["missions"] + 6)]}
json.dump(out, open(f"{HERE}/results_E473.json", "w"), indent=1); print(json.dumps(out, indent=1))
