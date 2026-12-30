"""E-533 inputs. Every number with its source, written before the freeze (DR-136). [CL] = Claude's own estimate."""
import json
S=lambda v,src:{"v":v,"src":src}
I={"note":"E-533 inputs. AI safety gate not yet passed; human review required (DR-25). Counts of swaps come from the spares study E-066 (one Mars stay, 500 sols); only its results are repeated here.",
"cabin":{"o2_pct":S(34,"E-529, D-611: highest normal oxygen share"),"o2_test_pct":S(37,"D-611 rule"),"kPa":S(56.5,"record"),"air_factor":S(.886,"D-205 note 2: thin-air factor for breakers, used here for contacts too [CL]"),"volts":S({"feeders":160,"loads":120},"D-205, DR-14")},
"rules":{
 "hand_if_opens":S(1.0,"[CL] a joint opened once or more a stay must open by hand; NASA-STD-3001 Vol 2 Rev D V2 9031 asks for tool-free connectors"),
 "hand_if_hours":S(6,"[CL] or when the thing must be back inside 6 h"),
 "spill_L":S({"roots":.05,"silver":.05,"water":.05,"waste":.02,"acid":.001,"glycol":.02,"gas":9e9,"pure oxygen":9e9,"air":9e9},"[CL] most liquid that may reach the room per opening; more must go through a drain point into a bag. NASA-STD-3001 V2 9026 asks that spills be contained"),
 "friction_kPa":S({"NS":2.0,"CW":5.0,"W":10.0,"WW":5.0,"CD":5.0,"DOS":10.0,"LED":5.0},"[CL] most extra pressure loss the joints of one line may add; NS lines lose 2.8 to 12.1 kPa in all (E-529), CW pumps lift 157 to 166 (D-321)"),
 "contact_margin":S(1.25,"[CL], as the breaker rule on D-205"),
 "largest_plug_A":S(150,"MIL-DTL-38999 size 0 contact, Amphenol table (SRC-432)"),
 "carry_kg":S(15,"[CL] most a part swapped by one person may weigh (E-532 used 18 kg for two hands on a tray)"),
 "leak_tie_h":S(.25,"[CL] two kinds within 0.25 crew h a stay count as equal; then fewer seals wins, then less mass")},
"kinds":{
 "none":{"what":"no joint: a hose bends out of the way","hand":1,"seals":0,"spill":"none","min":.2,"kg1":0,"live_ok":1,"src":"D-303 drips [CL]"},
 "weld":{"what":"weld","hand":0,"seals":0,"spill":"all","min":9e9,"kg1":0,"src":"NASA bars machining titanium inside a module (SRC-425); ISS lines are mostly welded steel (SRC-433)"},
 "bolt":{"what":"face-seal fitting or bolted flange, wrench","hand":0,"seals":1,"spill":"all","min":10,"kg1":.15,"src":"[CL] times and mass"},
 "clamp":{"what":"hand clamp, wing nut, PTFE gasket","hand":1,"seals":1,"spill":"all","min":2,"kg1":.25,"max_od":170,"src":"tri-clamps close by hand; 1,380 to 3,450 kPa by size (SRC-434); times and mass [CL]"},
 "clampv":{"what":"hand clamp with a shut-off valve on each side and a drain point","hand":1,"seals":3,"spill":"drained","min":6,"kg1":1.4,"max_od":170,"src":"[CL] times and mass; valve on each side: V2 9025"},
 "dry":{"what":"dry-break quick disconnect, both halves shut themselves","hand":1,"seals":3,"spill":"dry","min":.5,"kg1":.55,"max_od":25.4,"wetted":["steel","fluoroelastomer"],"src":"Parker FS series, 316 steel, fluorocarbon seals, 1/4 to 1 in (SRC-431)"},
 "dryti":{"what":"the same dry-break with titanium body and PTFE or perfluoroelastomer seal, made to order","hand":1,"seals":3,"spill":"dry","min":.5,"kg1":.35,"max_od":25.4,"wetted":["titanium","PTFE"],"src":"[CL] no catalogue part read; a maker limit"},
 "drybig":{"what":"cam-type dry disconnect for bigger lines","hand":1,"seals":3,"spill":"dry","min":.7,"kg1":1.6,"max_od":102,"wetted":["steel","fluoroelastomer"],"src":"Dixon Mann Tek, 1-1/2 in half 2.75 lb in 316 steel (SRC-431); K of 3 [CL]"},
 "lid":{"what":"housing with a hand lid; the pipe stays shut","hand":1,"seals":1,"spill":"drained","min":3,"kg1":.6,"max_od":170,"src":"[CL]"},
 "yoke":{"what":"pin-keyed yoke for gas bottles, hand screw","hand":1,"seals":1,"spill":"gas","min":2,"kg1":.4,"max_od":13,"src":"as medical cylinder yokes [CL]"},
 "band":{"what":"band clamp with a hand lever","hand":1,"seals":1,"spill":"air","min":2,"kg1":.2,"max_od":1000,"src":"[CL]"},
 "plug":{"what":"keyed plug connector, round metal shell, power off first","hand":1,"seals":1,"spill":"power","min":.5,"kg1":.15,"src":"MIL-DTL-38999 type; 500 joinings (SRC-432)"},
 "lug":{"what":"bolted lug, torque marked","hand":0,"seals":0,"spill":"power","min":15,"kg1":.2,"src":"DR-57, D-205 note 7; time [CL]"}},
"dry_sizes":S([[6.35,.90,.010],[9.53,1.80,.020],[12.7,3.00,.070],[19.05,7.00,.100],[25.4,10.1,.182]],"tube mm, Cv (US gal a minute at 1 psi), ml spilled a parting: Parker FS (SRC-431)"),
"big_K":S(3.0,"[CL] loss factor of a cam-type dry disconnect"),
"trap_m":S(.10,"[CL] pipe between a valve and the clamp, each side"),
}
# breaks: every place where a line or cable has to come apart. id, what, line family, fluid, tube mm, L/s, kPa, how many joints on the base, how many of them opened a stay, litres behind it if nothing shuts, hours before harm, allowed kinds
B=[
("J01","plant food pumps A and B, in and out","NS","roots",101.6,8.27,200,16,2*.25*2,265,5.6,"pumps E-066 0.25 failures for 4 single pumps, now 8 (E-067); flow and tank D-303; hours E-381 (no harm shown before)"),
("J02","plant food filter cartridge F-NS","NS","roots",101.6,8.27,200,4,68.5,20,1,"E-066: every 30 d; bypass 10 min"),
("J03","mains, risers, collectors: where pipe lengths meet","NS","roots",88.9,4.71,200,900,2,80,24,"E-527 routes, about one joint each 1.5 m [CL]; swaps [CL]"),
("J04","trays: the drip to each tray","NS","roots",8,.05,20,1024,5800,.1,24,"256 a room (E-527); each tray leaves about every 90 d (E-066 crop cycle)"),
("J05","condensate pumps","CD","roots",38.1,.3,150,16,1,30,12,"E-066 0.25; D-301 buffer 12 h; flow [CL]"),
("J06","dosing pumps, three thin lines each","DOS","acid",6.35,.01,200,24,9,5,24,"E-066 1.5 swaps of 6 joints; D-302"),
("J07","stock and acid cans at the dosing board","DOS","acid",9.53,.05,50,12,200,20,24,"D-302: refill every 30 d, 12 tanks"),
("J08","pH and salt probes","NS","roots",25.4,.2,200,12,17,265,24,"E-066: yearly"),
("J09","cooling pumps A and B, G1 and G2","CW","water",38.1,.95,500,8,.5,106,24,"D-321; E-066 0.5 swaps of 8 pumps; pair"),
("J10","cooling pumps A and B, G3 and G4","CW","water",57.2,2.53,500,8,.5,164,24,"D-321; E-066; pair"),
("J11","cooling filter cartridge F-CW","CW","water",38.1,2.53,500,8,22.8,20,24,"E-066: every 180 d"),
("J12","plate exchangers and room coils","CW","water",57.2,2.53,500,52,.3,164,24,"E-066 0.084 and 0.052 failures; 8 x 4 and 5 x 4 joints"),
("J13","cold plates behind half the lamps","LED","water",12.7,.03,500,184,7,40,24,"92 of 184 lamps (D-311), 2 joints; E-066 3.4 lamp failures; 51.9 kW over 92 plates at 5 K [CL]"),
("J14","make-up water valves, level valves, solenoids","W","silver",12.7,.1,350,40,4,50,24,"E-066 1.8 solenoids and 0.2 level valves, 2 joints"),
("J15","galley machines: water in","W","silver",12.7,.15,350,8,1.5,50,24,"E-066 0.74 failures, 2 joints"),
("J16","galley machines: waste out","WW","waste",25.4,.4,200,8,.8,20,24,"as J15"),
("J17","digester lid and mixer","WW","waste",150,0,20,3,5.6,0,72,"E-066 diffusers yearly; lid above the liquid [CL]"),
("J18","gas bottles: carbon dioxide, nitrogen, breathing air","GAS","gas",12.7,0,10000,20,20,0,24,"[CL] each changed about once a stay"),
("J19","mist water bottles and pipes","MIST","water",19.05,1.0,1600,24,0,120,9e9,"D-620; never opened in service"),
("J20","outside heater: oxygen and methane bottles","OX","pure oxygen",12.7,0,30000,8,0,0,9e9,"D-340; suited hands; used only in a freeze"),
("J21","emergency cooling, inside","EM","glycol",38.1,1.6,400,8,.1,60,24,"D-331; E-066 0.076"),
("J22","emergency cooling, outside","EM","glycol",44.45,1.6,400,4,0,60,9e9,"D-331; no rubber outside (E-529)"),
("J23","lines through a room's shell at the hatch end","CW","water",57.2,2.53,500,36,0,164,9e9,"HOLD 75, D-404; opened only to take a room away [CL]"),
("A01","fans and their sleeves","AIR","air",600,0,1,20,2.5,0,24,"E-066 1.2 swaps, 2 sleeves"),
("A02","air filters: fine, coarse, charcoal","AIR","air",600,0,1,15,50,0,24,"E-066 7 + 28.5 + 14.3"),
("A03","main duct lengths","AIR","air",1500,0,1,120,0,0,9e9,"D-803, about one flange a bay [CL]")]
I["breaks"]=[dict(zip(("id","what","line","fluid","od","q","P","n","opens","behind_L","hours","src"),b)) for b in B]
# power and signal: amps each pole at the load's own voltage
G4=68.7; lamps=184
P=[
("P01","module feeders, 116 to 403 A","feeder",403,"D-205",2*2*17,0.3,24),
("P02","feeders at the main bus, 1,028 to 2,349 A","feeder",2349,"D-205",2*2*5,0,24),
("P03","panel converters, 24.5 to 68.7 kW a section","load",68700/120,"D-205; E-066 0.93 swaps; 958 kg for 15 (D-205)",60,3.7,5),
("P04","lamps, two drivers to a breaker","load",55200*1.25/46/120,"D-200: G4 55.2 kW average over 46 lamps, 1.25 for peak [CL]",368,75,24),
("P05","fans 2.6 to 6.8 kW","load",6800/120,"D-311",20,1.2*2,24),
("P06","pumps, up to 2.14 kW","load",2140/120,"E-490, D-303",60,3,5.6),
("P07","supply-air heater 12.5 kW","load",12500/120,"D-311: freeze and drying case",8,.2,24),
("P08","harvest robot feed 2.5 kW","load",2500/120,"D-412",8,.2,24),
("P09","robot arm and tool parts","load",1500/120,"D-412; E-066 3.7 swaps",24,7.4,24),
("P10","sensors, valves, controllers, alarms","signal",2,"E-066: about 170 devices [CL]",340,12,24),
("P11","circuit breakers","load",63,"E-066 0.3; plug-in frames [CL]",150,.6,24)]
I["power"]=[dict(zip(("id","what","group","A","src","n","opens","hours"),p)) for p in P]
I["contacts"]=S([[20,7.5],[16,13],[12,23],[10,33],[8,46],[4,80],[0,150]],"contact size, amps: MIL-DTL-38999, Amphenol table (SRC-432)")
I["swap"]=S({"isolate_tag_min":15,"mount_min":20,"leak_check_min":10,"prime_restart_min":15},"[CL] minutes for one pump swap besides the joints")
# lines that run side by side in one place, for the wrong-joining rule
I["places"]={"under the floor and at the pumps":["J01","J02","J05","J06","J09","J10","J11","J12","J21"],"dosing board":["J06","J07"],"lamp rail":["J13"],"galley":["J15","J16"],"bottle rack":["J18"],"hatch end":["J23","J21","J14","J19"],"outside":["J20","J22"]}
I["fluids_at"]={"J01":["plant food"],"J02":["plant food"],"J05":["condensate"],"J06":["stock A","stock B","acid C"],"J07":["stock A","stock B","acid C"],"J09":["cooling half loop A","cooling half loop B"],"J10":["cooling half loop A","cooling half loop B"],"J11":["cooling half loop A","cooling half loop B"],"J12":["cooling half loop A","cooling half loop B"],"J13":["cooling half loop A","cooling half loop B"],"J14":["make-up water"],"J15":["make-up water"],"J16":["galley waste"],"J18":["carbon dioxide","nitrogen","breathing air"],"J19":["mist water"],"J20":["oxygen","methane"],"J21":["emergency glycol"],"J22":["emergency outside fluid"],"J23":["cooling half loop A","cooling half loop B"]}

