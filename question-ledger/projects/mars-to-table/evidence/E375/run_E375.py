"""E-375: control, leg G (current room) and leg P (current room + bigger crop plan) of E-069's heat and explore scripts (unchanged)."""
import json, os, shutil, subprocess, hashlib
R = "/home/claude/m2t_research"
for f, h in (("E069/e069_heat.py", "32278bb213a51644"), ("E069/e069_explore.py", "c43bec8f8192432b")): assert hashlib.sha256(open(f"{R}/{f}", "rb").read()).hexdigest()[:16] == h
def leg(name, sizing, e049):
    shutil.rmtree(name, ignore_errors=True); os.makedirs(f"{name}/E069"); os.makedirs(f"{name}/E049")
    for s in ("e069_heat.py", "e069_explore.py", "sources_e069.json"): shutil.copy(f"{R}/E069/{s}", f"{name}/E069")
    json.dump(sizing, open(f"{name}/E069/sizing_e059.json", "w"), indent=1); shutil.copy(e049, f"{name}/E049/E049_results.json")
    r = subprocess.run(["python3", "e069_heat.py", "e069_heat_out.json"], cwd=f"{name}/E069", capture_output=True, text=True); assert r.returncode == 0 or "OverflowError" in r.stderr, r.stderr   # the published script writes its output, then its summary print overflows on an infinite mass (as in E-069; e069_explore catches the same)
    subprocess.run(["python3", "e069_explore.py", "e069_explore_out.json"], cwd=f"{name}/E069", check=True, stdout=subprocess.DEVNULL)
leg("ctrl", json.load(open(f"{R}/E069/sizing_e059.json")), f"{R}/E049/E049_results.json")
cur = {"growth": json.load(open(f"{R}/E071/sizing_dr88.json"))["growth"], "_src": "E-375: E071/sizing_dr88.json growth (current room, DR-88)"}
leg("G", cur, f"{R}/E049/E049_results.json")
leg("P", cur, f"{R}/E340/E049_results_P10.json")
same = lambda a, b: json.dumps(json.load(open(a)), sort_keys=True) == json.dumps(json.load(open(b)), sort_keys=True)
print(json.dumps({"ctrl_heat": same("ctrl/E069/e069_heat_out.json", f"{R}/E069/e069_heat_out.json"), "ctrl_explore": same("ctrl/E069/e069_explore_out.json", f"{R}/E069/e069_explore_out.json")}))
