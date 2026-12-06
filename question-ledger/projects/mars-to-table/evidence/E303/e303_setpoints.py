"""E-303: low-O2 alarm and trip by E-192's rules on the 0.1-point grid (frozen)."""
import json, math
ERR = 0.1; TRIP_GAP = 0.5; Pm = 56.5e3/133.322
floor_pct = 100/(Pm-47)*100          # escape floor (DR-93), percent O2
def setp(normal_min):
    alarm = math.floor((normal_min - ERR)*10 + 1e-9)/10      # at least one error below normal, on the grid
    trip = round(alarm - TRIP_GAP, 1)
    return {"normal_min": normal_min, "alarm": alarm, "trip": trip,
            "trip_minus_err_above_floor": trip - ERR > floor_pct, "apart": round(alarm - trip, 2) >= ERR}
out = {"escape_floor_pct": round(floor_pct, 2),
       "control": {"growth": setp(33.7), "spine": setp(33.8)},
       "commons": setp(33.706)}
c = out["control"]
out["control_pass"] = (c["growth"]["alarm"], c["growth"]["trip"]) == (33.6, 33.1) and (c["spine"]["alarm"], c["spine"]["trip"]) == (33.7, 33.2)
json.dump(out, open("e303_setpoints.json", "w"), indent=1); print(json.dumps(out, indent=1))
