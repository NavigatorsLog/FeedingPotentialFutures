"""E-549 inputs, written before the freeze (DR-136). AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices."""
import json
I={
"note":"E-549 inputs. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Written before the freeze.",
"set_bar":{"v":62,"src":"E-541 results_E541_A4.json set_bar; D-621 table 4"},
"nozzle_bar":{"v":50,"src":"E-541 R1: 40 bar with a quarter more"},
"nozzle_max_bar":{"v":70,"src":"SRC-460, maker sheet"},
"K":{"v":1.92,"src":"SRC-460: litres a minute per root bar"},
"K_cellar":{"v":4.55,"src":"D-621: 32.2 L a minute at 50 bar in the cellar, so 32.2 / 50**0.5"},
"open_few":{"v":2,"src":"E-538, E-541"},
"open_many":{"v":9,"src":"SRC-461, E-541"},
"fittings":{"v":1.5,"src":"E-541: drawn length times 1.5 for bends, tees and valves"},
"rough_mm":{"v":0.002,"src":"E-541: drawn tube"},
"pipes":{"big":{"od_mm":25.4,"wall_mm":1.65},"small":{"od_mm":19.05,"wall_mm":1.24},"src":"E-541, D-805"},
"rho_ti":{"v":4510,"src":"E-529"},
"joints_extra":{"v":0.4,"src":"E-529, E-541"},
"nozzles":{"growth_room":33,"commons_floor":8,"mushroom":1,"repair":1,"hood":3,"cellar":4,"corridor_piece":3,"lookout":1,"all":159,"src":"D-621 table 5; 4 x 33 + 8 + 1 + 1 + 3 + 4 + 9 + 1 = 159"},
"nozzle_places":{"file":"evidence/E541/places_built.json","src":"E-541, the 33 places in a growth room"},
"meet_mm":{"v":5,"src":"CL: two drawn runs are joined if the end of one is at most 5 mm from the middle line of the other"},
"gaps":{"between_mm":10,"leaf_mm":20,"plate_metal_mm":25,"headroom_m":2.03,"way_m":0.711,"src":"inputs_E544.json, used as they are"},
"corridor":{"liner_r":1.62,"axis_y":1.275,"plate_r":1.27,"plate_z":1.929,"src":"inputs_E544.json, D-404"},
"room":{"liner_r":3.699,"src":"G.LINER and G.AXIS of the 3D model, D-400"},
"doors":{"C1":[4.35,-1],"G1":[4.35,1],"G2":[13.05,-1],"G3":[13.05,1],"G4":[21.75,-1],"src":"D-400"},
"remedies_in_order":["the cross line of a growth room in 25.4 mm","a second feed at the other end of that line","set pressure up to 66 bar"],
}
json.dump(I,open("inputs_E549.json","w"),indent=1)
