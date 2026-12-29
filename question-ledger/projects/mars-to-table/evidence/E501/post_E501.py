"""Sums that follow E-501's pick: whole base, bed soil, days. Usage: python3 post_E501.py out.json"""
import json, math, sys
r = json.load(open("results_E501.json")); p = r["ways"]["P-P 5 MPa 0.15 m"]; d, s = p["deck"], p["sole"]; o = r["others_m2"]; R = 3.85
rooms = p["mass_t"]; other = (o["commons_top"] * d["kg_m2"] + o["commons_bed"] * s["kg_m2"] + o["spine_top"] * d["kg_m2"]) / 1000
F = lambda x: (x * math.sqrt(R * R - x * x) + R * R * math.asin(x / R)) / 2; a = 2 * (R * 1.5 - (F(3) - F(1.5))); v1 = a * (2 * 13.67 + 12.67) * 1.1; v = a * (4 * 13.67 + 12.67) * 1.1
out = dict(rooms_t=rooms, commons_and_spine_t=round(other, 2), base_t=[round(rooms, 1), round(rooms + other, 1)], moon_total_t=[round(224.5 + rooms, 1), round(251.6 + rooms + other, 1)], bed_soil_m3=dict(phase1=round(v1), base=round(v)), bed_soil_days_8_diggers=round(v1 * 1.5 / (8 * 1.35), 1), build_days_middle=269 + round(v1 * 1.5 / (8 * 1.35)), posts_per_room=round(r["area_m2"]["top_per_room"] + r["area_m2"]["bed_per_room"]), bed_height_m=round(R - math.sqrt(R * R - 9), 2))
json.dump(out, open(sys.argv[1], "w"), indent=1); print(out); print(d, s, {k: v for k, v in p["rooms"].items()})
