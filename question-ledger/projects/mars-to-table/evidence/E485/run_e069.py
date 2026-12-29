"""E-485: E-069's power-free heater scripts (unchanged) on the refitted room split; control must reproduce E-375's stored files. AI safety gate not yet passed; human review required (DR-25)."""
import json, os, shutil, subprocess, sys
from build_leg import J, P, diff, count
R = "/home/claude/m2t_recovered/"; cur = {"growth": json.load(open("/home/claude/draw_build/E071/sizing_dr88.json"))["growth"], "_src": "E-375: E071/sizing_dr88.json growth (current room, DR-88)"}
def leg(name, e49):
    t = f"/tmp/e485_{name}"; shutil.rmtree(t, ignore_errors=True); os.makedirs(t + "/E069"); os.makedirs(t + "/E049")
    for s in ("e069_heat.py", "e069_explore.py", "e069_amend_a1.py", "sources_e069.json"): shutil.copy(R + "E069/" + s, t + "/E069")
    json.dump(cur, open(t + "/E069/sizing_e059.json", "w"), indent=1); json.dump(e49, open(t + "/E049/E049_results.json", "w"), indent=1); o = {}
    for s in ("heat", "explore", "amend_a1"):
        r = subprocess.run(["python3", f"e069_{s}.py", f"e069_{s}_out.json"], cwd=t + "/E069", capture_output=True, text=True); f = t + f"/E069/e069_{s}_out.json"
        if not os.path.exists(f): print(s, r.stderr[-300:]); continue
        o[s] = json.load(open(f))
    shutil.rmtree(t); return o
c = leg("ctrl", J("E340/E049_results_P10.json")); st = {s: (J(f"E375/P/E069/e069_{s}_out.json") if os.path.exists(P + f"E375/P/E069/e069_{s}_out.json") else json.load(open(f"/home/claude/draw_build/E375/P/E069/e069_{s}_out.json"))) for s in c}
n = leg("new", json.load(open("tables/E049.json"))); res = {}
for s in c: d = diff(c[s], st[s]); e = diff(n[s], st[s]); res[s] = dict(values=count(c[s]), control_differs=len(d), new_plan_changes=len(e), first=[list(map(str, x)) for x in e[:8]]); print(s, res[s]); json.dump(n[s], open(f"tables/e069_{s}.json", "w"), indent=1)
json.dump(res, open("results_e069.json", "w"), indent=1)
