"""E-564: the planted faults of A4. Each must be refused. AI safety gate not yet passed; human review required (DR-25)."""
import json, copy, subprocess, re
Y = json.load(open("lay_G1.json")); R = {}
def save(y, n): json.dump(y, open(f"plant_{n}_G1.json", "w"))
def judge(n): o = subprocess.run(["python3", "judge564.py", "/tmp/dl_563s", f"/tmp/pl_{n}.json", f"plant_{n}_", "G1"], capture_output=True, text=True).stdout.splitlines(); return o
y = copy.deepcopy(Y)   # a riser 150 mm into its rack
for t in y["tubes"]:
    if t["id"] == "B riser left inner 6.2 feed": t["P"] = [[p[0], p[1], p[2] - .150] for p in t["P"]]
save(y, "riser"); y = copy.deepcopy(Y)   # a clamp 60 mm off its post
for h in y["holds"]:
    if h["id"] == "B riser left inner 6.2 1.2": h["c"][2] += .060
save(y, "clamp"); y = copy.deepcopy(Y)   # a valve behind the middle of a rack (the first one, at x = 2.985, stood in the middle of a rack half a metre deep: a hand reaches there)
q = next(p for p in y["parts"] if p["id"] == "B riser left inner 6.2 feed valve"); q["id"] = "planted valve"; q["a"] = [-3.40, .692, -3.8]; q["b"] = [-3.40, .748, -3.8]; y["parts"] = [q]; y["joints"] = []
save(y, "valve"); y = copy.deepcopy(Y)   # a riser without clamps
y["holds"] = [h for h in y["holds"] if not h["id"].startswith("B riser left inner")]; save(y, "loose")
y = copy.deepcopy(Y); y["holds"] = [h for h in y["holds"] if not h["id"].startswith("B main")]; save(y, "mains")   # the mains of B without hangers (added after the riser without clamps was not refused)
for n in ("riser", "clamp"): R[n] = [l.strip()[:200] for l in judge(n)][:8]; print(n, R[n][0], [l for l in R[n][1:] if "left inner 6.2" in l][:2], flush=True)
o = subprocess.run(["python3", "frame564.py", "plant_loose_G1.json", "/tmp/pl_f.json"], capture_output=True, text=True).stdout.splitlines(); R["loose"] = o[:3]; print("loose", o[0][:300])
o = subprocess.run(["python3", "frame564.py", "plant_mains_G1.json", "/tmp/pl_f.json"], capture_output=True, text=True).stdout.splitlines(); R["mains"] = o[:3]; print("mains", o[0][:300])
json.dump(R, open("planted_E564.json", "w"), indent=1)
