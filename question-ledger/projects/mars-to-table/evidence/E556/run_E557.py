"""E-557: the small loads in E-539's own sum. python3 run_E557.py DRAWINGS_DIR OUT.json   AI safety gate not yet passed; human review required (DR-25)."""
import json, sys
J = json.load(open("inputs_E556.json")); W = json.load(open("results_E556_A3.json")); SRC = open("run_E539_A1.py").read(); d, outp = sys.argv[1:3]
END = SRC.index("json.dump(O, open(") if "json.dump(O, open(" in SRC else len(SRC)
def run(change, drawings):
    sys.argv = ["x", drawings]; s = SRC[:END]
    s = s.replace('I = json.load(open("inputs_E539.json")); O = {}', 'I = json.load(open("inputs_E539.json")); O = {}; CHANGE(I)'); s = s.replace("^(BASE|PWR-HAB", "^(SL-SP|BASE|PWR-HAB"); g = {"CHANGE": change}; exec(compile(s, "E539", "exec"), g); return g["O"]
def nothing(I): pass
def add(I):
    n = {k: [v[0], v[1], v[2]] for k, v in J["new_loads_kW"]["v"].items()}; n["six dampers of the corridor's air openings"] = [W["winner"]["W_hold"] / 1e3, 6 * J["actuator"]["v"]["W_run"] / 1e3, "E-556"]
    I["new_always_kW"].update(n); I["moon_only_always_kW"]["dust lock fan"] = [0., 0., "now in the lock of both worlds"]
old = json.load(open("/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/evidence/E539/results_E539_A1.json")); c = run(nothing, d); n = run(add, d); R = {}
same = lambda a, b: json.dumps(a, sort_keys=True) == json.dumps(b, sort_keys=True); R["control"] = {k: same(c[k], old[k]) for k in ("tiers", "new_always_kW", "total", "R3", "R4")}; R["names"] = dict(count=n["R1"]["names"], without=n["R1"]["without"], decoy=n["R1"]["decoy_caught"])
R["added_kW"] = {b: [round(n["new_always_kW"][b][i] - c["new_always_kW"][b][i], 3) for i in (0, 1)] for b in ("moon", "mars")}
R["worst_hour"] = {b: dict(before=round(c["R3"][b]["worst_hour"], 2), after=round(n["R3"][b]["worst_hour"], 2), limit=round(n["R3"][b]["limit_95"], 2), ok=n["R3"][b]["ok_95"], burst=round(n["R3"][b]["with_burst"], 2), burst_limit=round(n["R3"][b]["limit_100"], 2), burst_ok=n["R3"][b]["ok_100"]) for b in ("moon", "mars")}
R["average_total"] = {b: dict(before=[round(x, 1) for x in c["total"][b]["average"]], after=[round(x, 1) for x in n["total"][b]["average"]]) for b in ("moon", "mars")}
mv = {b: {k: [round(100 * (y - x), 2) for x, y in zip(c["tiers"][b][k], n["tiers"][b][k])] for k in c["tiers"][b]} for b in ("moon", "mars")}; R["light_moves_points"] = mv; R["most_moved"] = max(abs(x) for b in mv.values() for v in b.values() for x in v)
R["rules"] = {"1 names": not R["names"]["without"] and R["names"]["decoy"], "2 worst hour": all(x["ok"] and x["burst_ok"] for x in R["worst_hour"].values()), "3 light": R["most_moved"] < J["redraw_points"]["v"], "4 printed totals same": all([round(a) for a in x["before"]] == [round(a) for a in x["after"]] for x in R["average_total"].values())}
json.dump(R, open(outp, "w"), indent=1); print(json.dumps(R, indent=0))
