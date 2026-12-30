"""E-478: build data/base.json for the detailed walkthrough. Usage: python3 build_base.py REPO OUT.json
Every size is (label, value, unit, tag, where, text). tag: printed (the text must be on that sheet or record), worked out, chosen [CL], stand-in.
AI safety gate not yet passed; human review required (DR-25)."""
import json, re, sys
REPO, OUT = sys.argv[1:3]; EV = REPO + "/question-ledger/projects/mars-to-table/evidence/"
DR = lambda s: [t["text"] for t in json.load(open(f"{EV}drawings/{s}.json", encoding="utf-8"))["texts"]]
CAT = json.load(open(REPO + "/site/assets/data/catalog.json", encoding="utf-8")); ROW = {r[0]: " ".join(str(x) for x in r) for t in ("Experiments", "Claims", "DataValues", "Sources") for r in CAT[t]["rows"]}
DEC = {d["id"]: json.dumps(d, ensure_ascii=False) for d in (lambda x: x if isinstance(x, list) else x["decisions"])(json.load(open(REPO + "/site/assets/data/decisions.json", encoding="utf-8")))}
P, bad = {}, []
def pr(label, v, unit, where, text):
    hay = "\n".join(DR(where)) if where.startswith("D-") else ROW.get(where) or DEC.get(where) or ""
    if text not in hay: bad.append((label, where, text))
    return [label, v, unit, "printed", where, text]
wo = lambda label, v, unit, how: [label, v, unit, "worked out", how, ""]
ch = lambda label, v, unit, why="": [label, v, unit, "chosen", why, ""]
si = lambda label, v, unit, why="": [label, v, unit, "stand-in", why, ""]
def part(id, name, does, place, src, sizes=(), hold=None):
    assert id not in P, id
    P[id] = dict(name=name, does=does, place=place, src=src, sizes=list(sizes), hold=hold)
ON, CH, BY = "on the drawing", "chosen by Claude", "by others"

# ---- vessels and spine
part("SHL-Gn", "Growth room shell", "The pressure vessel. Its inside wall carries the triangle pattern Christopher chose (DR-45); the strength is in the metal skin and the ring frames behind it.", ON, ["D-400", "DR-45"],
     [pr("Outside diameter", 7.70, "m", "D-400", "7.70"), pr("Straight length", 13.67, "m", "D-400", "13.67"), pr("End caps, depth", 1.925, "m", "D-400", "1.925"), pr("Overall", 17.52, "m", "D-400", "17.52")], "HOLD 60")
part("SHL-C1", "Commons shell", "Where 15 people cook, eat and store food, and where crop waste is turned back into plant food.", ON, ["D-400"],
     [pr("Outside diameter", 7.70, "m", "D-400", "7.70"), pr("Straight length", 12.67, "m", "D-400", "12.67"), pr("Overall", 16.52, "m", "D-400", "16.52")])
part("SHL-SP", "Spine", "The corridor that joins every room. Two hatches split it into three parts, so a fire or a leak in one part leaves a way out of the others.", ON, ["D-400", "D-700"],
     [pr("Outside diameter", 3.44, "m", "D-400", "3.44"), pr("Length", 26.10, "m", "D-400", "26.10"), pr("Floor below the centre line", 1.08, "m", "D-206", "1.08")])
part("RAIL-SP", "Handrail", "Something to hold on to in low gravity, along both sides of the corridor wherever the wall is free. The gap behind it and the pull it must hold are NASA figures; the height is OSHA's.", ON, ["D-804", "E-527"],
     [pr("Height above the floor", 0.91, "m", "D-804", "0.91"), pr("Gap to the wall", 57, "mm", "D-804", "57"), pr("Tube across", 38, "mm", "D-804", "38 mm across"), pr("Widest gap between brackets", 0.84, "m", "D-804", "0.84")], "HOLD 192")
part("HT", "Pressure hatch", "A hinged door that crew open by hand with one lever, from either side, in under a minute. A spring shuts it and five bolts snap home. No motor drives it, so it works with the power out. The corridor's air pressure presses it onto its seal if the room leaks.", ON, ["D-400", "D-700", "E-480"],
     [wo("Opening", "1.02 by 2.03", "m", "E-480: the smallest size tried that passes a building-code escape door, a stretcher and a repair crew in suits"), wo("Door", "1.08 by 2.09, about 84 kg", "m", "E-480 hand estimate"), wo("Push to open, every day", "16 to 23", "N", "E-480: about the pull of a 2 kg bag on Earth; nobody has measured it"), wo("Time to go through", "about 30", "s", "E-480 estimate; the limit is 60 s")], None)
part("SBA-Gn", "Hatch lever and jack", "One lever on each face, joined through the door. Swinging it down opens the pressure valve, pulls back the bolts, then works a small jack that eases the door off its seal. That matters when a room leaks, because the air then presses on the door with about 210 kg of force.", ON, ["D-400", "E-480"],
     [ch("Lever", 0.65, "m", "longer than first tried, for margin"), wo("Swing", 160, "degrees", "60 for the bolts, 100 for the jack"), wo("Jack pushes the door out", 110, "mm", "E-480: enough to let the air through"), wo("Force on the lever in a leak", "47 to 55", "N", "E-480; the limit is 58 N")], None)
