"""Inputs of E-558 and E-559, each with its source. AI safety gate not yet passed; human review required (DR-25)."""
import json
I = {"_about": "E-558: what holds the corridor's lines, and can they move with heat (OI-636, OI-425, HOLD 75). E-559: signs in the commons. [CL] marks Claude's choices.",
"span_mm_to_m": {"v": [[12.7, 1.0], [22, 1.2], [32, 1.5], [38, 2.0], [57, 2.7], [75, 3.0], [76.1, 3.5], [102, 3.5]], "src": "SRC-515: STAUFF table of clamp spacing by outside diameter; its rows above 88.9 mm were not read, 3.5 kept for 101.6"},
"wall_mm": {"v": {"12.7": .71, "19.05": 1.24, "25.4": .71, "31.8": .71, "38.1": .71, "50.8": .71, "76.2": .89, "101.6": .89}, "src": "D-805 (0.71 to 0.89)"}, "wall_fire_mm": {"v": {"25.4": 1.65, "19.05": 1.24}, "src": "D-805, E-541"},
"foam_mm": {"v": {"big": 14, "mid": 13, "small": 10}, "src": "services.json: radius drawn less the pipe of D-417 and D-420"},
"metal": {"v": {"Ti-2": {"E_GPa": 105, "alpha": 8.6e-6, "S_MPa": 115, "rho": 4510}, "316L": {"E_GPa": 193, "alpha": 16e-6, "S_MPa": 115, "rho": 8000}}, "src": "usual handbook values, S as in ASME B31.3 at room temperature (16.7 ksi), not looked up again; metals by service from D-805"},
"metal_of": {"v": {"SV-CW": "Ti-2", "SV-EM": "Ti-2", "CD-SP": "Ti-2", "WM-SP": "Ti-2", "W": "316L", "CO2": "316L", "WW": "316L", "NS": "Ti-2"}, "src": "D-805"},
"shell": {"v": {"alpha": 23e-6, "T_build": 22}, "src": "aluminium-lithium 2195, usual handbook value; built at 22 degC [CL]"},
"cases_degC": {"v": {"running": {"shell": 22, "SV-CW blue": 4, "SV-CW teal": 15, "SV-EM": 30, "other": 22}, "warm corridor": {"shell": 30, "SV-CW blue": 4, "SV-CW teal": 15, "SV-EM": 30, "other": 30}, "no power": {"shell": -61, "SV-CW blue": -61, "SV-CW teal": -61, "SV-EM": -61, "other": -61}}, "src": "4 degC D-321, 15 D-331 and E-553 on the emergency side; warm return and glycol [CL]; no power: E-541's own sum of the corridor carried to the hours that E-506 asks, 100 h on the Moon (-40) and 11.5 h on Mars (-61), pipes empty by then"},
"stress_range": {"v": {"f": 1.0, "rule": "1.25 Sc + 0.25 Sh"}, "src": "ASME B31.3, 302.3.5 and 319 (SRC-516)"}, "elbow": {"v": {"R_over_D": 1.5}, "src": "[CL] bends of 1.5 diameters; flexibility 1.65/h and stress factor 0.9/h^(2/3), B31.3 Appendix D"},
"wall_force_max_N": {"v": 2000, "src": "[CL] a line may push a wall plate no harder than two people lean on it; the strength of the plates is open (OI-581)"},
"sag_max_mm": {"v": 5, "src": "[CL] pipe full of water, Earth twin"},
"seal_leak_kg_day": {"v": .023, "src": "[CL] a tenth of the planning limit of 0.23 kg a day for a vessel (OI-586, E-484)"},
"leak_each_g_day": {"v": {"welded or bellows": 0, "face seal, metal groove": .05, "cable plug, glass seal": .01, "duct flange, two rings": .5}, "src": "[CL] planning values, no maker read; SRC-372 gives 2 to 230 g a day for whole modules"},
"cooler_sound_dBA": {"v": {"D15": [31, 43, 50], "D24": [30, 45, 52], "D28": [30, 44, 51]}, "src": "SRC-517: Panasonic, sound power at super-low, medium, super-high"},
"noise": {"v": {"limit_NC": 50, "limit_dBA": 57, "sleep_NC": 40, "fans_in_duct_dB": [10, 50, 10], "room_absorb_m2": [10, 25]}, "src": "OI-151, NASA-STD-3001: NC-50; NC-50 taken as about 57 dB(A) [CL]; flow noise in a straight duct Lw = 10 + 50 log v + 10 log A (usual rule); absorption of a piece of corridor [CL]"},
"bend": {"v": {"K_used": .30, "K_gore5_r15": .24, "K_gore3_r15": .42}, "src": "E-544 inputs; round elbows of 1.5 diameters in five or three pieces, usual handbook values, not looked up again"},
"cables_m": {"v": {"E-G1-03": [29.5, 31.3], "E-G2-03": [19.1, 17.5], "E-G3-01": [19.1, 20.8], "E-G4-02": [24.3, 23.6], "E-G4-03": [8.6, 8.6], "E-C1-03": [29.5, 29.0]}, "src": "E-544, weights_E544.json: D-205's route, the way in the model with the same 5 m and 20%"},
"clamp_kg": {"v": {"12.7": .05, "25.4": .09, "38.1": .14, "50.8": .2, "76.2": .33, "101.6": .5}, "src": "[CL] aluminium halves with a PTFE bush, two screws, foot of 30 to 60 mm"},
"bellows_kg": {"v": {"12.7": .25, "25.4": .4, "38.1": .7, "101.6": 2.2}, "src": "[CL] welded metal bellows between pipe and wall sleeve"},
"signs": {"v": {"share": .8}, "src": "E-547 rule C"}}
json.dump(I, open("inputs_E558.json", "w"), indent=1, ensure_ascii=False); print(len(I))
