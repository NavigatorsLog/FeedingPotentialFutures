"""E-541: writes inputs_E541.json. Every number has its source beside it (DR-136). AI safety gate not yet passed; human review required (DR-25)."""
import json
D = lambda v, src: dict(v=v, src=src)
I = dict(note="E-541 inputs. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Written BEFORE the freeze (DR-136).")
I["cabin"] = dict(kPa=D(56.5, "REQ-011, D-310"), relief_kPa=D(73.0, "D-611, D-620 note 4"), room_C=D(20.0, "E-506"), fire_kPa=D(4.9, "E-540: 20 kW fire, five minutes"))
I["drop"] = dict(goal_um=D(50, "D-611: mean about 30 um, the size proven at 34% oxygen; NASA's prototype aims at 10 to 50 um (SRC-457); 50 is the top of that range"),
 high=dict(bar=[40, 80], um=35, src="Thesis, Sauter mean diameter in the order of 35 um at 40 to 80 bar, by configuration 35 to 85 (SRC-458)"),
 low=dict(bar=[3, 7, 12], um=[171, 151, 138], src="GW M5 low-pressure nozzle, volume median (SRC-459)"),
 margin=D(1.25, "CL: nozzle at least a quarter above the lowest pressure measured"))
I["nozzle"] = dict(K=D(1.92, "iCO mist nozzle data sheet: K 1.92, at most 70 bar, 57 degC, 200 g (SRC-460)"), spacing_m=D(4.0, "SRC-460: 4 x 4 m grid"), wall_m=D(2.0, "SRC-460: at most 2 m from a wall"), apart_m=D(2.0, "SRC-460: at least 2 m apart"), kg=D(.2, "SRC-460"), max_bar=D(70, "SRC-460"),
 cellar_L_m2_min=D(5.0, "SRC-450, store rooms on ships"), office_L_m2_min=D(.9, "SRC-452"), garage_L_m2_min=D(2.69, "SRC-452"))
I["demand"] = dict(min_minutes=D(10, "SRC-451, E-538"), open_no_power=D(2, "E-538, kept"), open_many=D(9, "HI-FOG light hazard listing: nine-nozzle design basis (SRC-461)"), listing_minutes=D(30, "SRC-461: at least 30 minutes; reported, not a rule"), many_one_loss_min=D(5, "CL"))
I["old"] = dict(set_L=D(892, "E-538, D-514"), pipe_bar=D(16, "E-529: 1,600 kPa"), wall_mm=D(.71, "D-805"), od_mm=D(19.05, "D-805"), printed_t=D([.63, 2.82], "register v1.17 M-50"), growth_nozzles=D(8, "3D model, E-538"))
I["bottle"] = dict(water_L=D(80, "Faber: 80 L, 100 bar, for water in mist sets (SRC-462)"), gas_L=D(50, "Faber: 50 L, 300 bar (SRC-462)"), water_bar=D(100, "SRC-462"), gas_bar=D(300, "SRC-462"),
 water_kg_L=D([.32, 1.0], "low: composite 125 L, 40 kg at 200 to 250 bar (SRC-463); high: steel 50 L, 50 kg (SRC-464)"), gas_kg_L=D([.65, 1.3], "low: aluminium liner and carbon, 6.8 L, 4.4 kg at 300 bar (SRC-465); high: steel 3 L, 3.9 kg at 300 bar (SRC-466)"),
 usable=D(.97, "CL"), od_water=D(.267, "80 L cylinder, handbook size, not looked up"), len_water=D(1.70, "the same, with its valve"), od_gas=D(.229, "50 L cylinder, handbook size, not looked up"), len_gas=D(1.60, "the same"), frame=D(.15, "CL: rack, regulator, valves, share of the bottles' empty weight"))
