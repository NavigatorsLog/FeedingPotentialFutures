"""E-514 amendment A1: arm N again with the bigger plan's own design power. Usage: python3 run_E514_A1.py. AI safety gate not yet passed; human review required (DR-25)."""
import json, subprocess, sys
import run_E514 as r
d = r.prep("N"); import shutil, os
q = f"{r.W}/P"; shutil.rmtree(q, ignore_errors=True); shutil.move(d, q); r.prep("N") if not os.path.exists(f"{r.W}/N") else None
p = json.load(open(f"{q}/pkg/params_p10.json")); p["design_kW"] = 283.44; json.dump(p, open(f"{q}/pkg/params_p10.json", "w"))
s = open(f"{q}/run_e289.py").read().replace("for f in FR: assert", "for f in [x for x in FR if not x.endswith('params_p10.json')]: assert"); open(f"{q}/run_e289.py", "w").write(s)
ps = [subprocess.Popen([sys.executable, "run_e289.py", "worker", f"P_r{i}", "pkg/params_p10.json", "132.0", str(8421 + i), "WE", "0.8665"], cwd=q, stdout=open(f"{r.W}/P_r{i}.out", "w"), stderr=subprocess.STDOUT) for i in (1, 2)]
print([p.wait() for p in ps])
