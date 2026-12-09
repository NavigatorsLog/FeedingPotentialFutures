"""E-340 OI-263 roll-up: every reported habitat power total for the old (P9) and bigger (P10, DR-87) crop plans, one definition each, computed by the same code from the published result files."""
import json
R = "/home/claude/m2t_research"
J = lambda p: json.load(open(f"{R}/{p}"))
SRC = {
    "P9": dict(e049="E049/E049_results.json", e062="E071/e062_out.json", e058="E071/peaks_e058.json", e205="E205/results_E205.json",
               e150="E150/sens_al160.json", e151="E151/asdrawn_C.json", e177="E177/results_E177.json"),
    "P10": dict(e049="E340/E049_results_P10.json", e062="E340/e062_out_P10.json", e058="E340/peaks_P10.json", e205="E340/results_E205_P10.json",
                e150="E340/results_E150_P10_al.json", e151="E340/asdrawn_C_P10.json", e177="E340/results_E177_P10.json"),
}
ROWS = [
    ("avg_design", "Average design load, four growth rooms", "Daily average, every room at its design (nominal) draw", "Energy per sol, solar or fission sizing, heat rejection average"),
    ("avg_target", "Average target load, four growth rooms", "Daily average at the lower target draw (E-062)", "The floor the power plant must always cover"),
    ("commons", "Commons allowance", "Constant share for the commons module (E-049 R3)", "Commons feeder E-C1-01 base"),
    ("avg_connected", "Average connected load", "Average design plus commons", "Energy budget; matches E-205 average"),
    ("peak_design", "Peak design load, four growth rooms", "Every light in each room on at once (E-058 rule)", "Room converters and room panels"),
    ("peak_connected", "Peak connected load", "Peak design plus commons", "Worst case if light schedules are not staggered (D-100, D-200)"),
    ("sched_unstaggered", "Light-schedule peak, unstaggered", "Hour-by-hour schedule, all rooms start together (E-205 SA)", "Check on the peak connected figure"),
    ("sched_staggered", "Light-schedule peak, staggered (DR-82)", "Hour-by-hour with the DR-82 staggered starts", "Generation and storage sizing at the adopted schedule"),
    ("mdp01", "Main board MDP-01 load", "Peak lights, all non-lighting, harvest peaks (2.5 kW per room), galley at cap (E-150)", "Main bus, main breaker and feeder to MDP-01"),
    ("essential_bus", "Each essential bus (ESB)", "Sum of the four essential A feeders (E-151)", "ATS, essential bus breakers, backup feeders"),
    ("commons_feeder", "Commons feeder E-C1-01", "Commons allowance, galley at cap, added commons lights and fans (E-177 R2)", "E-C1-01 breaker and cable"),
]
def values(k):
    s = {n: J(p) for n, p in SRC[k].items()}
    A = s["e062"]["partA"]["totals"]; c = s["e049"]["rules"]["R3"]["commons_kW"]
    pk = sum(v["peak_design"] for v in s["e058"]["peaks"].values())
    return dict(avg_design=A["design"], avg_target=A["target"], commons=c, avg_connected=A["design"] + c, peak_design=pk, peak_connected=pk + c,
                sched_unstaggered=s["e205"]["SA"]["peak_kW"], sched_staggered=s["e205"]["SB_DR82"]["peak_kW"], mdp01=s["e150"]["MDP01"]["kW"],
                essential_bus=s["e151"]["options"]["C_as_drawn"]["runs"]["MDP-01 to ATS-01"]["kW"], commons_feeder=s["e177"]["R2"]["E-C1-01"]["kW"])
V = {k: values(k) for k in SRC}
out = {"sources": SRC, "rows": [dict(key=r[0], name=r[1], definition=r[2], sizes=r[3], P9_kW=round(V["P9"][r[0]], 2), P10_kW=round(V["P10"][r[0]], 2),
       change_kW=round(V["P10"][r[0]] - V["P9"][r[0]], 2)) for r in ROWS]}
# self-checks: the published P9 figures this table must agree with
chk = {"peak_connected_P9_vs_peaks_e058": abs(V["P9"]["peak_connected"] - J("E071/peaks_e058.json")["peak_connected"]) < 1e-9,
       "avg_connected_vs_E205_avg_P9": abs(V["P9"]["avg_connected"] - J("E205/results_E205.json")["SA"]["avg_kW"]) < 0.05,
       "avg_connected_vs_E205_avg_P10": abs(V["P10"]["avg_connected"] - J("E340/results_E205_P10.json")["SA"]["avg_kW"]) < 0.05,
       "unstaggered_vs_peak_connected_P9": abs(V["P9"]["sched_unstaggered"] - V["P9"]["peak_connected"]) < 0.1,
       "unstaggered_vs_peak_connected_P10": abs(V["P10"]["sched_unstaggered"] - V["P10"]["peak_connected"]) < 0.1}
out["checks"] = chk; out["PASS"] = all(chk.values())
json.dump(out, open("rollup_OI263.json", "w"), indent=1)
L = ["| Total | What it is | P9 (kW) | P10 (kW) | Change | What it sizes |", "|---|---|---|---|---|---|"]
for r in out["rows"]: L.append(f"| {r['name']} | {r['definition']} | {r['P9_kW']:.1f} | {r['P10_kW']:.1f} | {r['change_kW']:+.1f} | {r['sizes']} |")
open("rollup_OI263_table.md", "w").write("\n".join(L) + "\n")
print("\n".join(L)); print(chk, out["PASS"])
