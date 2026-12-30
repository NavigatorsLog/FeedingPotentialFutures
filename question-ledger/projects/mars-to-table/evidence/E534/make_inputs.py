import json, hashlib
A1 = open('/home/claude/e530w/a1_E530.py','rb').read(); R0 = open('/home/claude/e530w/run_E530.py','rb').read()
I = {"note": "E-534 inputs, written 2026-12-30 before the plan was frozen and before any run. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's own choices.",
 "rule_under_test": {"v": {"a1_E530.py": hashlib.sha256(A1).hexdigest(), "run_E530.py": hashlib.sha256(R0).hexdigest()}, "src": "E-530 amendment A1: 'Forecast, calendar' (DR-221), its beliefs unchanged: plants at the flat planned rate, wheat 56 g O2 per m2 a day, waste back after 37 days over 7 days, every person's whole breath into the rooms, sow only if the store stays above a quarter"},
 "crop_model_2": {"v": {
   "wheat": dict(ppf=1597.22, tQ=33, tM=62, C={0:95488.,1:1068.6,6:15.977,10:.3419,11:.00019733,15:-.00019076}),
   "white_potato": dict(ppf=648.15, tQ=75, tM=132, C={0:657730.,1:8562.6,11:.042749,12:8.8437e-7,16:-1.7905e-5}),
   "sweet_potato": dict(ppf=432.1, tQ=121, tM=120, C={0:1207000.,1:4948.4,6:4.2978,20:4.0109e-7,22:2.0193e-12}),
   "peanut": dict(ppf=625., tQ=65, tM=110, C={0:3748700.,1:2920.,4:9.4008e-8,5:-18840.,6:23.912,10:51.256,15:-.05963,16:5.518e-6,20:2.5969e-5}),
   "dry_bean": dict(ppf=555.55, tQ=42, tM=63, C={0:290410.,1:1559.4,6:15.84,11:.006112,17:-3.7409e-9,24:9.6484e-19}),
   "lettuce": dict(ppf=295.14, tQ=31, tM=30, C={1:10289.,2:-3.7018,4:3.6648e-7,6:1.7571,8:2.3127e-6,10:1.876}),
   "tomato": dict(ppf=625., tQ=56, tM=80, C={0:627740.,1:3172.4,6:24.281,10:.44686,11:.0056276,16:-3.069e-6})},
   "src": "NASA's modified energy cascade model as coded in BioSim (server/simulation/food/*.java, the copy used in E-284 and E-514); time to a closed canopy from its polynomial at 1,200 ppm CO2; pepper takes tomato's curve and kale lettuce's [CL]. Only the shape over a crop's life is used; its life total stays the project's own rate"},
 "canopy": {"v": {"A_max": .93, "q_end_share": .2}, "src": "BioSim: canopy takes up to 0.93 of the light; quantum yield falls from its plateau after tQ to CQY_min at maturity, 0.01 to 0.02 of about 0.05 to 0.1, taken as a fifth [CL]"},
 "eva": {"v": {"h_per_person_week": [0, 24], "kcal_h": 234, "MJ_per_kg_O2": 14.2, "RQ": .92}, "src": "up to 24 h of outside work a person a week: NASA evidence report on EVA injury 2021 (NTRS 20220004017); Apollo mean 234 kcal/h over all lunar surface work (NTRS 19910001262, from its reference 7); energy per kg of oxygen 20.3 kJ per litre [CL, textbook]; RQ as E-526"},
 "suit_vents": {"v": True, "src": "the rapid cycle amine bed planned for the exploration suit gives up its CO2 to vacuum, so it is not recovered (NTRS 20250004031). E-019 listed 'leaks/EVA ignored'; no later record counts it"},
 "worlds": {"v": {
   "W0": "as the rule believes",
   "W1": "second crop model: uptake follows each crop's growth curve, same life total",
   "W2": dict(wheat_growth=[.8, 1.6], other_growth=[.8, 1.25], breath=[.9, 1.1], eva_h_week=[0, 24], waste_lag_d=[14, 75], burned_share=[.70, .95], burner_stops_per_year=1., burner_stop_d=30, burner_max_kg_d_factor=1.5)},
   "src": "wheat: 45 to 90 g O2 per m2 a day against the planned 56; measured stands gave 78 to 129 (E-522), so the range leans to more; others, breath, lag, burned share, stops and burner size [CL]; planned burned share 0.85 and lag 37 d from E-526"},
 "calendars": {"v": {
   "Moon": dict(landings=[4, 8], people=[3, 4, 5, 6], stay_d=[90, 220], gap_d=[43, 200], cap=15),
   "Mars": dict(crews=[2, 3], people=[4, 15], stay_d=[480, 550], gap_d=780),
   "upsets": dict(cancelled=.10, late=.15, late_d=[5, 60], fewer=.10, longer=.10, longer_d=[3, 20], leaves_early=.05)},
   "src": "pace and stays spread around E-530's (171 d, 43 to 182 d apart, 514 d, 780 d); chances of upsets [CL]; Mars crews are never late, they come at the window or not at all, and cannot leave early (E-464)"},
 "sets": {"v": {"A": dict(seed=534, n=150), "B": dict(seed=1534, n=300)}, "src": "[CL] half Moon, half Mars; B is drawn only after any repaired rule is frozen"},
 "pass_rule": {"v": dict(import_kg=100, lost_share=.05, lower_bound=.90, confidence=.95), "src": "E-530's V2 and V3 for one calendar; the share of calendars and its one-sided exact bound [CL]"},
 "thumb_m2_per_person": {"v": 25, "src": "[CL] from E-530's means: 121 m2 for four people, 141 for six, 216 for eight, 276 for twelve, 288 for fifteen, so 19 to 30 m2 each"},
 "better_by": {"v": .05, "src": "[CL] the forecast must feed people at least 5% more than the rule of thumb to be worth its trouble"},
 "crew_time": {"v": {"trays_per_m2": 1080/355.3, "nominal_h": 90, "conservative_h": 45, "cook_nominal_h_15": 32.8125, "cook_conservative_h_15": 26.25, "processing_h_per_kg": 5.9675/82.9411485}, "src": "E-407 inputs (REQ-007, E-016, E-015, SRC-206); its central task times and scaling are read from E407/inputs_E407.json; the two food specialists' hours, cooking scaled by the people there [CL]"},
 "dim": {"v": {"below_share": .25, "least_light": .54}, "src": "candidate repair: lights dimmed evenly in step with the store under a quarter, never under 54%, the share Moon load-shed plan v8 already uses with two reactors out [CL]"}}
json.dump(I, open('inputs_E534.json','w'), indent=1); print('ok')
