"""E-143 derived (not preregistered): E-132 A1 variant masses with the E-143 catalog gantry and elevator masses substituted; nothing else changed."""
import json
R = json.load(open("results_E143.json")); A = json.load(open("../E132/results_E132_A1.json"))["variants"]
g = [R["M1"]["low"]["total"], R["M1"]["high"]["total"]]; e = R["M2"]["each_kg"]; crop = 334.8
kg = {"base": [4 * (g[0] + 6 * 60 + 8 * e[0] + 60 + 100 + 30), 4 * (g[1] + 6 * 120 + 8 * e[1] + 100 + 200 + 60)],
      "L": [4 * (g[0] + 8 * e[0] + 60 + 100 + 30), 4 * (g[1] + 8 * e[1] + 100 + 200 + 60)],
      "S": [g[0] + 4 * 8 * e[0] + 60 + 100 + 30, g[1] + 4 * 8 * e[1] + 100 + 200 + 60]}
out = {v: dict(kg=[round(x) for x in kg[v]], kg_per_m2=[round(x / crop, 2) for x in kg[v]], within_2895=[x <= 2895 for x in kg[v]], mars_pays=[x / crop <= 10 for x in kg[v]],
               moon_pays=[x / crop <= 28 for x in kg[v]], crew_h_per_day_4_rooms=A[v]["crew_h_per_day_4_rooms"], e132_kg=A[v]["kg"]) for v in kg}
json.dump(out, open("variants_E143.json", "w"), indent=1); print(json.dumps(out, indent=1))