part("MPEV-Gn", "Air valve", "A disc in a short pipe, behind a wire guard. A quarter turn lets air through beside the door, so the pressure evens out. It opens with the lever, or by its own handle from either side, and springs shut. Handle flat on the wall: shut. Handle pointing at you: open. The pipe, guard and handle shape are our drawing choice.", ON, ["D-404", "E-480"], [pr("Bore", 0.25, "m", "D-404", "bore 0.25")], None)
part("PDT-Gn", "Pressure gauge and display", "Shows the pressure difference across the door, on both faces. The dial needs no power. Needle straight up: no difference, safe to open. How far it moves in this picture is only an example.", ON, ["D-400", "E-480"], [ch("Dial", 0.19, "m across", "the record only asks for a display")], None)
part("HT-W", "Hatch window", "Look before you open. A real window, not a camera, so it works with the power out.", CH, ["D-400", "E-480"], [ch("Glass", 0.22, "m across", "pressure and fire rating still to be worked out (OI-150)")], None)
part("HT-N", "Neck", "The short passage between the corridor and the room. The door sits at its far end and opens back into it, so an open door leaves the corridor clear.", ON, ["D-400", "E-480"], [wo("Inside radius", 1.27, "m", "E-480: the smallest tried that the door can turn in"), wo("Corridor left clear by an open door", 1.88, "m", "E-480")], None)
part("HT-R", "Ramp", "The corridor floor is 0.195 m higher than the room floor. This ramp takes up the step.", ON, ["D-400", "E-480"], [wo("Slope", "1 in 8", "", "E-480"), wo("Length", 1.56, "m", "E-480")], None)
part("GJ", "Bolted joint", "Each room flies as two halves with its racks already inside. They are bolted together here, sealed, and checked for leaks before anything is planted. The work area sits over it so people can reach it.", ON, ["DR-39", "DR-43", "E-198"], [pr("Diameter it joins", 7.7, "m", "DR-39", "7.7 m"), si("Ring drawn", "0.20 wide, 0.08 proud", "m", "bolts, seal and flange are not designed yet (OI-496)")], "OI-496")
part("XO", "Crossover", "A short tunnel between neighbouring rooms with a hatch at each end: a second way out. It sits between two ribs of the shell, so nothing stands in the opening (E-531). The hatch is opened by hand and stays shut until it is needed. Two rack bays are left out beside it. In this walkthrough you can walk up to it but not climb through yet.", ON, ["D-400", "D-404", "E-481", "E-531"], [pr("Gap it bridges", 1.0, "m", "D-400", "bridge the 1.0 m vessel gap"), pr("Tunnel, outside", "0.90 by 1.36", "m", "D-404", "0.90 x"), wo("Hatch", "0.76 by 1.22", "m", "E-481: a recognized emergency exit size")], None)
part("FLR", "Floor frame", "A light aluminium beam every metre, each on two posts, holds the floor, the racks and the water panels. The posts miss every tank. With no power, cold air sinks through slots along the walls and warm air rises through the grating in the walkway.", CH, ["D-803", "E-503", "E-504", "E-507"], [pr("Beams apart", 1.0, "m", "D-803", "1.0 apart"), pr("Beam", "120 x 50", "mm", "D-803", "beam 120 x 50 mm"), pr("Posts apart", 2.15, "m", "D-803", "2.15 between posts"), pr("Floors, whole base", "5.8 to 9.5", "t", "D-803", "5.8 to 9.5")], "HOLD 186")
# ---- racks and growing
part("RK-Gn", "Lower racks", "Six rows of growing racks with three 1 m aisles, split into two halves by the work area. Bays are left out beside each crossover hatch, and four stand at the far end (E-482). The posts stand only at the backs, so each of these trays can slide out into an aisle (E-519).", ON, ["D-400", "D-410", "D-414", "E-115", "DR-46"],
     [pr("Run length, each half", 4.87, "m", "D-400", "4.87 m runs"), pr("Back posts, from the middle", 1.105, "m", "D-414", "only at the backs, 1.105 and"), pr("Gap between trays", 7, "mm", "D-414", "7 mm between trays"), wo("Height", 2.25, "m", "drawn to scale on D-400"), ch("Growing levels", 2, "", "the crop area needs two")], "HOLD 60")
part("RKU-Gn", "Upper racks", "A second layer above head height. Only crops that keep well and need no hand work go up here (E-523). The eight trays in a row are hooked together, and the lift draws them out one at a time, so nobody climbs.", ON, ["D-400", "D-410", "DR-46"],
     [pr("Shelf above the floor", 2.70, "m", "D-414", "tier shelf 2.70 m above floor"), wo("Top above the floor", 4.47, "m", "E-128, drawn to scale on D-400")], "HOLD 60")
part("TRY-Gn", "Growing tray", "One tray for every crop, with a tag the robot can read.", ON, ["D-414", "D-411"], [pr("Width", 0.55, "m", "D-414", "0.55 m"), pr("Length", 0.60, "m", "D-414", "0.60 m"), pr("Heaviest when full", 20, "kg", "D-414", "0.33 m2; 20 kg loaded at most")])
part("LED-Gn", "Crop lights", "Light bars above every level. Plates cooled by water carry away 30% of their power, so the air does less work.", CH, ["D-311", "D-310", "DR-73"], [ch("Fixture thickness", 0.05, "m", "no fixture chosen yet")])
CROP = {"wheat": ("Dwarf wheat", "Flour for bread, pasta and flatbread. The straw feeds the mushrooms.", [pr("Height", "45 to 50", "cm", "DV-111", "45 to 50 cm")]),
        "white_potato": ("White potato", "The biggest single source of calories in the first room.", [pr("Height", "over 50", "cm", "DV-115", "50 cm high")]),
        "sweet_potato": ("Sweet potato", "The roots are eaten, and the young leaves too.", [ch("Height drawn", "35", "cm", "no height on record")]),
        "dry_bean": ("Dry bean", "Protein that stores for years.", [pr("Height", "about 55 to 75", "cm", "DV-114", "about 55; about 75")]),
        "peanut": ("Peanut", "Fat and protein; the pods grow in the tray.", [pr("Height", "41.5 to 68.4", "cm", "DV-122", "41.5 to 68.4 cm")]),
        "lettuce": ("Lettuce", "Picked fresh, a little each day.", [ch("Height drawn", "18", "cm", "no height on record")]),
        "kale": ("Kale", "Leafy greens for vitamins, picked over many weeks.", [ch("Height drawn", "35", "cm", "no height on record")]),
        "pepper": ("Sweet pepper", "Vitamin C and colour. A camera and a picker take the ripe ones.", [ch("Height drawn", "50", "cm", "no height on record")])}
