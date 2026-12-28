"""E-471 recovery reruns. Usage: python3 run_E471.py. AI safety gate not yet passed; human review required (DR-25)."""
import json, os, re, shutil, subprocess, random, sys, copy
REC = "/home/claude/m2t_recovered"; LIVE = "/home/claude/m2t_research"; EV = "/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/evidence"
OUT = {"A": {}, "B": {}}
def same(a, b):
    """0 exact, 1 within 0.1%, 2 different"""
    if type(a) is bool or type(b) is bool or a is None or b is None or isinstance(a, str) or isinstance(b, str): return 0 if a == b and type(a) == type(b) else 2
    if isinstance(a, (int, float)) and isinstance(b, (int, float)): return 0 if a == b else (1 if abs(a - b) <= max(1e-9, 1e-3 * max(abs(a), abs(b))) else 2)
    if isinstance(a, dict) and isinstance(b, dict): return 2 if a.keys() != b.keys() else max([same(a[k], b[k]) for k in a] or [0])
    if isinstance(a, list) and isinstance(b, list): return 2 if len(a) != len(b) else max([same(x, y) for x, y in zip(a, b)] or [0])
    return 2
NAME = ["Exact", "Same within 0.1%", "Different"]
def go(cmd, cwd, env=None):
    try: p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=300, env=env)
    except subprocess.TimeoutExpired: return None, "over 300 s"
    return p.returncode, (p.stderr.strip().splitlines() or [""])[-1][:200]
def chain(food_kg):
    root = f"/tmp/e471_chain_{food_kg}"; shutil.rmtree(root, ignore_errors=True); os.makedirs(root)
    for e in ("E043", "E047", "E213", "E216"): shutil.copytree(f"{REC}/{e}", f"{root}/{e}")
    for e in ("E220", "E453", "E456", "E462"): shutil.copytree(f"{EV}/{e}", f"{root}/{e}")
    os.makedirs(f"{root}/E136"); os.makedirs(f"{root}/E200")
    json.dump({"_rebuilt": "E-471, from values quoted in E-220 frozen inputs; not the original file", "crew": 15, "earth_food_kg_per_person_day": food_kg}, open(f"{root}/E136/inputs_frozen.json", "w"), indent=1)
    json.dump({"_rebuilt": "E-471, from DR-36, E-220 frozen inputs and the E-200 rule; not the original file", "reserve_kg": 2000, "gap_d": 171.2, "margin_d": 30}, open(f"{root}/E200/inputs_frozen.json", "w"), indent=1)
    res = {}
    for e, script, rf in (("E220", "e220_sim.py", "results_E220.json"), ("E453", "run_E453.py", "results_E453.json"), ("E456", "run_E456.py", "results_E456.json"), ("E462", "run_E462.py", "results_E462.json")):
        d = f"{root}/{e}"; s = open(f"{d}/{script}").read().replace("/home/claude/m2t_research", root); open(f"{d}/{script}", "w").write(s)
        old = json.load(open(f"{d}/{rf}")); os.remove(f"{d}/{rf}")
        rc, err = go([sys.executable, script, rf], d)
        res[e] = NAME[same(old, json.load(open(f"{d}/{rf}")))] if os.path.exists(f"{d}/{rf}") else f"Did not run: {err}"
    return res
def candidates():
    for d in sorted(os.listdir(REC)):
        if not re.match(r"E\d{3}$", d) or int(d[1:]) >= 220: continue
        fs = os.listdir(f"{REC}/{d}")
        run = sorted(f for f in fs if re.match(r"e\d{3}.*_run.*\.py$", f)); res = sorted(f for f in fs if re.search(r"^(E\d{3}_)?results.*\.json$", f) and "upstream" not in f)
        if run and res: yield d, run, res
