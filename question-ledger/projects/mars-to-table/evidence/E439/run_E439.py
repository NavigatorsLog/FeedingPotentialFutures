"""E-439 run: TP-36 schedule check. AI safety gate not yet passed; human review required (DR-25)."""
import json
I = json.load(open("inputs_E439.json")); v = lambda k: I[k]["v"]; R = v("run_days")
def gens(gen_days):
    t, n, ev = 0, 0, []
    while t + gen_days <= R:
        ev.append(("sow", t)); t += gen_days; n += 1; ev.append(("seed ready", t))
    return n, ev
out = {}
for case, idx in (("fast", 0), ("slow", 1)):
    sp, ev_sp = gens(v("speed_gen_days")[idx]); fu, ev_fu = gens(v("full_gen_days")[idx])
    le = R // v("lettuce_days"); ev_le = [("sow+harvest", 28 * k) for k in range(le + 1)]
    out[case] = {"speed_generations": sp, "full_harvests": fu, "lettuce_harvests": le,
                 "events": {"speed": ev_sp, "full": ev_fu, "lettuce": ev_le}}
exp = v("e438_per_run")
r1 = all(out[c]["speed_generations"] == exp["speed"] and out[c]["full_harvests"] == exp["full"] and out[c]["lettuce_harvests"] == exp["lettuce"] for c in out)
days = sorted({d for c in out.values() for evs in c["events"].values() for _, d in evs})
on_window = [d for d in days if (d // 28) % 2 == 0]   # crew present days 0-27, 56-83, 112-139 under alternating stays
r3 = gens(v("speed_gen_days_4wk")[1])[0]
ctl = gens(v("full_gen_days")[0])[0]
res = {"R1_pass": r1, "counts": {c: {k: out[c][k] for k in ("speed_generations", "full_harvests", "lettuce_harvests")} for c in out},
       "event_days": days, "R2_events": len(days), "R2_outside_alternating_28d_stays": [d for d in days if d not in on_window],
       "R3_4wk_generations": r3, "control_full_only": ctl, "control_pass": ctl == 1,
       "slow_schedule": out["slow"]["events"]}
json.dump(res, open("results_E439.json", "w"), indent=1); print(json.dumps({k: res[k] for k in res if k != "slow_schedule"}, indent=1)); print(res["slow_schedule"])
