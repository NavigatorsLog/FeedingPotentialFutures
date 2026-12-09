"""E-344 chain runner: run an original script in a small workspace with a given inputs dict; return its output."""
import json, os, shutil, subprocess, hashlib
R = "/home/claude/m2t_research"
def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()
def run(study, inputs, out_name=None):
    w = f"/tmp/e344_{study}"; shutil.rmtree(w, ignore_errors=True); os.makedirs(w)
    script = f"{study.lower()}_run.py"; shutil.copy(f"{R}/{study}/{script}", w)
    assert sha(f"{w}/{script}") == sha(f"{R}/{study}/{script}")
    json.dump(inputs, open(f"{w}/inputs_frozen.json", "w"), indent=1)
    args = ["python3", script] + ([out_name] if out_name else [])
    r = subprocess.run(args, cwd=w, capture_output=True, text=True)
    assert r.returncode == 0, (study, r.stderr[-800:])
    f = out_name or f"results_{study}.json"
    o = json.load(open(f"{w}/{f}")); shutil.rmtree(w); return o
def frozen(study): return json.load(open(f"{R}/{study}/inputs_frozen.json"))
def published(study): return json.load(open(f"{R}/{study}/results_{study}.json"))