def census_one(d, run, res, bump=False):
    root = "/tmp/e471_census"; shutil.rmtree(root, ignore_errors=True); shutil.copytree(REC, root)
    w = f"{root}/{d}"; best = None; why = []
    if bump:
        def b(o): return {k: b(v) for k, v in o.items()} if isinstance(o, dict) else [b(v) for v in o] if isinstance(o, list) else o * 1.1 if isinstance(o, (int, float)) and not isinstance(o, bool) else o
        p = f"{w}/inputs_frozen.json"
        if not os.path.exists(p): return "no frozen inputs file"
        json.dump(b(json.load(open(p))), open(p, "w"))
    old = {f: json.load(open(f"{w}/{f}")) for f in res}
    for f in res: os.remove(f"{w}/{f}")
    for d2 in os.listdir(root):
        for f in os.listdir(f"{root}/{d2}") if os.path.isdir(f"{root}/{d2}") else []:
            if f.endswith(".py"):
                q = f"{root}/{d2}/{f}"; t = open(q, errors="replace").read(); u = t.replace("/home/claude/m2t_research", root).replace("/home/claude/m2t/", root + "/")
                if t != u: open(q, "w").write(u)
    for a, b, names in (("E044", "E032", "e032_copy"), ("E045", "E034", "e034_copy")):
        if d == a and not os.path.exists(f"{w}/{names}"): shutil.copytree(f"{root}/{b}", f"{w}/{names}")
    if d == "E045":
        for f in ("e044_run_A1.py", "explore_e044.py"):
            if not os.path.exists(f"{w}/{f}"): shutil.copy(f"{root}/E044/{f}", w)
    own = [s for s in run if s.startswith(d.lower())] or run
    for s in own:
        before = set(os.listdir(w)); args = {"E207": ["inputs_frozen.json", "results_E207.json"], "E210": ["input_bundle.json", "results_E210.json"]}.get(d, [res[-1]]); rc, err = go([sys.executable, s] + args, w)
        new = [f for f in os.listdir(w) if f.endswith(".json") and (f in old or f not in before)]
        for f in new:
            try: n = json.load(open(f"{w}/{f}"))
            except Exception: continue
            g = min(same(o, n) for o in old.values()); best = g if best is None else min(best, g)
        if rc != 0: why.append(f"{s}: {err}")
    return NAME[best] if best is not None else "Did not run: " + "; ".join(why or ["no results file written"])
def control_b1():
    root = "/tmp/e471_b1"; shutil.rmtree(root, ignore_errors=True); shutil.copytree(f"{EV}/E444", f"{root}/E444"); w = f"{root}/E444"
    old = {f: json.load(open(f"{w}/{f}")) for f in os.listdir(w) if f.startswith("results") and f.endswith(".json")}; g = {}
    for f in old: os.remove(f"{w}/{f}")
    for s in [f for f in os.listdir(w) if f.startswith("run_") and f.endswith(".py")]:
        t = open(f"{w}/{s}").read().replace("/home/claude/m2t_research", root); open(f"{w}/{s}", "w").write(t); g[s] = go([sys.executable, s], w)
    return {f: NAME[same(old[f], json.load(open(f"{w}/{f}")))] if os.path.exists(f"{w}/{f}") else f"Did not run: {g}" for f in old}
if __name__ == "__main__":
    r1 = json.load(open(f"{LIVE}/E471/results_E471_run1.json"))
    OUT["A"]["chain_1.8kg"] = chain(1.8); OUT["A"]["decoy_1.7kg"] = chain(1.7); OUT["B1_control"] = control_b1()
    print(json.dumps({"A": OUT["A"], "B1": OUT["B1_control"]}, indent=1), flush=True)
    for d, run, res in candidates():
        OUT["B"][d] = r1["B"][d] if r1["B"].get(d) == "Exact" else census_one(d, run, res)
        if r1["B"].get(d) != "Exact": print(d, OUT["B"][d], flush=True)
    OUT["B2_decoys_run1"] = r1["B2_decoys"]
    t = list(OUT["B"].values()); OUT["counts"] = {"census": len(t), "exact": t.count("Exact"), "within_0.1%": t.count("Same within 0.1%"), "different": t.count("Different"), "did_not_run": sum(x.startswith("Did not") for x in t)}
    OUT["counts_run1"] = r1["counts"]
    json.dump(OUT, open(f"{LIVE}/E471/results_E471.json", "w"), indent=1); print(OUT["counts"])
