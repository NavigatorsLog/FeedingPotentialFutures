"""E-449: what an AI garden assistant must save to close OI-543, both readings. AI safety gate not yet passed; human review required (DR-25)."""
import json
I = json.load(open("inputs_E449.json")); v = lambda k: I[k]["v"]
al, dc, L3 = v("allowance_h"), v("daily_check_h"), v("L3_saving_h")
gap = [round(x - al, 2) for x in v("plant_care_in_force_h")]
res = {"gap_in_force_h": gap, "share_of_daily_check_needed": [round(g / dc, 3) for g in gap],
       "if_L3_validated_in_force_h": [round(x - L3, 2) for x in v("plant_care_in_force_h")],
       "if_L3_validated_all_crop_h": [round(x - L3, 2) for x in v("plant_care_all_crop_h")],
       "credit_before_test_h": 0.0,
       "control_E421_42_6": abs(48.64 - L3 - 42.64) < 0.01}
json.dump(res, open("results_E449.json", "w"), indent=1); print(json.dumps(res))
