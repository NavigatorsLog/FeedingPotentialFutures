"""E-444 run. AI safety gate not yet passed; human review required (DR-25)."""
import json
I = json.load(open("inputs_E444.json")); v = lambda k: I[k]["v"]
def system_state(s):
    if s["data_age_h"] > 24 or s.get("blackout"): return "UNKNOWN"
    rooms = ["RED" if r is None else r for r in s["rooms"]]
    if any(x == "RED" for x in s["shared"].values()) or rooms.count("RED") >= 2 or s["food_days"] < s["food_red_days"]: return "RED"
    amber = rooms.count("RED") == 1 or any(x == "AMBER" for x in s["shared"].values()) or "AMBER" in rooms
    if s["crew_present"] and s["food_flat_days"] > 7: amber = True
    return "AMBER" if amber else "GREEN"
base = {"data_age_h": 2, "rooms": ["GREEN"] * v("rooms"), "shared": {k: "GREEN" for k in ("power", "water", "nutrient", "residue", "heater_gas", "harvest_cell")},
        "food_days": 300, "food_red_days": 60, "crew_present": True, "food_flat_days": 1}
def mod(**k):
    t = json.loads(json.dumps(base)); t.update(k); return t
cases = {"healthy": (base, "GREEN"), "one_room_lights": (mod(rooms=["RED", "GREEN", "GREEN", "GREEN"]), "AMBER"),
         "two_rooms": (mod(rooms=["RED", "RED", "GREEN", "GREEN"]), "RED"), "power_bus": (mod(shared=dict(base["shared"], power="RED")), "RED"),
         "stale": (mod(data_age_h=120), "UNKNOWN"), "mars_blackout": (mod(blackout=True), "UNKNOWN"),
         "decoy_stuck_food_counter": (mod(food_flat_days=30), "AMBER"), "decoy_silent_room": (mod(rooms=[None, "GREEN", "GREEN", "GREEN"]), "AMBER")}
p1 = {k: {"got": system_state(s), "expected": e, "ok": system_state(s) == e} for k, (s, e) in cases.items()}
r0, f0 = v("reserve_kg_pp_full"), v("grown_share_full")
res_pp = lambda f: r0 * f / f0
mm = I["mars_mission"]; transit = (mm["total_d"] - mm["near_mars_d"]) / 2; gw = v("green_window_d"); lead = v("preplant_lead_d")
tiers = {}
for name, t in v("tiers").items():
    tiers[name] = {"reserve_kg_pp": round(res_pp(t["share"]), 1), "reserve_total_kg": {"without": 0, "with": round(res_pp(t["share"]) * t["crew"])}}
cases2 = {
 "Moon T1-T3 and full Moon": {"state_at_launch_predicts_arrival": True, "go_without_reserve_requires": "GREEN for 14 days before launch and a camera check; a last check before landing"},
 "Mars full design": {"transit_d": transit, "state_at_launch_predicts_arrival": False,
   "go_without_reserve_requires": f"farm planted and running uncrewed at least {int(transit + gw)} days before crew arrival (transit {int(transit)} d + {gw} d GREEN), against E-047's pre-planting lead of {lead[0]} to {lead[1]} d",
   "lead_gap_d": [int(transit + gw - lead[1]), int(transit + gw - lead[0])],
   "blackout_note": f"a {v('mars_blackout_d')[0]} to {v('mars_blackout_d')[1]} day conjunction blackout during the stay leaves the state UNKNOWN; UNKNOWN is never read as GREEN"},
 "Earth twin": {"state_at_launch_predicts_arrival": True, "go_without_reserve_requires": "no crew life depends on it; the rule is run as training"}}
res = {"part1": p1, "part1_pass": all(x["ok"] for x in p1.values()), "tiers": tiers, "control_full_33": abs(res_pp(f0) - 33) < 1e-9, "part2": cases2}
json.dump(res, open("results_E444.json", "w"), indent=1); print(json.dumps(res, indent=1))
