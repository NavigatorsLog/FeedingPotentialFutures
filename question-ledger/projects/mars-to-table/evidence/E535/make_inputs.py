import json, hashlib
h=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest()
I={"note":"E-535 inputs, written 2026-12-30 before the plan was frozen and before any run. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's own choices.",
"model":{"v":{"sim_E534_A1.py":h('/home/claude/e534w/sim_E534_A1.py'),"inputs_E534.json":h('/home/claude/e534w/inputs_E534.json')},"src":"E-534: its rough world W2, its calendars' rules and its repaired rule F*, unchanged"},
"unit":{"v":{"kg_CO2_h":.054,"W":240,"kg_low":15,"kg_high":50},"src":"NASA Kennedy CO2 freezer: about 0.054 kg an hour for each small cryocooler at the best cycle time, at least two in parallel, about 240 W each (TFAWS 2018 talk, 'ISRU CO2 Freezer'). Weight with filter, chiller, box and share of piping is a guess [CL]; for scale, the whole MOXIE box weighs 15 kg and takes in 55 g of Mars air an hour (PMC9432831 for the flow)"},
"chiller_share":{"v":.25,"src":"[CL] extra power for the outdoor chiller, valves and control"},
"rough":{"v":{"capacity":[.7,1.],"stops_per_year":1.,"stop_d":30},"src":"[CL] dust, cold and thin air cut the flow; one stop of a month a year, as for the burner in E-534"},
"runs_below":{"v":.9,"src":"[CL] the intake runs whenever the store is under nine tenths, people there or not"},
"mars_air":{"v":{"CO2":.951,"N2":.0259,"Ar":.0194,"O2":.00161,"CO":.00058},"src":"Curiosity, yearly means at Gale crater (Trainer et al. 2019; CO as given by Eos and NASA)"},
"carry_over":{"v":{"freezer":.01,"compressor":1.},"src":"[CL] share of the other gases that comes in with the CO2: a freezer lets them blow past and is flushed before it warms; a plain compressor brings in everything"},
"CO_limit_mg_m3":{"v":17.,"src":"15 ppm at sea level for 30 to 1,000 days (National Academies, SMAC volume 5, table 8-4), which is 17 mg in a cubic metre; no scrubber is counted"},
"air_m3":{"v":{"first phase":2339,"whole base":3903},"src":"E-484 results"},
"pressure_kPa":{"v":56.5,"src":"NASA exploration atmosphere, as in every room table"},
"power":{"v":{"three units, net kW":274.8,"share":.01},"src":"E-178 inputs: 91.6 kW net a unit, one of four out; 1% [CL]"},
"earth_food":{"v":1.8,"src":"kg a person a day (E-471, from E-136)"},
"tank_per_kg":{"v":.7,"src":"mass register M-10: 0.20 to 0.78 t of tank for 287 to 300 kg; the light end"},
"worth":{"v":{"mars_food_gain":.10,"moon_ratio":1.25},"src":"[CL]"},
"sets":{"v":{"size on":"the 75 Mars calendars of E-534's set A","C":{"site":"Mars","seed":2534,"n":300},"D":{"site":"Moon","seed":3534,"n":300}},"src":"[CL] C and D are drawn only after the size is chosen and written down"}}
json.dump(I,open('inputs_E535.json','w'),indent=1)