# ---------- part B: making replacement parts ----------
# small parts that are in no spares list. id, what, how many on the base, kg each, longest side mm, chance one breaks in a stay, made of now, what it does, hours it can wait
SP=[
("K01","clamp rings on pipes",1500,.15,130,.001,"316L","holds pressure",24),
("K02","pipe joint gaskets",3000,.005,120,.02,"PTFE","seals",24),
("K03","pipe hangers and brackets",1500,.08,90,.001,"6061-T6","carries a load",168),
("K04","tray runner rollers and guides",4000,.02,60,.005,"316L","carries a load",168),
("K05","tray cover clips",4000,.01,50,.01,"316L","plain",720),
("K06","valve handles and knobs",300,.05,80,.01,"316L","plain",168),
("K07","drip barbs and nozzles",1024,.005,30,.01,"titanium","touches plant food",24),
("K08","gutter ends and hooks",200,.10,90,.002,"titanium","touches plant food",24),
("K09","duct and filter latches",160,.10,90,.005,"316L","plain",168),
("K10","lamp hooks and brackets",368,.15,150,.002,"6061-T6","carries a load",168),
("K11","fan guards",10,.80,600,.005,"5052","guards people",24),
("K12","handrail brackets",195,.30,110,.001,"6061-T6","holds a person",24),
("K13","door latch and hinge parts",72,.50,200,.002,"A-286","holds a door shut",6),
("K14","robot fingers and guides",24,.10,120,.5,"316L","touches food",24),
("K15","robot and lift rollers",48,.20,80,.1,"316L","carries a load",24),
("K16","tray cart wheels and catches",12,.50,150,.1,"316L","carries a load",72),
("K17","plant food pump wheels",8,.30,150,.05,"titanium","touches plant food",24),
("K18","galley hooks, knobs, hinge pins",200,.05,80,.01,"316L","touches food",720),
("K19","connector shells and strain reliefs",600,.02,60,.003,"316L","holds a live wire",24),
("K20","screws, nuts and bolts",5000,.02,60,.002,"A-286","fastener",24),
("K21","spanners, jigs, one-off tools",30,.25,200,.1,"316L","plain",168),
("K22","rack and floor panel feet, shims",800,.05,80,.002,"6061-T6","carries a load",720),
("K23","stool, table and locker parts",60,.20,150,.02,"6061-T6","plain",720),
("K24","sensor holders",170,.05,80,.005,"316L","plain",168)]
I["small_parts"]=[dict(zip(("id","what","n","kg","mm","p","now","role","hours"),x)) for x in SP]
I["small_parts_src"]="counts from D-300 to D-415, E-527, E-529, E-532 and [CL]; masses, sizes and chances of breaking are Claude's guesses [CL], tried ten times lower and higher"
I["pos"]=S(.999,"chance of enough spares for each kind, as E-066")
I["ways"]={
 "fly":{"box_mm":1e9,"kg":0,"src":"a shelf of finished parts"},
 "print":{"box_mm":90,"kg":180,"h":40,"mats":["316L"],"sealed":1,"melt_g":.5,"src":"ESA metal printer: stainless wire and laser in a sealed box of nitrogen, about 180 kg, parts to 9 x 5 cm, about 40 h a part (SRC-435); melt pool size [CL]"},
 "print_big":{"box_mm":200,"kg":250,"h":60,"mats":["316L"],"sealed":1,"melt_g":.5,"src":"[CL] the same kind of machine with a 200 mm box; none has flown"},
 "plastic":{"box_mm":150,"kg":40,"h":8,"mats":["ABS","HDPE","PEI"],"sealed":0,"melt_g":0,"src":"ISS plastic printers (SRC-436); mass [CL]"},
 "machine":{"box_mm":200,"kg":90,"h":4,"mats":["316L","6061-T6","A-286","PTFE"],"sealed":1,"melt_g":0,"src":"[CL] small closed mill and lathe with chip catcher; no titanium: NASA bars machining it inside a module (SRC-425)"},
 "cast":{"box_mm":200,"kg":70,"h":6,"mats":["6061-T6"],"sealed":0,"melt_g":500,"src":"[CL] small furnace and moulds, aluminium at about 750 degC"}}
