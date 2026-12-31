"""E-550 inputs, each number with its source. AI safety gate not yet passed; human review required (DR-25)."""
import json
I = {
 "note": "E-550 inputs. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Written before the freeze.",
 "coils": {"v": {"habitat loop": [5, 3, 3], "emergency loop": [2, 1, 2]}, "src": "D-206 note 6, D-205 (16 units), E-168, E-169: by corridor piece"},
 "coil_kW": {"v": [0.54, 0.37, 0.31], "src": "E-169 table: what one unit takes away with water of 17 C at cabin pressure, by corridor piece"},
 "coil_box_m": {"v": [0.70, 0.30, 0.24], "src": "the unit as the 3D model draws it; maker's range is 0.22 m high (E-168)"},
 "coil_rise_K": {"v": 6, "src": "D-321 note 3, as for the rooms"},
 "cp_water": {"v": 4180, "src": "textbook"}, "cp_glycol": {"v": 3600, "src": "CL: a third to a half propylene glycol in water at about 17 C; D-330 names glycol"},
 "branch_od_mm": {"v": 12.7, "src": "smallest tube of D-805"}, "branch_wall_mm": {"v": 0.89, "src": "D-805"}, "branch_foam_mm": {"v": 10, "src": "E-544 inputs, E-529"},
 "speed_most": {"v": 1.5, "src": "E-544 inputs"},
 "mains": {"v": {"CW-SP-01": [-0.205, 0.4], "CW-SP-02": [-0.205, -0.4], "CW-EM-01": [-0.19, 0.56], "CW-EM-02": [-0.19, -0.56]}, "src": "places_E544.json: height above the room floor and side, metres"},
 "mains_reach_x": {"v": {"CW-SP": [0, 22.9], "CW-EM": [5.0, 26.1]}, "src": "places_E544.json"},
 "gaps": {"v": {"between": 0.010, "leaf": 0.020, "headroom": 2.03, "reach": [0.30, 1.81], "reach_side": 0.60, "way": 0.711}, "src": "inputs_E544.json, unchanged"},
 "galley_water": {"v": ["SAN-C1", "DW-C1", "HWS-C1", "CO-C1", "HW-C1", "PL-C1"], "src": "D-512 (sink, dishwasher, hand-wash sink, oven with steam, hot water dispenser, wet peeler), D-511 (grey water from PL-C1, SAN-C1, DW-C1)"},
 "galley_drains": {"v": ["SAN-C1", "DW-C1", "HWS-C1", "CO-C1", "PL-C1"], "src": "D-511; the oven has a drain (SRC-500); the dispenser has none"},
 "supply_od_mm": {"v": 12.7, "src": "D-301: galley supply 1/2 in"},
 "drain_od_mm": {"v": 38.1, "src": "the oven asks for a 40 mm drain (SRC-500, Rational); next tube of D-805 [CL]"},
 "drain_slope": {"v": 0.0208, "src": "SRC-499: 1/4 inch a foot for pipe up to 2 1/2 in (plumbing code, table 704.1)"},
 "drain_peak_L_s": {"v": 0.42, "src": "SRC-500: most waste water of a combi oven, 0.11 US gal a second (a bigger model of the same maker, so on the high side)"},
 "manning_n": {"v": 0.012, "src": "CL: smooth metal or plastic drain, handbook value 0.009 to 0.013"},
 "gravity": {"v": {"Moon": 1.62, "Mars": 3.71, "Earth": 9.81}, "src": "D-405"},
 "air_gap_mm": {"v": 25, "src": "D-301 note 5 (Food Code)"},
 "water_L_sol": {"v": {"DW-C1": 84, "all": 154}, "src": "D-300, D-301, E-187, E-488"},
 "cabin": {"v": {"T_most": 27, "RH_most": 60, "coil_water": 17}, "src": "D-310 crew limits; E-167"},
 "phone_triangles": {"v": 600000, "src": "E-528"}
}
json.dump(I, open("inputs_E550.json", "w"), indent=1); print(len(I))
