"""E-530 inputs, written before the freeze (DR-136). [CL] = Claude's own estimate. AI safety gate not yet passed; human review required (DR-25)."""
import json
S=lambda v,src:{"v":v,"src":src}
I={"note":"E-530: planting that follows the crew. Carbon model, crop areas, rates and waste of E-526 (run_E526.py, unchanged).",
"stay_d":S({"Moon":171,"Mars":514},"DR-29; E-464"),
"gap_d":S({"Moon NASA pace":182,"Moon for fifteen":43,"Mars window":780},"one crewed landing about every six months (project note Mission_crew_numbers, HSMD-400 and Space Foundation); 171 days over four landings; E-464"),
"store_kg":S({"G1, G2":114,"with G3 or G4":370},"E-526, E-486"),
"rooms_for":S({"4":["G1","G2"],"8":["G1","G2","G3"],"12":["G1","G2","G3","G4"]},"scoping sums in the project note [CL]"),
"lag_d":S(37,"E-526: straw dried, stored and burned before its carbon is back; 2 also tried"),
"kcal_d_full":S({"white_potato":5724.2,"sweet_potato":5126.2,"peanut":1020.6,"dry_bean":899.1,"lettuce":57.8,"pepper":181.4,"kale":110.3,"wheat":11322.7},"E-514 params_p10.json, full crop plan"),
"need_kcal":S(3134.3,"E-514: one person a day, outside work included"),
"garden_share_planned":S(.527,"E-514: 24,794 of 15 x 3,134 kcal a day, mushrooms included"),
"toilet_CO2":S(.06,"[CL] 32 g dry solids a person a day (BVAD), half of it carbon, if burned"),
"scraps_CO2":S(.05,"[CL] 5% of about 0.65 kg dry food, 45% carbon, if digested or burned"),
"floor_share":S(.25,"[CL] the careful plan stops sowing when the store is under a quarter"),
"wheat_rate":S([56,78],"E-526: today's plan, and the low end of measured wheat"),
"upset_import_kg":S(100,"[CL] about what one spare bottle rack holds"),
"lost_share":S(.05,"[CL]"),
"schedules":{
 "Moon A: 4 people every 182 d":[[0,171,4],[182,353,4],[364,535,4],[546,717,4]],
 "Moon B: a landing of 4 every 86 d":[[86*i,86*i+171,4] for i in range(8)],
 "Moon C: a landing every 43 d, up to 15":[[43*i,43*i+171,4 if i%4<3 else 3] for i in range(16)],
 "Mars A: 4, then 8, then 15":[[0,514,4],[780,1294,8],[1560,2074,15]],
 "Mars B: 6, then 12, then 15":[[0,514,6],[780,1294,12],[1560,2074,15]],
 "Fifteen from day 0":[[0,720,15]]},
"upsets":{
 "second landing 43 d late":{"of":"Moon C: a landing every 43 d, up to 15","change":{"1":[86,214,4]}},
 "second landing cancelled":{"of":"Moon C: a landing every 43 d, up to 15","change":{"1":None}},
 "two landings in a row cancelled":{"of":"Moon C: a landing every 43 d, up to 15","change":{"4":None,"5":None}},
 "second crew cancelled, base empty":{"of":"Moon A: 4 people every 182 d","change":{"1":None}},
 "Mars crew of 8 comes as 4":{"of":"Mars A: 4, then 8, then 15","change":{"1":[780,1294,4]}},
 "handover: old crew stays 10 d longer":{"of":"Moon B: a landing of 4 every 86 d","change":{"0":[0,181,4]}}}}
json.dump(I,open("inputs_E530.json","w"),indent=1); print("ok")
