"""E-471 pass 3. Usage: python3 pass3_E471.py. AI safety gate not yet passed; human review required (DR-25)."""
import sys, os, json, shutil; sys.path.insert(0, "/home/claude/m2t_research/E471"); import run_E471 as M
root = "/tmp/e471_p3"; shutil.rmtree(root, ignore_errors=True); shutil.copytree(M.REC, root)
for d, _, fs in os.walk(root):
    for f in fs:
        if f.endswith(".py"):
            q = os.path.join(d, f); t = open(q, errors="replace").read(); u = t.replace("/home/claude/m2t_research", root)
            if t != u: open(q, "w").write(u)
JOBS = [("E043", ["e043_run.py", "menu_design_rev2.json"], "E043_results_rev2.json"), ("E045", ["e045_run.py"], "E045_results.json"), ("E210", ["e210_run.py", "input_bundle.json", "new.json"], "results_E210.json"),
        ("E213", ["e213_run.py", "new.json"], "results_E213.json"), ("E214", ["e214_run.py", "new.json"], "results_E214.json")]
out = {}
for d, a, rf in JOBS:
    w = f"{root}/{d}"; old = json.load(open(f"{w}/{rf}")); before = {f: os.stat(f"{w}/{f}").st_mtime_ns for f in os.listdir(w)}
    rc, err = M.go([sys.executable] + a, w)
    new = [f for f in os.listdir(w) if f.endswith(".json") and not f.startswith("_") and before.get(f) != os.stat(f"{w}/{f}").st_mtime_ns]
    out[d] = M.NAME[min(M.same(old, json.load(open(f"{w}/{f}"))) for f in new)] if new else f"Did not run: {err}"
    print(d, out[d], new, err[:150], flush=True)
r = json.load(open(f"{M.LIVE}/E471/results_E471.json")); r["B"].update({k: v for k, v in out.items()}); r["pass3"] = out
t = list(r["B"].values()); r["counts_run2"] = r["counts"]; r["counts"] = {"census": len(t), "exact": t.count("Exact"), "within_0.1%": t.count("Same within 0.1%"), "different": t.count("Different"), "did_not_run": sum(x.startswith("Did not") for x in t)}
json.dump(r, open(f"{M.LIVE}/E471/results_E471.json", "w"), indent=1); print(r["counts"])
