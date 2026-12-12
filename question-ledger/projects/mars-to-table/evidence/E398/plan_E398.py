"""E-398: TP-29 run-plan arithmetic: calendar length by bench size, stop sessions and channel counts. Usage: python3 plan_E398.py"""
import json
I = json.load(open("inputs_E398.json")); cyc = I["cycle_d"]
slot = {c: I["seedling_d"] + d + I["turnaround_d"] for c, d in cyc.items()}
def schedule(cap):
    per = cap // I["channels_per_crop"]; crops = sorted(slot, key=slot.get, reverse=True); waves = [crops[i:i + per] for i in range(0, len(crops), per)]
    return dict(crops_at_once=per, waves=[[c for c in w] for w in waves], days=sum(max(slot[c] for c in w) for w in waves))
R = {"slot_days": slot, "schedules": {str(c): schedule(c) for c in I["bench_options"]}}
R["channels_one_campaign"] = I["channels_per_crop"] * len(cyc); R["with_reserve"] = round(R["channels_one_campaign"] * (1 + I["extension_reserve_frac"]))
R["stop_sessions_one_campaign"] = I["stop_events_per_crop"] * len(cyc); R["overnight_hours_one_campaign"] = R["stop_sessions_one_campaign"] * I["session_h"]
R["lettuce_shakedown_days"] = slot["lettuce"]
for c, s in R["schedules"].items(): s["months"] = round(s["days"] / 30.4, 1); s["two_campaigns_months"] = round(2 * s["days"] / 30.4, 1)
R["C1_ok"] = R["channels_one_campaign"] == 312   # control: TP-29's own count reproduced
json.dump(R, open("results_E398.json", "w"), indent=1); print(json.dumps(R, indent=1))