for k, (n, d, s) in CROP.items(): part("crop:" + k, n, d, CH, ["E-340", "D-410"], s)
# ---- harvest cell
S = lambda t: pr("Footprint", t, "m", "D-411", t + " m")
part("GHR-Gn", "Harvest robot", "A robot on overhead rails. It carries trays between the stations and holds the tools. It only comes down where no one is standing. The Moon base has one in every room. The Mars base has one, in G1. The other rooms send their trays to it on a cart (E-532).", ON, ["D-410", "D-411", "D-414", "D-415", "DR-56"],
     [pr("Travel", "6.45 x 2.73", "m", "D-411", "travel 6.45 x 2.73 m"), pr("Rail height", 2.50, "m", "D-414", "rail 2.50 m"), pr("Clear height under it", 2.32, "m", "D-414", "2.32 m clear"), pr("Up and down", 2.00, "m", "D-414", "stroke 2.00 m"), pr("Speed", "0.5 and 0.3", "m/s", "D-411", "0.5 and 0.3 m/s")], "HOLD 88")
part("TEL-Gn", "Tray lift", "Eight of these, two to a mast, bring trays down from the upper racks to hand height. A small drive on each one draws the hooked row forward one place (E-523). Only one is down at a time; the others wait above the robot and hold the replanted trays until the row is empty.", ON, ["D-410", "D-414"], [pr("Travel", 1.92, "m", "D-414", "travel 1.92 m"), pr("Waits at", 2.82, "m", "D-414", "waits 2.82 m above floor"), pr("Load", 20, "kg", "D-414", "20 kg, 0.2 m/s"), pr("How many", 8, "", "D-411", "8 units")], "HOLD 88")
part("HS-Gn", "Handoff shelf", "Crew set the lower trays here for the robot.", ON, ["D-410", "D-411"], [pr("Height", 0.90, "m", "D-411", "2 shelves at 0.90 m")])
part("TSD-Gn", "Tuber and pod drum", "Turns slowly to shake potatoes, sweet potatoes and peanuts clean. It turns slower where gravity is weaker.", ON, ["D-410", "D-414"], [pr("Radius", 0.30, "m", "D-414", "radius 0.30 m"), pr("Length", 0.80, "m", "D-411", "length 0.80 m"), pr("Turns a minute: Earth, Mars, Moon", "21.8, 13.4, 8.9", "", "D-411", "21.8 / 13.4 / 8.9 rpm")], "HOLD 90")
part("CUT-Gn", "Cutting table", "Wheat, beans and leafy crops are cut and bagged here.", ON, ["D-410", "D-411"], [S("1.0 x 0.6")])
part("WSH-Gn", "Tray wash", "Rinses each empty tray with about 5 litres of water.", ON, ["D-410", "D-411"], [S("0.7 x 0.7")])
part("RSD-Gn", "Reseed station", "Puts seed or young plants into the clean tray.", ON, ["D-410", "D-411"], [S("0.7 x 0.7")])
part("PCK-Gn", "Fruit picking stand", "Turns a pepper plant in front of the picker's camera.", ON, ["D-410", "D-411"], [S("0.6 x 0.6")])
part("BIN-Gn", "Produce bins", "Food on its way to the galley and the mill.", ON, ["D-410", "D-411"], [S("0.6 x 0.65")])
part("BIN-R-Gn", "Residue bin", "Roots, straw and stems on their way to the digester in the commons.", ON, ["D-410", "D-411"], [S("0.5 x 0.55")])
part("BNC-Gn", "Crew bench", "Every robot job can also be done by hand here, so a broken robot never costs a crop.", ON, ["D-410", "D-411"], [S("0.6 x 1.15")])
part("LC-HV-Gn", "Light curtains", "They look down across each aisle mouth. If someone steps into the work area, the robot stops.", CH, ["D-411", "D-413"], [pr("How many", 6, "", "D-411", "Light curtains (6)")])
part("ES-HV-Gn", "Emergency stop", "Four stop buttons for the robot.", CH, ["D-411", "D-413"], [pr("How many", 4, "", "D-411", "4 stops")])
# ---- services in a growth room
part("TK-TM-Gn", "Water panels", "Water stored under the floor. If all power is lost, its warmth keeps the crops from freezing for days on the Moon and hours on Mars.", ON, ["D-400", "E-401", "DR-145", "DR-154"],
     [pr("Water in each room", "3.1 to 3.6", "m3", "E-401", "3.1 to 3.6 m3 per room"), pr("Panel width, to pass a hatch", 0.56, "m", "E-416", "hatch-sized (0.56 m)"), ch("Panel length and depth", "1.2 by 0.10", "m", "not sized yet")], "HOLD 167")
