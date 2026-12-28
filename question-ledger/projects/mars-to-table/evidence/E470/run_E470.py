"""E-470 rerun check. Usage: python3 run_E470.py. AI safety gate not yet passed; human review required (DR-25)."""
import json, os, re, glob, random, shutil, subprocess
REPO = "/home/claude/feedingpotentialfutures"; HERE = "/home/claude/m2t_research/E470"
IN = json.load(open(f"{HERE}/inputs_E470.json")); v = lambda k: IN[k]["v"]
cat = json.load(open(f"{REPO}/{v('catalog')}".split(",")[0]))
exps = [r[0] for r in cat["Experiments"]["rows"]]
folders = {}
for root in v("evidence_roots"):
    for d in glob.glob(f"{REPO}/{root}/E[0-9][0-9][0-9]"):
        folders.setdefault(os.path.basename(d), []).append(d)
REF = re.compile(r"(?:m2t_research|\{R\}|\{ROOT\})/(E\d{3})(?:/([\w.\-]+))?")
def refs(py):
    s = open(py, encoding="utf-8", errors="replace").read()
    return {(m.group(1), m.group(2)) for m in REF.finditer(s)}
def has(folder, fname):
    for d in folders.get(folder, []):
        if fname is None or os.path.exists(os.path.join(d, fname)): return True
    return False
def classify(eid):
    f = "E" + eid.split("-")[1]
    if f not in folders: return "N", [], []
    pys = [p for d in folders[f] for p in glob.glob(f"{d}/*.py")]
    if not pys: return "D", [], []
    miss = sorted({f"{a}/{b or ''}" for p in pys for a, b in refs(p) if not has(a, b)})
    return ("C" if miss else "A"), miss, pys
res = {e: dict(zip(("cls", "missing", "scripts"), classify(e))) for e in exps}
counts = {k: sum(1 for x in res.values() if x["cls"] == k) for k in "ACDN"}
missing_folders = sorted({m.split("/")[0] for x in res.values() for m in x["missing"]})
# decoy D1
os.makedirs(f"{HERE}/decoy/E999", exist_ok=True)
open(f"{HERE}/decoy/E999/run_E999.py", "w").write('R="/home/claude/m2t_research"\nopen(f"{R}/E998/not_there.json")\n')
folders_saved = dict(folders); folders["E999"] = [f"{HERE}/decoy/E999"]
d1 = classify("E-999"); folders = folders_saved
# C2: the E-453 chain
c2 = res.get("E-453", {}); c2_pass = c2.get("cls") == "C" and any(m.split("/")[0] in v("known_missing") for m in c2.get("missing", []))
# C1: reruns in a scratch copy of every evidence folder at /home/claude/m2t_research
pool = sorted(e for e, x in res.items() if x["cls"] == "A")
sample = random.Random(v("seed")).sample(pool, min(v("rerun_sample"), len(pool)))
reruns = {}
for e in sample:
    f = "E" + e.split("-")[1]
    scratch = "/home/claude/m2t_research"
    needed = {f} | {a for p in res[e]["scripts"] for a, b in refs(p)}
    for n in needed:
        for d in folders.get(n, []):
            dst = f"{scratch}/{n}"
            if os.path.exists(dst): shutil.rmtree(dst)
            shutil.copytree(d, dst)
    before = {os.path.basename(p): json.load(open(p)) for p in glob.glob(f"{scratch}/{f}/results*.json")}
    outs = []
    for p in sorted(glob.glob(f"{scratch}/{f}/run_*.py")) or sorted(glob.glob(f"{scratch}/{f}/*.py"))[:1]:
        try:
            cp = subprocess.run(["python3", p], cwd=f"{scratch}/{f}", capture_output=True, text=True, timeout=v("rerun_timeout_s"))
            outs.append((os.path.basename(p), cp.returncode, cp.stderr[-300:]))
        except subprocess.TimeoutExpired:
            outs.append((os.path.basename(p), "timeout", ""))
    after = {os.path.basename(p): json.load(open(p)) for p in glob.glob(f"{scratch}/{f}/results*.json")}
    same = bool(before) and all(after.get(k) == val for k, val in before.items())
    reruns[e] = {"runs": outs, "results_files": sorted(before), "reproduced": same and all(o[1] == 0 for o in outs)}
r = {"counts": counts, "total": len(exps), "missing_folders": missing_folders,
     "C_list": {e: x["missing"] for e, x in res.items() if x["cls"] == "C"},
     "A_list": pool, "D_count_detail": [e for e, x in res.items() if x["cls"] == "D"][:400],
     "first_with_evidence": next((e for e in exps if res[e]["cls"] != "N"), None),
     "C1_sample": sample, "C1_reruns": reruns, "C1_reproduced": sum(1 for x in reruns.values() if x["reproduced"]),
     "C2_pass": c2_pass, "C2_E453": c2, "D1_pass": d1[0] == "C",
     "P1_right": counts["A"] < len(exps) / 2, "P2_right": sum(1 for x in reruns.values() if x["reproduced"]) >= 4}
json.dump(r, open(f"{HERE}/results_E470.json", "w"), indent=1)
print(json.dumps({k: r[k] for k in ("counts", "total", "missing_folders", "first_with_evidence", "C1_sample", "C1_reproduced", "C2_pass", "D1_pass", "P1_right", "P2_right")}, indent=1))