I["gas"] = dict(n=D(1.2, "CL: between slow (1.0) and sudden (1.4)"), Z300=D(1.11, "air near 300 bar and 20 degC, handbook value, not looked up"), kg_L_300=D(.335, "air at 300 bar with that Z"), driver="dry air, 21% oxygen, not nitrogen: D-611 forbids inert gas where crew wear filter masks; the listing allows nitrogen or air (SRC-461)")
I["pump"] = dict(L_min=D(146.9, "Danfoss PAH 100 (SRC-467)"), bar=D(80, "SRC-467"), kg=D(25, "SRC-467"), kW_per_L_min_bar=D(30 / (120 * 120), "Fogtec: 30 kW for 120 L/min at 120 bar (SRC-468)"), motor_kg=D([40, 220], "CL: light permanent-magnet motor with drive to an ordinary industrial motor"), tank_kg_L=D(.08, "CL"), feeder_kg=D(20, "CL"))
I["pipe"] = dict(Fu_MPa=D(345, "E-529, titanium grade 2"), burst=D(4.0, "E-529"), rho=D(4510, "E-529"), walls_mm=D([.71, .89, 1.24, 1.65, 2.11], "E-529"), od_mm=D([12.7, 19.05, 25.4, 38.1], "E-529"), design_bar=D(100, "bottle rating, SRC-462"), loss_bar=D(10, "CL: from bottles to the farthest nozzle"), rough_mm=D(.002, "drawn tube, handbook"), fittings=D(1.5, "CL: length added for bends, tees, valves, times"), extra_kg=D(.40, "E-529: joints and brackets, high end"))
I["lengths_m"] = dict(spine=D(26.1, "D-400"), branch=D(4.0, "CL: header to room, through the wall, each of two"), room_main=D(48.0, "CL: three lines of 14 m and two cross lines"), room_crown=D(34.0, "CL"), room_low=D(8.0, "CL"), commons=D(44.0, "CL"), cellar=D(14.0, "3D model"), galley=D(6.0, "CL"), lookout=D(6.0, "CL"), corridor=D(26.0, "nozzles sit on a header"), set_to_header=D(16.0, "CL: under the floor to the hatch wall"))
# spaces: how many like it, free floor length and width of the lines of nozzles, lines (aisles)
I["spaces"] = {
 "growth room, between the racks": dict(n=4, L=16.0, lines=3, m2=114.0, line_gap=2.2, wall=1.27, free_m3=520., src="room.js: aisles at 0 and 2.2 m; D-400; area as E-538"),
 "growth room, above the upper trays": dict(n=4, L=14.5, lines=2, m2=96.0, line_gap=3.2, wall=1.7, free_m3=520., src="room.js: crown above 2.75 m, ducts and upper racks in it"),
 "growth room, under the floor at the pumps": dict(n=4, L=4.0, lines=1, m2=16.0, line_gap=0, wall=2.0, free_m3=520., src="room.js: pumps between z 0.4 and 3.3 m", least=2),
 "commons floor": dict(n=1, L=15.5, lines=2, m2=107.0, line_gap=3.47, wall=1.74, free_m3=450., src="D-513; area as E-538"),
 "mushroom room": dict(n=1, L=3.2, lines=1, m2=7.6, line_gap=0, wall=1.2, free_m3=17., src="D-513, closed box"),
 "repair room": dict(n=1, L=2.8, lines=1, m2=6.7, line_gap=0, wall=1.2, free_m3=15., src="E-536"),
 "cellar": dict(n=1, L=12.67, lines=1, m2=25.8, line_gap=0, wall=1.1, free_m3=45., src="D-513; area as E-538", double=True, now=4),
 "cooking line": dict(n=1, L=4.0, lines=1, m2=4.0, line_gap=0, wall=.5, free_m3=450., src="D-510; opened by SIS-01, D-600 SF-20"),
 "corridor piece": dict(n=3, L=8.7, lines=1, m2=21.0, line_gap=0, wall=1.2, free_m3=70., src="D-400"),
 "Lookout room": dict(n=1, L=3.0, lines=1, m2=7.0, line_gap=0, wall=1.5, free_m3=17., src="D-400, size by eye [CL]")}
I["heat"] = dict(need_h=D(dict(moon=100., mars=11.51), "E-506"), sink=D(dict(moon=-170., mars=-100.), "E-491"), U=D(dict(moon=1.5 / 190, mars=.01 / .05), "E-491: 1.5 W/m2 at 20 degC; 0.010 W/m K over 50 mm"), leak=D(1.15, "CL: hatches, stands, pipes through the wall"),
 spine=dict(area=292.0, shell_kg=2600.0, water_L=560.0, src="D-400 size; 234 m3 at about 11 kg/m3 (D-400 note 3); TK-W-RES"), room=D(dict(moon=[140., 155.], mars=[9.1, 14.7]), "E-507, E-510: before and under the soil, coldest room"), room_need_before=D(6.12, "E-506: Mars before its soil"))
I["dry"] = dict(fill_s=D(30, "CL: half of the 60 s in which TP-02 wants the fire out"))
I["place"] = dict(options={"cellar and corridor end": ["C1 cellar", "SP3"], "both corridor ends, under the deck": ["SP1", "SP3"], "G1 and G4, under the floor": ["G1", "G4"], "cellar and G4": ["C1 cellar", "G4"], "decoy: both in the cellar": ["C1 cellar", "C1 cellar"]}, no_gas=["C1 cellar"], src="D-513 note 6: no gas line or gas bottle in the cellar")
I["break"] = dict(minutes=D(5, "CL: flow alarm to a hand on the valve"), src="D-620: XV-WM-Gn closes by hand; FL-WM-Gn limits the flow")
json.dump(I, open("inputs_E541.json", "w"), indent=1, ensure_ascii=False)