part("TK-NS-Gn", "Nutrient tank", "Water with plant food in it, pumped past the roots and back.", ON, ["D-300", "D-301", "D-303"], [pr("Volume", 0.80, "m3", "D-301", "0.80 m3"), wo("Size drawn", "0.96 across, 1.10 high", "m", "from the volume")])
part("NS-Gn-04", "Plant food, going up", "Pipes from the pump to every tray, bright green. A small drip ends over each tray.", ON, ["D-303", "D-300", "E-527"], [pr("Trunk, outside and bore", "102 / 100", "mm", "D-303", "102 / 100"), pr("Riser, inner racks", "29 / 27", "mm", "D-303", "29 / 27"), pr("Most it carries, G2", 8.27, "L/s", "D-303", "8.27")], "HOLD 191")
part("NS-Gn-02", "Plant food, running back", "Dark green. Each tray lets its water go into an open gutter behind it. A downpipe takes it under the floor, and a collector with 2% fall brings it to the tank. No pump: it runs by its own weight, and the pipes are sized for the Moon, where water runs slowest.", ON, ["D-303", "D-300", "E-527"], [pr("Collector, outside and bore", "114 / 112", "mm", "D-303", "114 / 112"), pr("Downpipe", "51 / 49", "mm", "D-303", "51 / 49"), pr("Fall of the collectors", 2, "%", "D-303", "2% fall")], "HOLD 191")
part("NS-Gn-01", "Pump suction", "From the plant food tank to the two pumps.", ON, ["D-303", "D-300"], [pr("Outside and bore", "102 / 100", "mm", "D-303", "102 / 100")], "HOLD 191")
part("F-NS-Gn", "Plant food filter", "Catches roots and grit before the trays. A gauge shows when it is full.", ON, ["D-300", "D-303"], [si("Size drawn", "0.26 across, 0.42 high", "m", "no filter chosen")])
part("TK-CD-Gn", "Condensate tank and its two pumps", "Catches the water plants breathe out, once the cooling coil has turned it back to liquid. One of two small pumps sends it back to the nutrient tank; the other stands by.", CH, ["D-300", "D-303"], [pr("Volume", 0.12, "m3", "E-490", "0.12 m3"), wo("Size drawn", "0.50 across, 0.62 high", "m", "from the volume")])
part("TK-STK-Gn", "Plant food stocks", "Three strong solutions, A, B and C, dosed a little at a time.", CH, ["D-302"], [pr("Room G3: A, B, C", "56 / 47 / 111", "L", "D-302", "56 / 47 / 111")], "HOLD 169")
part("P-NS-Gn", "Nutrient pumps", "Two pumps side by side. Either one can carry the flow alone.", CH, ["D-300", "D-210"], [si("Size drawn", "0.35 long", "m", "no pump chosen")])
part("P-CW-Gn", "Coolant pumps", "Two separate cooling loops, so one failure leaves the other running.", CH, ["D-320", "D-321"], [si("Size drawn", "0.35 long", "m", "no pump chosen")])
part("HX-CW-Gn", "Plate exchangers", "One for each cooling loop. The room's warm water gives its heat to the habitat's own cooling water through thin plates, and the two waters never mix.", CH, ["D-320", "D-321", "E-525"], [pr("Plate area each, G1 and G4", "1.6, 4.2", "m2", "D-321", "4.2"), si("Size drawn", "0.12 by 0.46 by 0.25", "m", "no unit chosen; place on no sheet yet")])
part("A-Gn", "Air ducts", "Cool, dry air goes along the room, across every shelf and back to the coil.", CH, ["D-311", "D-400"], [pr("Each main duct: G1, G2, G3, G4", "0.74, 0.81, 1.70, 1.93", "m2", "D-311", "1.93"), pr("Air speed across the leaves, G4", 0.52, "m/s", "D-311", "0.52")])
part("HX-Gn", "Cooling coil and fans", "Two fans push air through a filter and a cold coil. The coil takes out heat and water.", CH, ["D-310", "D-311"], [pr("Air moved, G4", 11.6, "m3/s", "D-311", "11.6"), pr("Each fan, G4", 6.8, "kW", "D-311", "6.8"), si("Size drawn", "2.4 by 1.6 by 0.5", "m", "no unit chosen")])
part("PNL-Gn", "Power panels", "The normal supply and section A stand on one side of the hatch, section B on the other, so one fire can't take both.", ON, ["D-400", "E-181", "DR-70"], [wo("Widths", "1.63 and 0.81", "m", "drawn to scale on D-400"), wo("Depth", 0.51, "m", "drawn to scale on D-400"), ch("Height", 1.9, "m")])
part("WM-Gn", "Water mist", "Fixed nozzles that put out a fire with fine mist. A growth room has no open flame, but the air is rich in oxygen.", CH, ["D-620"], [ch("Nozzles drawn", 8, "", "number not decided")])
part("PBA", "Breathing sets and fire kit", "Escape breathing sets, smoke masks, an extinguisher and a carbon dioxide kit hang at every room exit.", ON, ["D-700", "D-610"], [pr("Breathing set lasts at cabin pressure", 53.8, "min", "D-700", "last about 53.8 min")])
part("PSV-Gn", "Relief valves", "Two per room. If pressure climbs too high they let air out, and one can stick without harm.", ON, ["D-400", "D-611"], [pr("Opens at", 73.0, "kPa", "D-611", "73.0 kPa")], "HOLD 65")
# ---- spine
part("MDP-01", "Main power board", "All the power from the reactors comes in here and goes out to the rooms.", ON, ["D-206"], [pr("Longest it may be", 2.35, "m", "D-206", "must fit its 2.35 m slot"), pr("Depth and height", "0.97, 2.29", "m", "D-206", "0.97, 2.29")], "HOLD 127")
part("ESB-01", "Essential power board 1", "Feeds what must never stop: fans, pumps and controls. It has its own switch to backup power.", ON, ["D-206", "D-210"], [pr("Depth and height", "1.22, 2.29", "m", "D-206", "1.22, 2.29")])
part("ESB-02", "Essential power board 2", "The second essential board, at the other end of the spine, so one fire can't take both.", ON, ["D-206", "D-210"], [pr("Depth and height", "1.22, 2.29", "m", "D-206", "1.22, 2.29")], "HOLD 128")
part("TK-W-RES", "Water reserve", "Water for the growth rooms if the habitat's supply stops.", CH, ["D-301"], [pr("Holds at most", 595, "L", "D-301", "595 L at maximum fill"), pr("Tank, gross", 0.70, "m3", "D-301", "0.70 m3 gross")])
part("A-SP", "Spine duct and services", "Air, cables and pipes run above and beside the walkway.", CH, ["E-165", "D-206"], [pr("Height left overhead", 0.345, "m", "E-165", "overhead 0.345 m high"), pr("One duct", 0.295, "m across", "E-165", "one duct 0.295 m")], "HOLD 75")
part("FC-SP", "Spine fan coils", "Keep the corridor at a steady temperature.", CH, ["D-206"], [pr("How many, by segment", "5, 3, 3", "", "D-206", "5, 3, 3 on TCS-HAB")], "HOLD 137")
# ---- commons
G = lambda w: pr("Footprint", w, "m", "D-512", w)
part("CO-C1", "Combination oven", "Bakes, roasts and steams: bread, roast potatoes, vegetables.", ON, ["D-510", "D-512"], [G("0.655 x 0.621"), pr("Based on", "Rational iCombi Pro XS", "", "D-512", "Rational iCombi Pro XS 6-2/3 E"), pr("Power", 5.7, "kW", "D-512", "5.7")])
part("HOB-C1", "Induction hob and griddle", "Flatbreads and pancakes. No open flame and no deep frying.", ON, ["D-510", "D-512"], [G("0.4 x 0.7"), pr("Power", 7, "kW", "D-512", "HOB-C1  7 kW")])
part("PC-C1", "Pressure cookers", "Water boils at 84.5 C here, too cool for beans. These get food to about 106 C.", ON, ["D-510", "D-512", "DR-96"], [G("0.4 x 0.4"), pr("Size", 15, "L", "D-512", "Electric pressure cooker 15 L")])
part("CS-C1", "Cold store", "The fridge and freezer.", ON, ["D-510", "D-512"], [G("0.7 x 0.8")])
part("PL-C1", "Potato peeler", "Scrubs and peels potatoes.", ON, ["D-510", "D-512"], [G("0.435 x 0.635")])
part("MX-C1", "Mixer", "Bread and pasta dough.", ON, ["D-510", "D-512"], [G("0.49 x 0.6")])
part("DH-C1", "Food dehydrator", "Dries fruit, herbs and leftovers so they keep.", ON, ["D-510", "D-512"], [G("0.438 x 0.521")])
part("HW-C1", "Hot water", "For tea, coffee and quick meals.", ON, ["D-510", "D-512"], [G("0.21 x 0.51")])
part("VP-C1", "Vegetable cutter", "Slices, dices and grates.", ON, ["D-510", "D-512"], [G("0.35 x 0.32")])
part("SAN-C1", "Washing sink and spinner", "Salad and vegetables are washed and sanitized here before anyone eats them.", ON, ["D-510", "D-512"], [G("1 x 0.6")])
part("DW-C1", "Dishwasher", "Cleans with hot water alone, so no chemical gets into the water loop.", ON, ["D-510", "D-512", "DR-55"], [G("0.6 x 0.61")], "HOLD 124")
part("HWS-C1", "Hand-wash sink", "Hands first.", ON, ["D-510"], [wo("Footprint", "0.5 x 0.4", "m", "drawn to scale on D-510")])
part("WT-C1", "Work tables", "Room to prepare food for 15, with the cutter-mixer and peanut sheller.", ON, ["D-510", "D-512"], [G("2.4 x 0.7")])
part("HD-C1", "Cooking hood", "Catches steam and grease. If it senses heat or smoke it cuts the power and releases water mist.", ON, ["D-510", "D-500"], [pr("Height", 2.0, "m", "D-510", "hood 2.0 m")])
part("PNL-GAL-C1", "Galley power", "Turns the base's direct current into the kind the machines use, and makes them take turns.", ON, ["D-510", "D-512"], [pr("Most it draws at once", 13.5, "kW", "D-512", "13.5")], "HOLD 124")
part("BIN-R-C1", "Food waste bin", "Scraps go back to the plants through the digester.", ON, ["D-510", "D-512"], [G("0.4 x 0.4")])
part("DINING", "Dining tables", "One place where all 15 can eat together.", CH, ["E-340", "DR-27"], [wo("Floor set aside", 16.6, "m2", "E-340 room rule R3"), ch("Seats drawn", 16, "")])
part("STORES", "Food stores", "Packaged food and the harvest: the reserve that covers a failed crop or a late ship.", CH, ["E-340", "E-443"], [wo("Floor needed", 35.1, "m2", "E-340 room rule R3")])
part("MUSH-C1", "Mushroom room", "Mushrooms grow on wheat straw and bran, so waste becomes food.", CH, ["D-500"], [pr("Straw and bran", 5.07, "kg a day", "D-500", "5.07"), wo("Floor needed", 5.9, "m2", "E-340 room rule R3"), ch("Blocks drawn", 40, "")])
part("BR-C1", "Digester", "Microbes break down roots, stems and food scraps in a closed tank. What comes out feeds the crops again.", CH, ["D-500", "D-501"], [pr("Working volume", 2.75, "m3", "D-500", "2.75 m3 working"), ch("Shape drawn", "1.25 across, 2.41 high", "m", "gives 2.76 m3")], "HOLD 146")
part("TOX-C1", "Thermal step", "Dries and burns what the digester leaves, sealed in its own box. The ash holds potassium the plants need.", CH, ["D-500", "D-501"], [pr("Runs at", 850, "C", "D-501", "850 degC for 2 s"), si("Box drawn", "0.9 by 0.9 by 1.6", "m", "not sized")], "HOLD 149")
part("NIT-C1", "Nitrifier", "Bacteria turn ammonia into nitrate, the form that lettuce and peppers can use.", CH, ["D-501"], [pr("Tank", 0.50, "m3", "D-501", "tank 0.50 m3")])
part("ML-C1", "Grain mill", "Grinds wheat into flour inside a sealed box filled with carbon dioxide, because flour dust can explode.", CH, ["D-500", "D-512"], [pr("Footprint", "0.5 x 0.5", "m", "D-512", "0.5 x 0.5"), si("Sealed box drawn", "1.0 by 0.95 by 1.8", "m", "no size on any sheet"), pr("Speed", 5.9, "kg an hour", "D-512", "5.9 kg/h")])
part("PNL-C1", "Commons power panel", "Same place as in the growth rooms: beside the hatch.", ON, ["D-400", "E-182"], [ch("Height", 1.9, "m")])
part("LK-C1-01", "The Lookout", "A small room with a real window, behind its own hatch. If the window ever fails, only this room is lost. Christopher asked for it (DR-27, DR-38).", ON, ["D-400", "DR-27", "DR-38"], [wo("Room drawn", "2.4 by 3.0", "m", "drawn to scale on D-400"), si("Window drawn", 1.5, "m", "panes and shutters not decided")], "HOLD 76")
# ---- outside
part("COVER", "Soil cover", "Local soil in bags stops small meteorites and cuts radiation. Bags lie over the top half of a room and stand as a wall beside it, because they can't hang under a round shell. Each bag is 1.0 x 0.5 x 0.5 m and weighs about 375 kg.", CH, ["D-802", "D-611", "D-801"], [pr("At least", 0.5, "m", "D-611", "regolith cover at least 0.5 m")], "HOLD 178")
part("DECK", "Soil deck (Moon)", "A light aluminium deck on glass-epoxy posts. It carries the soil, so nothing presses on the foil blanket under it.", CH, ["D-802", "E-501"], [pr("Post height", 0.15, "m", "D-802", "0.15 tall"), pr("Posts apart", 1.0, "m", "D-802", "1.0 apart"), pr("Sheet", 0.8, "mm", "D-802", "waved sheet 0.8 mm"), pr("Whole base", 8.1, "t", "D-802", "8.1")], "HOLD 185")
part("FSP", "Reactors", "Four small fission units about 3 km away. By others; the shape is a stand-in, shown at its true distance.", BY, ["D-401", "D-403"], [pr("Distance", 3.06, "km", "D-403", "3.06")], "HOLD 105")
part("RAD-MAIN", "Main radiators", "Get rid of nearly all the heat from the lights, pumps and people. On Mars they must be cleaned of dust.", BY, ["D-403", "E-433"], [pr("Area on Mars", "813 to 1,473", "m2", "D-403", "813 to 1,473"), pr("Area on the Moon, laid flat", "796 to 816", "m2", "E-433", "Moon flat 796 clean, 816 dusty")])
part("E-FSP", "Power cables", "One cable run from each reactor, so losing one leaves three. They lie on the ground on the Moon and are buried on Mars.", ON, ["D-204", "D-401", "D-403"], [pr("Runs", 4, "", "D-204", "one channel per fission unit"), pr("Voltage", "3,000", "V", "D-204", "3 kV ac")])
part("MARK", "Marker posts", "Show where each room will sit, and that the ground there was checked for buried rock.", CH, ["D-801"], [], None)
part("BED", "Packed bed", "The rooms rest on packed soil, shaped to the round shell. A narrower bed would let a room sag too far under its soil.", CH, ["D-802", "D-801", "E-499"], [pr("Width", "6.00", "m", "D-802", "bed 6.00 wide"), pr("Depth at the edges", 1.44, "m", "D-802", "1.44 m deep")], "HOLD 179")
part("STAND", "Corridor stands", "Hold the corridor level with the doorways. If the rooms rest on the ground, the bottom of the corridor is over 2 m up.", CH, ["D-801", "E-484"], [wo("Height under the corridor", 2.13, "m", "E-484 amendment A3")], "HOLD 179")
part("CRANE", "Crane", "Lifts room halves and reactors. Nobody has chosen one. This see-through shape only shows that something has to do the job.", CH, ["D-801", "E-484"], [wo("Lift needed on Mars, with 25% to spare", 51.0, "kN", "E-484 part A"), wo("Lift needed on the Moon, with 25% to spare", 22.3, "kN", "E-484 part A")], "HOLD 175")
part("CARRIER", "Carrier", "Takes each half from the landing pad to the base. Nobody has chosen one.", CH, ["D-801", "E-484", "D-403"], [wo("Heaviest half", 9.5, "t", "E-484 part A")], "HOLD 175")
part("DIGGER", "Digger", "Grades the beds and fills soil bags. The plan has eight. The shape is a stand-in.", CH, ["D-801", "E-484"], [ch("How many", 8, "", "doubled after four proved too slow (E-484)")], "HOLD 178")
part("INSUL", "Insulation", "Goes over every shell after landing and before the soil. On Mars it is aerogel: 75 mm on the growth rooms, 50 mm on the rest. On the Moon it is a thin foil blanket that must lie loose.", CH, ["D-802", "D-400", "D-801"], [pr("Mars growth rooms, aerogel", 75, "mm", "D-802", "75 mm aerogel")], None)
part("PAD", "Landing pad", "Far enough that a landing doesn't sandblast the base.", BY, ["D-401", "D-403"], [pr("Distance", 2.0, "km", "D-403", "2.0")], "HOLD 106")
part("RAD-EM", "Emergency radiator", "If the main cooling fails, this panel alone can shed the heat that keeps the crops alive.", CH, ["D-330", "D-403", "DR-66"], [pr("Area on Mars", "about 250", "m2", "D-403", "about 250"), pr("Area on the Moon", "140 to 144", "m2", "D-401", "140 to 144")], "HOLD 55")
part("EB", "Battery bays", "Batteries carry the essential loads for an hour. They sit outside the shells, so a battery fire stays outside.", CH, ["D-210", "D-620"], [pr("Each bay", 105.6, "kWh", "D-210", "105.6 kWh"), si("Box drawn", "2.2 by 1.2 by 1.6", "m", "")])
part("RVT", "Heater gas banks", "Oxygen and methane for heaters that need no power. They are kept apart, behind soil walls.", CH, ["D-340", "D-620", "D-400"], [pr("Soil walls", 1.5, "m high", "D-620", "1.5 m walls"), pr("From any shell, at least", 10, "m", "D-400", "at least 10 m from any shell")])
part("CO2-MA", "Carbon dioxide intake", "Mars air is mostly carbon dioxide, so crops can breathe it once it is filtered and compressed.", CH, ["D-403"], [pr("Crops need", 9.0, "kg a day", "D-403", "9.0"), si("Box drawn", "2 by 2 by 2", "m", "")], "HOLD 107")
part("DL-M-01", "Dust lock", "Moon only. Air blows dust off people before they enter the food rooms.", ON, ["D-406"], [pr("Length and width", "1.6 and 2.2", "m", "D-406", "1.6 m long, 2.2 m across")], "HOLD 113")
part("HAB", "Crew habitat", "Where the crew sleep and work. Someone else designs it, so only an empty outline is shown.", BY, ["D-400", "D-700"], [pr("Connector", "about 20", "m", "D-400", "about 20 m, not to scale")], "HOLD 163")
part("CREW", "Person", "A 1.75 m figure, for scale only.", CH, ["E-124"], [ch("Height", 1.75, "m")])

