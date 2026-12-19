"""E-428 run (OI-550). AI safety gate not yet passed; human review required (DR-25)."""
import json, math
I = json.load(open("inputs_E428.json")); A = I["assumptions"]; R = I["rooms"]["v"]; wk = 7
media = {str(d): round(R*A["media_change_min_per_room"]/60*wk/d, 2) for d in A["media_interval_days"]}
cdf = round(R*A["cd_filter_min_per_room_month"]/60*12/52, 2)
swaps = math.ceil(I["stay_days"]["v"]*24/A["cd_uv_life_h"]) - 1
cduv = round(R*swaps*A["cd_uv_swap_h"]/(I["stay_days"]["v"]/7), 2)
ub06 = {"low": round(media["90"]+cdf+cduv, 2), "high": round(media["30"]+cdf+cduv, 2)}
gauge = round(I["banks"]["v"]*A["gauge_read_min_per_bank_sol"]/60*wk, 2)
t = I["test_path_h"]["v"]; a = I["allowance_h"]["v"]
cases = {
 "in_force_UB06_already_inside": t,
 "in_force_UB06_added": [round(t+ub06["low"],2), round(t+ub06["high"],2)],
 "all_boundary_as_crop_UB06_added": [round(t+ub06["low"]+I["ub01_h"]["v"]+gauge,2), round(t+ub06["high"]+I["ub01_h"]["v"]+gauge,2)]}
out = {"UB06": {"media_h_wk_by_interval_days": media, "cd_filter_h_wk": cdf, "cd_uv_swaps_per_room_per_stay": swaps, "cd_uv_h_wk": cduv, "total_h_wk": ub06},
 "UB07": {"gauge_h_wk": gauge, "refill_h_per_event": I["tank_swap_h"]["v"], "refill_rate": "not known"},
 "plant_care_h_wk": cases, "over_allowance": {k: (round(v-a,2) if not isinstance(v,list) else [round(x-a,2) for x in v]) for k,v in cases.items()}}
json.dump(out, open("results_E428.json","w"), indent=1); print(json.dumps(out, indent=1))
