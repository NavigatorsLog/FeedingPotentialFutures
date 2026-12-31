"""E-551 inputs, each number with its source. AI safety gate not yet passed; human review required (DR-25)."""
import json
IN = .0254
I = {
 "note": "E-551 inputs. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Written before the freeze.",
 "openings_m": {"v": {"our door": [1.02, 2.032], "NASA port": [40 * IN, 60 * IN], "NASA rover port": [40 * IN, 40 * IN], "docking standard, round": [0.80, 0.80]}, "src": "D-404; SRC-501 and SRC-502 (Common Habitat papers: 40 by 60 in and 40 by 40 in); D-800, E-139 (800 mm passage)"},
 "hand_room_m": {"v": 0.025, "src": "E-139: 50 mm less than the opening, half on each side"},
 "loads_m": {"v": {
   "person, stooping": [0.53, 1.40], "stretcher with a person, handed through": [0.65, 0.40], "grow tray": [0.55, 0.20], "supply cart": [0.60, 0.90], "tray cart, empty": [0.62, 1.10],
   "fire water bottle, 80 L": [0.27, 0.27], "breathing set": [0.40, 0.30], "freeze-water panel": [0.50, 0.04], "corridor cooler": [0.30, 0.24], "commons cooler FCU-C1": [1.30, 0.70],
   "oven": [0.655, 0.567], "cooker hob": [0.40, 0.70], "cold store": [0.70, 0.80], "mixer": [0.49, 0.60], "dishwasher": [0.60, 0.61], "peeler": [0.435, 0.635], "grain mill": [0.50, 0.50], "spare door leaf": [1.09, 0.10], "waste water tank TK-WW-C1": [0.60, 0.60]},
  "src": "E-139 (shoulders 0.53, tray, supply cart 0.6 x 0.9); E-480 (stretcher 0.65 wide; height of a loaded stretcher 0.40 [CL]; stooping height 1.40 [CL]); D-415 (tray cart, deck 1.28 x 0.62, handle at 1.10 [CL]); E-541 (80 L bottle, 0.27 across [CL]); E-423 (panel 0.5 x 1.2 x 0.04); 3D model (coolers, tank); D-512 (galley machines: footprint, carried upright); D-404 (leaf). The two smaller sizes of each thing"},
 "adapter_lines": {"v": {"air": [2, 6.0], "coolant": [1, 0.5], "drinking water": [1, 0.5], "waste water": [1, 3.0], "oxygen, high pressure": [1, 0.5], "data": [4, 0.5]}, "src": "SRC-501: lines through the adapter, inches. Air: four 6 in, two there and two back. Coolant, water, waste: two connectors each, taken as one there and one back or one in use and one spare [CL]"},
 "adapter_power": {"v": {"cables_a_pole": 5, "cable_od_in": 1.33, "largest_conductor_kcmil": 1000}, "src": "SRC-501: two 4 in connectors with five insulated cables of 1.33 in each. A bare conductor of 1000 kcmil is 1.15 in across (handbook), so with its insulation no bigger one fits [CL]"},
 "adapter_none": {"v": ["carbon dioxide", "commons exhaust"], "src": "SRC-501 lists no such line"},
 "speeds": {"v": {"air": 5.0, "water": 2.0}, "src": "E-544 inputs (E-165, E-406; E-167)"},
 "full_base": {"v": {"air_m3_h": 1164, "heat_kW": 315.2, "power_A": 2349, "conductors_a_pole_500kcmil": 16, "water_kg_d": 485, "waste_L_d": 201, "oxygen_kg_d": 10, "co2_kg_h": 3.7}, "src": "D-417, D-100 note 4, D-205, D-610 (IR-13, IR-10, IR-08)"},
 "early_base": {"v": {"rooms": ["G1", "G2", "C1"], "power_kW": [28.0, 25.9, 17.6], "volts": 152, "air_m3_h": 670}, "src": "E-530 (4 people: G1 and G2); D-205 panels; D-310 (commons at a meal, the largest single need)"},
 "coolant": {"v": {"rise_K": 6, "cp": 4180}, "src": "D-321 note 3"},
 "people": {"v": {"our crew": 15, "early crew": 4, "MPH": 2, "Common Habitat": 8, "NASA surface habitat": 2}, "src": "DR-29; E-530; SRC-503 (MPH paper); SRC-502; SRC-504"},
 "stay_days": {"v": {"our Moon": 171, "our Mars": 514, "MPH": 30, "Common Habitat": [370, 624]}, "src": "DR-29, E-464; NASA release of 2026-12-08 (SRC-174); SRC-502"}
}
json.dump(I, open("inputs_E551.json", "w"), indent=1); print(len(I))
