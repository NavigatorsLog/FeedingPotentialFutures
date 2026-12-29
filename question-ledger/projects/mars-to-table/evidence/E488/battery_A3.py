"""E-488 A3: how long one ride-through battery really lasts. Inputs from E-348, E-380 and E-386."""
import json
usable, bus, shed_s, heater = 64.2, 156.4, 60, 0.281   # kWh a unit at end of life (E-348); kW whole bus before shedding (E-348); s before shedding (E-380); kW Mars bay heater, one a unit (E-348)
one = lambda kW: (usable - bus * shed_s / 3600) / (kW + heater)
both = lambda kW: (2 * usable - bus * shed_s / 3600) / (kW + 2 * heater)
r = {"control_E386_both_h": [round(both(47.7), 2), 2.63], "control_E380_one_h": [round(one(43.0), 2), 1.41], "one_unit_survival_47_7kW_h": round(one(47.7), 2), "one_unit_whole_bus_min": round(usable / bus * 60, 1), "as_first_printed_from_nameplate": {"survival_h": round(105.6 / 48, 2), "whole_bus_min": round(105.6 / bus * 60, 1)}}
r["controls_pass"] = all(abs(a - b) <= 0.03 for a, b in (r["control_E386_both_h"], r["control_E380_one_h"])); json.dump(r, open("results_battery_A3.json", "w"), indent=1); print(json.dumps(r, indent=1))