part("TC-Gn", "Tray cart", "Mars only, in the three rooms without a robot. It carries four trays at a time to the robot in G1, and brings them back washed and replanted. Its top deck is level with a tray on the lift, so a tray slides across and nobody lifts one. Carrying them by hand, one at a time, would take twice as long (E-532).", ON, ["D-415", "E-532"], [pr("Trays", 4, "", "D-415", "crew push the cart, 4 trays"), pr("Long and wide", "1.28 by 0.62", "m", "D-415", "1.28 x 0.62"), pr("Loaded", 110, "kg", "D-415", "110; 63, 166"), pr("Push up the door ramp on Mars", 63, "N", "D-415", "110; 63, 166"), pr("Crew time for all three rooms", 30, "min a day", "D-415", "29.6 of 102.4")], "HOLD 125")
CARTTEXT = {"TEL-Gn": "Eight of these, two to a mast, bring trays down from the upper racks to hand height. A small drive on each one draws the hooked row forward one place (E-523). This room has no robot on Mars, so a crew member slides each tray onto a cart, and the cart goes to the robot in G1 (E-532). Only one lift is down at a time. The others hold the replanted trays until the row is empty.", "HS-Gn": "A place to set a tray down while the cart is away.", "TRY-Gn": "One tray for every crop, with a tag the robot in G1 can read."}
for k, v in CARTTEXT.items(): P[k]["cart"] = v
# what each part is made of (E-529), read from the results, never typed here
_M = {r["id"]: r["now"] for r in json.load(open(EV + "/E529/results_E529.json"))["list"]}
_N = {"Ti-2": ("titanium grade 2", "D-805"), "316L": ("stainless steel 316L", "D-805"), "6061-T6": ("aluminium 6061-T6", "D-806"), "5052-H32": ("aluminium 5052-H32", "D-805"), "2195-T8": ("Al-Li 2195-T8", "D-806"), "A-286": ("steel A-286", "D-806"), "AA-8030": ("aluminium AA-8030", "D-805"), "fused silica": ("fused silica", "D-806"), "para-aramid": ("para-aramid", "D-806"), "silica aerogel": ("silica aerogel", "D-806"), "polyimide film": ("polyimide film", "D-806")}
MADE = {"SHL-Gn": "ST-01", "SHL-C1": "ST-01", "SHL-SP": "ST-02", "RAIL-SP": "ST-08", "HT": "ST-06", "HT-N": "ST-01", "MPEV-Gn": "DU-03", "GJ": "ST-12", "XO": "ST-02", "FLR": "ST-03", "RK-Gn": "ST-05", "RKU-Gn": "ST-05", "TRY-Gn": "CR-01", "LED-Gn": "CR-03", "TSD-Gn": "CR-04", "CUT-Gn": "CR-04", "WSH-Gn": "CR-04", "TK-TM-Gn": "TK-05", "TK-NS-Gn": "TK-01", "NS-Gn-04": "PI-01", "NS-Gn-02": "PI-01", "NS-Gn-01": "PI-01", "TK-CD-Gn": "TK-01", "TK-STK-Gn": "TK-02", "P-NS-Gn": "HX-07", "P-CW-Gn": "HX-07", "HX-CW-Gn": "HX-02", "A-Gn": "DU-01", "HX-Gn": "HX-01", "WM-Gn": "PI-14", "PSV-Gn": "PI-23", "TK-W-RES": "TK-04", "A-SP": "DU-01", "BR-C1": "TK-08", "NIT-C1": "TK-01", "WT-C1": "CR-05", "LK-C1-01": "ST-14", "COVER": "CO-03", "DECK": "ST-10", "RAD-MAIN": "HX-05", "RAD-EM": "HX-05", "E-FSP": "EL-01", "STAND": "ST-09", "RVT": "TK-09", "DL-M-01": "ST-13"}
LABEL = {"GJ": "Bolts made of", "LK-C1-01": "Panes made of", "COVER": "Bags made of", "RVT": "Bottle liners made of", "E-FSP": "Conductors made of"}
for k, i in MADE.items(): t, sh = _N[_M[i]]; P[k]["sizes"].append(pr(LABEL.get(k, "Made of"), t, "", sh, t))
# how it comes apart (E-533, D-807)
_J3 = json.load(open("/home/claude/e533w/results_E533_A3.json")); _A3 = {a["id"]: a["choice"] for a in _J3["A"]}; _T3 = {"none": "drip hose bends away, nothing to open", "bolt": "wrench fitting", "clamp": "hand clamps, pipe emptied first", "clampd": "hand clamps, pipe emptied first", "clampv": "hand clamps, a valve each side", "dry": "quick disconnect", "dryti": "quick disconnect", "lid": "hand lid", "weld": "welded, not opened", "band": "hand band clamp"}
_S3 = {"none": "none: the hose bends away", "weld": "weld", "bolt": "face-seal fitting, wrench", "clamp": "hand clamp", "clampd": "hand clamp, drain cock", "clampv": "hand clamp, 2 valves, drain", "dry": "quick disconnect, steel", "dryti": "quick disconnect, Ti and PTFE", "lid": "housing with a hand lid", "band": "hand band clamp"}
APART = {"P-NS-Gn": ("J01", 1), "P-CW-Gn": ("J09", 1), "HX-CW-Gn": ("J12", 0), "HX-Gn": ("J12", 0), "NS-Gn-04": ("J03a", 0), "NS-Gn-02": ("J03a", 0), "NS-Gn-01": ("J03b", 0), "TK-CD-Gn": ("J05", 1), "TK-STK-Gn": ("J07", 0), "TRY-Gn": ("J04", 0), "F-NS-Gn": ("J02", 0), "BR-C1": ("J17", 1), "WM-Gn": ("J19", 0)}
for k, (j, plug) in APART.items():
    if k in P: P[k]["sizes"].append(pr("Comes apart", _T3[_A3[j]] + ("; power plug" if plug else ""), "", "D-807", _S3[_A3[j]]))
