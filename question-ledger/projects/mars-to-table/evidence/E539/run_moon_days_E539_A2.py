"""E-539, amendment A2: E-220's day-by-day reserve model, unchanged, with the light of E-539. Needs early inputs that are not public (box/). AI safety gate not yet passed; human review required (DR-25)."""
import json, subprocess, os
B = "/home/claude/e539w/box"; src = f"{B}/E216/results_E216.json"; keep = json.load(open(src)); T = json.load(open("tiers_E539_A1.json")); tie = json.load(open("results_E539_A1.json"))["tiers"]
def go():
    f = f"{B}/E220/results_E220.json"; os.path.exists(f) and os.remove(f)   # a run that stops must not leave the old file behind
    subprocess.run(["python3", "e220_sim.py", "results_E220.json"], cwd=f"{B}/E220", capture_output=True, text=True, check=True); return json.load(open(f"{B}/E220/results_E220.json"))
old = json.load(open("/home/claude/m2t_research/E220/results_E220.json")); c = go(); O = dict(control_same=c["dynamic_days"] == old["dynamic_days"], before=c["dynamic_days"], static_before=c["static_days"])
for name, lo in (("high_loads", True), ("low_loads", False)):
    k = {"paused": "paused_high" if lo else "paused_low", "avg_high": "robots_high" if lo else "robots_low"}
    P = {b: {q: [dict(light=v, days=None) for v in tie[b][k[q] + ("_freezers_on" if b == "mars" else "")]] for q in k} for b in ("moon", "mars")}
    for b in P:
        for q in P[b]:
            for t, u in zip(P[b][q], keep["P10"][b][q]): t["days"] = u["days"]
    json.dump({**keep, "P10": {**keep["P10"], **P}}, open(src, "w"))
    try: r = go()
    finally: json.dump(keep, open(src, "w"))
    O[name] = dict(day_by_day=r["dynamic_days"], constant_shortfall=r["static_days"])
go(); json.dump(O, open("results_moon_days_E539_A2.json", "w"), indent=1); print(json.dumps(O))
