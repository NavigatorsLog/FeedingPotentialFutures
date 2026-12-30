"""E-532. Usage: python3 run_E532.py results_E532.json   AI safety gate not yet passed; human review required (DR-25)."""
import json, math, sys, os
I = json.load(open(os.path.dirname(os.path.abspath(__file__)) + "/inputs_E532.json")); v = lambda k: I[k]["v"]; R3 = ("G2", "G3", "G4"); o = {}
T, D, H = v("trays_a_sol"), v("one_way_m"), v("hatches_one_way"); lo, em = v("walk_loaded_m_s"), v("walk_empty_m_s")
rt0 = {r: (D[r] / lo + D[r] / em + 2 * H[r] * v("hatch_old_s")) / 60 for r in R3}; o["control"] = dict(round_trip={r: round(x, 2) for r, x in rt0.items()}, total=round(sum(rt0[r] * T[r] for r in R3), 1)); o["control"]["ok"] = all(abs(rt0[r] - v("sheet_round_trip_min")[r]) < .01 for r in R3) and abs(o["control"]["total"] - v("sheet_total_min")) <= .2
L = v("load_unload_min_a_tray")
rt1 = {r: (2 * D[r] / lo + 2 * H[r] * v("hatch_s")) / 60 for r in R3}; rt2 = {r: (2 * D[r] / lo + 2 * H[r] * (v("hatch_s") + v("hatch_cart_extra_s"))) / 60 for r in R3}
n = I["cart"]["trays"]; row = I["row"]["trays"]
# trips to swap one full row: old trays out first, new ones back as they are ready (one load is always at the robot)
trips1 = row + 1; trips2 = math.ceil(row / n) + 1
w1 = {r: T[r] * (rt1[r] * trips1 / row + L) for r in R3}; w2 = {r: T[r] * (rt2[r] * trips2 / row + L) for r in R3}
c = I["cart"]; under = c["decks_m"][1] - c["deck_thick_m"] - c["decks_m"][0] - I["tray"]["h"]; tall = max(v("plant_height_m").values()); top = c["decks_m"][1] + I["tray"]["h"] + tall; m = c["kg"] + n * I["tray"]["kg"]; roll = .03
push = {w: round(m * g * (math.sin(math.atan(v("ramp"))) + roll)) for w, g in v("g").items()}; crest = c["l"] / 2 * math.tan(math.atan(v("ramp")) / 2)
o["cart"] = dict(room_under_top_deck_m=round(under, 2), tallest_plant_m=tall, height_loaded_m=round(top, 2), loaded_kg=m, push_on_ramp_N=push, ground_clearance_needed_mm=round(1000 * crest), corridor_left_m=round(v("corridor_m") - c["w"], 2), trips_a_row=trips2)
clear = (c["l"] + 1.04) / lo; o["clear_of_a_door_s"] = round(clear, 1); t5 = clear <= 10
o["decoy_deck_040"] = round(c["decks_m"][1] - c["deck_thick_m"] - .40 - I["tray"]["h"], 2) < tall
fit2 = under >= tall - 1e-9 and top <= v("door_m")[1] and c["w"] <= v("door_m")[0] - .2 and push["mars"] <= v("push_limit_N") and c["decks_m"][0] >= crest and v("corridor_m") - c["w"] >= v("escape_way_m")
h1, h2 = sum(w1.values()), sum(w2.values()); K = v("crew_hour_worth_kg"); A = sum(T.values()); mind = v("robot_minding_h_a_room"); one, four = v("cell_kg")["one shared"], v("cell_kg")["one a room"]; hand = [A * q / 60 for q in v("hand_min_a_tray")]
W = {"W1 one tray in the hands": dict(T1=True, T2=True, T3=trips1 - row <= 1, T4=h1 <= v("allowance_min"), T5=True, carry_min=round(h1, 1), crew_h=[round(mind + h1 / 60, 2)] * 2, kg=one),
     "W2 hand cart, four trays": dict(T1=True, T2=fit2, T3=n <= I["row"]["other_lifts"], T4=h2 <= v("allowance_min"), T5=t5, carry_min=round(h2, 1), crew_h=[round(mind + h2 / 60, 2)] * 2, kg=[x + c["kg"] for x in one]),
     "W3 by hand in the room": dict(T1=True, T2=True, T3=True, T4=True, T5=True, carry_min=0, crew_h=[round(x, 2) for x in hand], kg=[60, 120]),
     "W4 a robot in every room": dict(T1=True, T2=True, T3=True, T4=True, T5=True, carry_min=0, crew_h=[round(4 * mind, 2)] * 2, kg=four)}
for k, w in W.items(): w["passes"] = all(w[t] for t in ("T1", "T2", "T3", "T4", "T5")); w["worth_kg"] = [round(w["kg"][i] + K * w["crew_h"][i]) for i in (0, 1)]
o["ways"] = W; o["round_trip_min"] = dict(by_hand={r: round(x, 2) for r, x in rt1.items()}, cart={r: round(x, 2) for r, x in rt2.items()}); o["by_room_min_a_sol"] = dict(by_hand={r: round(x, 1) for r, x in w1.items()}, cart={r: round(x, 1) for r, x in w2.items()})
P = {k: w for k, w in W.items() if w["passes"]}; o["lowest"] = min(P, key=lambda k: sum(P[k]["worth_kg"])); o["lowest_with_one_robot_kept"] = min((k for k in P if k[:2] in ("W1", "W2")), key=lambda k: sum(P[k]["worth_kg"])); o["hand_minutes_where_robot_pays"] = [round(60 * (W["W2 hand cart, four trays"]["worth_kg"][i] - (60, 120)[i]) / K / A, 1) for i in (0, 1)]
json.dump(o, open(sys.argv[1], "w"), indent=1); print(json.dumps(o, indent=0))