I["gates"]={
 "melt_g":S(5,"[CL] most molten metal that may be in the open cabin at 34% oxygen; more needs a sealed box of inert gas"),
 "fire_pct":S(37,"D-611, E-529: plastics that stop burning below this are out; ABS 17 to 19 taken as burning, HDPE 18, PEI 24"),
 "cast_factor":S(2.0,"14 CFR 25.621: a casting checked by eye alone counts for half its strength (SRC-437)"),
 "no_cast_roles":S(["holds pressure","holds a person","holds a door shut","guards people","holds a live wire"],"14 CFR 25.621: a casting whose failure hurts people needs X-ray as well, which the base lacks (SRC-437)"),
 "no_print_roles":S(["fastener","holds a person","holds a door shut"],"NASA-STD-6030, as told in SRC-438: no printed fasteners or threads; [CL] nothing that holds a person or a door"),
 "no_machine_roles":S([],"")}
I["stock"]=S({"waste":{"print":1.3,"print_big":1.3,"machine":3.0,"cast":2.2,"plastic":1.2},"kinds":3},"[CL] kg of stock used for one kg of part; cast parts are twice as heavy (factor 2)")
# E-066 spares lines (kg for one stay) and the share of their mass that could be made on the base from metal stock [CL]
E66=[("lamp boards and lamp power units",196.2,0,"electronics, glass"),("fans",54,.10,"guards, brackets; not motors or bearings"),("coils and plate exchangers",110.5,0,"thin brazed or bonded titanium"),("air filters",139,.10,"frames, if they are used again"),("water filters",65,0,"cartridges"),("pumps",116.6,.10,"wheels and covers; not motors or seals"),("valves",25.3,.20,"bodies and handles"),("sensors, controllers, breakers",60.5,0,"electronics"),("converters and switches",105.5,0,"electronics"),("growing granules",191.2,0,"mineral"),("digester parts",29,0,"membranes, motor"),("mill parts",15,.5,"screens; the hard grinding rings not proven"),("galley machines",28,.10,"knobs, brackets"),("robot parts",155,.15,"fingers, brackets; not motors"),("door seals",6,0,"rubber")]
I["e066"]=S(E66,"E-066 spares sums by group, rounded; share that could be made on the base [CL]")
I["owens"]=S({"all_flown":17232,"third_made":12323,"with_recycling":11254,"those_items":5318,"feedstock":1156},"Owens and de Weck, NTRS 20160011570, 1,100-day Mars habitat (SRC-439)")
I["stays"]=S(7,"[CL] stays in a 10 to 15 year base life")
json.dump(I,open("inputs_E533.json","w"),indent=1); print(len(I["breaks"]),len(I["power"]))