for k, t in {"LED-Gn": ("power plug; quick disconnect on its cooling", "keyed plug"), "TSD-Gn": ("power plug, hand catches", "keyed plug"), "E-FSP": ("bolted: no plug is big enough", "bolted lug, torque mark"), "A-Gn": ("bolted flanges, not opened in service", "bolted flange")}.items():
    if k in P: P[k]["sizes"].append(pr("Comes apart", t[0], "", "D-807", t[1]))
print("comes apart:", sum(any(s[0] == "Comes apart" for s in p["sizes"]) for p in P.values()))
for q, i in (("Made of, on Mars", "CO-02"), ("Made of, on the Moon", "CO-01")): t, sh = _N[_M[i]]; P["INSUL"]["sizes"].append(pr(q, t, "", sh, t))

# ---- crops by room: rack places from E-482 (the crop plan of E-340 fitted to the racks once the crossovers moved) and the upper blocks (D-410)
_P = json.load(open(EV + "E482/results_E482_A2.json")); PLAN, HOLDS = _P["plan"], _P["holds"]
TIER = {"G1": {"white_potato": 8}, "G2": {"dry_bean": 6, "peanut": 2}, "G3": {"peanut": 2, "wheat": 6}, "G4": {"wheat": 8}}
for g, t in (("G1", "8 potato"), ("G2", "6 bean, 2 peanut"), ("G3", "2 peanut, 6 wheat"), ("G4", "8 wheat")): assert t in DR("D-410"), t
rooms = {}
for g, crops in PLAN.items():
    trays = {c: n // 2 if c == "pepper" else n for c, n in crops.items()}   # pepper takes the full height: one tray for two places
    low = {c: trays[c] - 8 * TIER[g].get(c, 0) for c in trays}; free = HOLDS[g] - sum(crops.values()); assert free >= 0 and min(low.values()) >= 0
    rooms[g] = dict(plan_places=crops, plan_trays=trays, lower=low, tier=TIER[g], empty=free, lower_trays=sum(low.values()) + free, pepperFrom=12)
DUCT = {"G1": 0.74, "G2": 0.81, "G3": 1.70, "G4": 1.93}; STK = {"G1": [30, 26, 60], "G2": [40, 34, 79], "G3": [56, 47, 111], "G4": [60, 50, 119]}
for g in rooms:
    rooms[g].update(duct_m2=DUCT[g], stock_L=STK[g]); assert f"{DUCT[g]:.2f}" in DR("D-311") and " / ".join(map(str, STK[g])) in DR("D-302")
json.dump(dict(schema="base/1", release="E-502", note="AI safety gate not yet passed; human review required (DR-25). Nothing here is built or measured.", parts=P, rooms=rooms), open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("parts", len(P), "sizes", sum(len(p["sizes"]) for p in P.values()), "printed", sum(s[3] == "printed" for p in P.values() for s in p["sizes"]), "| printed text not found:", bad)
for g in rooms: print(g, rooms[g]["lower"], "tier", rooms[g]["tier"], "empty", rooms[g]["empty"], "lower sum", sum(rooms[g]["lower"].values()))
for i, p in P.items():
    for s in p["src"]:
        if s.startswith("E-") and s not in ROW or s.startswith("DR-") and s not in DEC: print("missing source", i, s)
