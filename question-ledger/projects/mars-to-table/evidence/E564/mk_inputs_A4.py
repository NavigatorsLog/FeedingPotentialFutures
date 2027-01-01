"""E-564: inputs, each with its source. AI safety gate not yet passed; human review required (DR-25)."""
import json
L = json.load(open("lamps.json")); A = {}
for g, F in L.items():
    a = [round((f[1][0] - f[0][0]) * (f[1][2] - f[0][2]), 3) for f in F]; A[g] = dict(shelf1=round(sum(x for x, f in zip(a, F) if f[0][1] < 1.5), 2), shelf2=round(sum(x for x, f in zip(a, F) if 1.5 < f[0][1] < 3), 2), top=round(sum(x for x, f in zip(a, F) if f[0][1] > 3), 2), lamps=len(F), largest=max(a))
v = lambda x, s: dict(v=x, src=s)
I = dict(_about="E-564 inputs. AI safety gate not yet passed; human review required (DR-25).",
 lamp_kW=v(dict(G1=25.5, G2=23.4, G3=58.0, G4=66.2), "D-311 and E-188's inputs in E-485: lamp power at the peak, drivers included"),
 area_m2=v(A, "3D model of Rev GU: lamp plates by shelf; power shared by area [CL]"),
 umol_J=v(2.7, "DV-018, SRC-13, whole lamp with driver"), umol_per_J_light=v([4.6, 5.2], "low: white light about as sunlight; high: SRC-521 (red and blue). Low value = more light, less heat [CL for the low end]"),
 driver_loss=v([.04, .05], "SRC-520: 95 to 96% efficient"), plate_takes=v([.80, .94], "share of the heat in a lamp that goes to the water: high = SRC-521, 0.63 / (1 - 0.31 - 0.02); low [CL], checked against heat564.py's own lamp"),
 cabinet_takes=v([.6, .9], "[CL] closed cabinet with a cold wall and a small fan"), need=v(.30, "DR-73, D-311: 30% of the lamp power; fans and ducts are drawn for it"),
 converters_kW=v(dict(G1=.7, G2=.65, G3=1.6, G4=1.8), "E-181: up to 1.8 kW a cabinet in the biggest room, scaled by lamp power [CL]"),
 T_back=v(14.0, "D-321: water back from the coil"), T_plate_min=v(19.0, "D-311"), dew_day=v(17.2, "D-311"), dew_margin=v(1.0, "[CL]"), T_room=v(23.0, "D-311"),
 rise_K=v(5.0, "E-533: 5 K over a plate"), loop_L=v(dict(G1=106, G2=106, G3=164, G4=164), "D-321: water of a half loop, which the drain tanks and nitrogen bottles are sized for (E-196)"),
 loop_kg_s=v(dict(G1=.95, G2=.87, G3=2.2, G4=2.53), "D-321: 57, 52, 132, 152 L/min"), loop_pipe_mm=v(dict(G1=35.1, G2=35.1, G3=52.5, G4=52.5), "D-321"), loop_other_L=v(45, "E-195: coil 20, exchanger 5, tank 20 L"),
 drive_kPa=v(110.0, "D-321: pumps give 157 to 166 kPa; 47 kPa left off for check valve, flow meter and pipes before the branch [CL]"),
 jet_K=v(dict(nozzle=.08, inlet=.2, throat=.15, diffuser=.2), "SRC-522 gives 0.03 and 0.1 as estimates; about twice that here [CL], because these jets are small"), jet_margin=v(1.25, "[CL]"), nozzle_min_mm=v(2.5, "[CL] with a 0.5 mm strainer"),
 speed_max=v(1.5, "D-321 rule"), rough_mm=v(.0015, "E-195"), mu=v(.00098, "water at 21 degC"), rho=v(998, "water at 21 degC"), cp=v(4183, "water"),
 middle=v(dict(G1=[9.53, .5], G2=[9.53, .5], G3=[12.7, .5], G4=[12.7, .5]), "[CL] A4"), tube=v(dict(outer=[9.53, .5], arm=[12.7, .5]), "[CL] titanium grade 2 tube, outside diameter and wall, mm; ASTM B338 sizes as D-805; 13 mm as D-807"), riser=v(dict(G1=[15.88, .5], G2=[15.88, .5], G3=[22.2, .71], G4=[22.2, .71]), "[CL] A3"), main=v(dict(G1=[25.4, .5], G2=[25.4, .5], G3=[38.1, .71], G4=[38.1, .71]), "[CL] A1"), cross=v(dict(G1=[19.05, .71], G2=[19.05, .71], G3=[28.6, .71], G4=[28.6, .71]), "[CL] A1"), plan_m=v(dict(main=13.0, cross=12.8), "[CL] planning lengths, feed and return together"), lens=v(.03, "[CL] share of the lamp power that warms the glass in front and goes to the air"), bar_m=v(4.807, "3D model"), bar_w=v(.07, "3D model"), h_front=v(13.0, "A1: 0.664 k/L Re^0.5 Pr^0.33 at 0.5 m/s and 56.5 kPa gives 7.7; radiation 5.3"), h_back=v(2.7, "A1: 10 mm foam of 0.035 W/mK"),
 bends_extra=v(1.5, "[CL] bends, tees and joints as 50% more length"), joint_kPa=v(1.5, "[CL] one quick disconnect at the design flow"), riser_valves_kPa=v(.2, "[CL] A4: two open ball valves at the foot of a riser"),
 contact_K_m2_W=v(2e-4, "[CL] lamp strip on plate with a thin pad"), 
 pump_eta=v(.5, "E-195"), half=v("half loop A cools the lamps on the hatch side, B the far side", "[CL]"))
json.dump(I, open("inputs_E564_A4.json", "w"), indent=1, ensure_ascii=False); print({k: A[k] for k in A})
