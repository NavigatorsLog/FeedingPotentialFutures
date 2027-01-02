"""Rev B drawing set (DS-001). Generates D-001, D-002, D-100, D-200, D-300, D-310 plus the review decoy D-205.
Every number comes from plant_model.json / E-049 results / catalog values listed in registry_e058.json."""
import json, hashlib, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_draw import Sheet, LS, HOLDS
LS["HFE"] = ("#7d3c98", (0, (7, 2, 1, 2)), 1.6, "HFE  outside coolant, low-freeze (TCS-EM), dash-dot")  # DR-65
LS["WW"] = ("#6b6b2f", (0, (4, 1.5, 1, 1.5, 1, 1.5)), 1.4, "galley wastewater, lines WW-C1-01 and WW-SP-01, dash-dot-dot")  # E-187
# Rev BN: new galley holds take the next free numbers after the last register entry (Rev BL ends at HOLD 120); Rev BM wrongly used 77 to 80, already taken (E-145 correction)
NEWH = {"Galley feed on D-200 and the Moon and Mars load-shed tiers": (121, "OI-247"), "Dishwasher sanitizer that suits the water-recovery loop": (122, "OI-248"),
        "Timed cooking trial of all dishes at cabin pressure": (123, "OI-249"), "Products for the galley panel and dishwasher; steel sheller build; inverter mass": (124, "OI-250"), "Timed tray carry and hatch trial for the Mars shared cell": (125, "OI-251"), "Aluminium termination qualification for the thin oxygen-rich cabin (lugs, creep, joint arcing)": (126, "OI-98"), "Maker confirmation of a custom enclosure for the named direct-current breakers within the spine wall run": (127, "OI-98"), "Second backup feed through the far-end connector (habitat interface)": (128, "OI-102"), "Protection relay product, dc current sensors and shunt-trip wiring": (129, "OI-98"), "Breaker short-time withstand and top instantaneous setting (maker)": (130, "OI-98"), "Converter station trip delay coordinated above the main relay": (131, "OI-98"), "Ride-through dc-dc converter product, bidirectional, sized for the whole bus": (132, "OI-128"), "Battery bays EB-01 and EB-02 sized for the ride-through packs": (133, "OI-128"), "Arc-fault and insulation settings tested in cabin air (series and parallel arcs, aluminium joints)": (134, "OI-98"), "Space-qualified converters at this power; maker check of the switchboard build (mass)": (135, "OI-252"), "Spine fan-coil unit choice and connection to the coolant headers (ratings E-167)": (136, "OI-100"), "Fan-coil duty at cabin pressure and the coolant supply temperature in the spine (maker test)": (137, "OI-100"), "Emergency loop header route to the modules (spine or outside) and its space": (138, "OI-121"), "Interface exchanger HX-EM-01 size, loop flows, temperatures and pump heads (both loops)": (139, "OI-121"), "Outside fluid: HFE-7200 stock or a qualified replacement (maker ended production)": (140, "OI-121"), "Interface exchanger HX-EM-01 maker selection (duty and conductance on D-331)": (141, "OI-121"), "Mars radiator cleaning method and interval, and panel condition check": (142, "OI-121"), "Mars radiator cleaning robot RB-EM-01: qualification in Mars dust and stowage": (143, "OI-121"), "PNL-C1 location and section separation in the commons (D-500)": (144, "OI-98"), "Smoke detector sensitivity and case B set points (maker data, tests)": (145, "OI-103"), "Recovered nutrient organic carbon and ammonium proven by test before return": (146, "OI-99"), "Drain-down completeness in HX-Gn coil and HX-CW-Gn plates proven by test": (147, "OI-138"), "Growth vessel length for the Starship payload volume": (148, "OI-102"), "TOX-C1 raw-residue mode: burnout, nitric oxide and top-up power by maker or test": (149, "OI-99"), "F-W-Gn silver and iodine removal media sized and proven by maker or test": (150, "OI-99"), "Module table, peaks and panel loads re-sized for the bigger crop plan (E-049, E-058, E-062)": (151, "OI-262"), "Room air, humidity and fan coil duty re-sized (E-166, E-188)": (152, "OI-262"), "Coolant loops, pumps and exchangers re-sized, G4 first (E-195)": (153, "OI-262"), "Room water, condensate and drain-down re-sized (E-185, E-187, E-196)": (154, "OI-262"), "Feeders, breakers and panels re-sized (E-150, E-151)": (155, "OI-262"), "Harvest cells, trays and elevators re-sized (E-141, E-143)": (156, "OI-262"), "Galley timing and crew hours on the new menu (E-144, E-148, E-215)": (157, "OI-262"), "Residue loop and nutrient return re-sized for more dry biomass (E-193, E-194)": (158, "OI-262"), "Power-free heater gas for the longer rooms (E-069)": (159, "OI-262"), "Earth chamber VC-E-01 length for the longer growth room (DR-88)": (160, "OI-262"), "Vent outlet placed in the room; room O2 analyzers powered in a power loss": (161, "OI-303"), "Hatch clear openings: modules, spine segments, far end and crossovers": (162, "OI-432"), "First habitat connector: length, route, structure and interface": (163, "OI-278"), "Earth twin loads and cooling re-sized for the bigger crop plan (DR-87)": (164, "OI-433")}   # E-337: drawn by decision DR-105 (text fixed as E-336 found, not re-reviewed)
NEWHOLDS = {}
NEWH["Battery mode switching and control logic (DR-124)"] = (165, "OI-521")
NEWH["Module thermal mass for the unpowered freeze hold (E-400)"] = (166, "OI-530")
NEWH["Thermal-mass water: titanium panels under floor, no silver (DR-154, DR-216); blanket test (E-401)"] = (167, "OI-534")
NEWH["Plant-care automation sizing: salt dissolver, room cameras, straw cutter (E-408)"] = (169, "OI-544")
NEWH["Openings through floor and ceiling for air in a leak, 0.045 m2 or more per vessel (E-475)"] = (170, "OI-574"); NEWH["What crew do in a leak too fast to reach a breathing set: mask or hatch first (E-475)"] = (171, "OI-573")
NEWH["Trip values from the chosen unit: digester, mill, heater, thermal step (E-483)"] = (172, "OI-582"); NEWH["Per-room light, air, water and feeder tables after wheat moves to G4 (E-482)"] = (173, "OI-583"); NEWH["Hatch mock-up, corridor openings and seal: tests, pressure-vessel check (E-480)"] = (174, "OI-580")
E483 = json.load(open("../E483/results_E483.json")); E482 = json.load(open("../E482/results_E482_A2.json"))
for _q, _v in (("Lander offload, crane and carrier for room halves and reactors (E-484)", (175, "OI-585")), ("Allowed leak rate and leak test for each vessel (E-484)", (176, "OI-586")), ("Robots joining, sealing and connecting the pieces, or a crew that does it (E-484)", (177, "OI-587")), ("Soil bags on the shells: holding, load on insulation, digging rate (E-484)", (178, "OI-589")), ("What the rooms and corridor stand on: packed beds, steel stands (E-484)", (179, "OI-590"))): NEWH[_q] = _v
NEWH["Running load of each room: two estimates differ by up to 8% (E-485)"] = (180, "OI-591")
NEWH["Water in crop residue at harvest: 16 to 66 kg a day, the record used two values (E-487)"] = (181, "OI-593"); NEWH["Commons fan coil condensate path and moisture duty (E-487)"] = (182, "OI-594"); NEWH["Nutrient, condensate and recovered-nutrient tank and pump sizes (E-488)"] = (183, "OI-595"); NEWH["Safety feeders E-EM, E-SYSA, E-SYSB and ride-through breakers: loads, sizes and trips (E-488)"] = (184, "OI-596"); R488 = json.load(open("../E488/results_E488.json")); R489 = json.load(open("../E489/results_E489.json")); R490 = json.load(open("../E490/results_E490.json")); P490 = json.load(open("../E490/results_post_mars.json"))
NEWH["Soil deck on the Moon: post feet, edges, dust, setting it by robot (E-501)"] = (185, "OI-601")
_W501 = json.load(open("../E501/results_E501.json"))["ways"]["P-P 5 MPa 0.15 m"]["rooms"]; _H501 = [v["settled_h"] for v in _W501.values()]; _B501 = [v["start_hold_h"] for v in _W501.values()]
NEWH["Floor, racks, door frames: review, flight shaking, ride in the ship (E-503)"] = (186, "OI-598")
R503a = json.load(open("../E503/results_E503.json"))
NEWH["Floor openings and finish: fans on, smoke, spills, litter, wear (E-507)"] = (187, "OI-603")
P507 = json.load(open("../E507/results_post_E507.json"))["picked floor"]
R507 = json.load(open("../E507/results_E507.json"))
_p5 = lambda w, k: [P507[w][g][k] for g in ("G1", "G2", "G3", "G4")]
NEWH["Leaks past the Mars insulation: 8 W/K a room, door neck and seams (E-511)"] = (188, "OI-604")
NEWH["Belt thresher: how much grain it leaves; dust test in our air; fire review (E-542)"] = (189, "OI-615"); NEWH["Hooked upper rows: pull, jam, release and drip test (E-523)"] = (190, "OI-616"); NEWH["Plant food pipes: clamp joints, gutter clogging, low-gravity drain test (E-527)"] = (191, "OI-618"); NEWH["Rails and grips: brackets on the shell frames, load test, holds in the rooms (E-527)"] = (192, "OI-617"); NEWH["Materials not yet proven: titanium in plant food, robot cables, door seals, makers' parts (E-529)"] = (193, "OI-624"); NEWH["Joints not yet proven: titanium quick disconnects, hand clamps in gloves, keys, 500 joinings (E-533)"] = (194, "OI-628"); NEWH["Repair room: chip fire test, noise and proof tests of made parts open (E-533, E-538)"] = (195, "OI-627"); NEWH["Fire water: fire test in our air, nozzles, minutes, heat at the nozzles, fire review (E-541)"] = (198, "OI-632"); NEWH["Smoke valves: build and time one, count false alarms, fire review (E-543)"] = (199, "OI-634"); NEWH["Cellar: a fire test with packed food, and a safety review (E-537, E-538)"] = (197, "OI-631"); NEWH["Sowing by a weekly CO2 forecast: holds up on new calendars in models only, narrowly (E-534)"] = (196, "OI-629"); NEWH["Mars CO2 intake: six freezers on paper; filter, dust purge and test open (E-535)"] = (107, "OI-239")   # same hold, new words: E-535 rules out the plain compressor
E523 = json.load(open("../E523/results_E523.json"))
P510 = json.load(open("../E510/results_post_E510.json")); A510 = json.load(open("../E510/results_E510.json"))["layouts"]["a: 91 panels, 50 mm deep"]["table"]; H511 = json.load(open("../E510/results_heater_E511.json")); P512 = json.load(open("../E510/results_post_E512.json")); T512 = json.load(open("../E510/results_E512.json"))
_m5 = lambda k: [A510[g][k] for g in ("G1", "G2", "G3", "G4")]
R487 = json.load(open("../E487/results_E487.json")); R486 = json.load(open("../E486/results_E486.json"))
E475 = json.load(open("../E475/results_E475.json")); T475 = {k: v["text"] for k, v in E475["times"].items()}
NEWH["Corridor: makers of bellows and seals, strength of the wall plates (E-545, E-558)"] = (75, "OI-636"); NEWH["Growth rooms: a way to reach lamps, trays and sensors 2.2 to 4.6 m above the floor (E-561)"] = (204, "OI-643"); NEWH["Growth rooms: makers and tests of clamps, sleeves and hoses; shaking in flight; rods of the air ducts (E-562)"] = (205, "OI-644"); NEWH["Growth rooms: trials with people on steps, pole and jaws; makers; cold wall and arc watch of the lamp drivers (E-563)"] = (206, "OI-646"); NEWH["Growth rooms: cooling pipes of the lamps, CW-Gn-15 to CW-Gn-18, not laid yet (E-563)"] = (207, "OI-645"); NEWH["Growth rooms: trial of jet, self-acting valve and one cooled lamp; makers; nitrogen push through the lamp pipes (E-564)"] = (208, "OI-647"); NEWH["Waste loop corner: makers, hot fan and catalyst, trial of press and pumps (E-566)"] = (209, "OI-651"); NEWH["Commons: makers and trial of sensors, lamps and sockets; safety boards and signal cables between rooms (E-567)"] = (210, "OI-652"); NEWH["Growth rooms: trial of way down, warm panels and freeze valves; the rest of the missing things (E-569)"] = (211, "OI-655"); NEWH["Corridor coolers: water that drips above 55% humidity, pan and drain or warmer water (E-550)"] = (202, "OI-639"); NEWH["Lines at the habitat door: joints closed in a suit, wall seals, frost, the neighbour's side (E-554)"] = (203, "OI-640"); NEWH["Signs and escape lights: sensors that say which air is bad, wiring, lamp test, glow (E-547)"] = (200, "OI-637"); NEWH["Surface lock: insulation, heat, meteoroids, suits, planetary protection, power of pump (E-548)"] = (201, "OI-638"); NEWH["Night boost: maker of the dampers and of the fan (E-406, E-544)"] = (168, "OI-542")   # E-384
_E383 = json.load(open("../E383/results_E383.json"))["cases"]   # E-384: DR-124 battery mode figures
_orig_hl = Sheet.hold_label
REGISTER_DONE = False
PIN = json.load(open("../E338/hold_pins_RevEJ.json"))   # E-338: every hold number pinned to Rev EJ's register; first-use order can no longer renumber (OI-436 root cause)
def _hl(self, item, oi):
    if item not in NEWH:
        if item not in PIN:
            if REGISTER_DONE: return _orig_hl(self, item, oi)   # decoy sheet D-450 only: drawn after the register, numbered next free
            raise ValueError("unpinned hold item (add it to NEWH with its number): " + item)
        n = PIN[item]; HOLDS.setdefault(item, (n, oi, []))[2].append(self.m["sheet"]); self.holds[item] = (n, oi)
        lab = f"HOLD {n}"; self.m["hold_refs"].append(lab); return lab
    n, o = NEWH[item]; NEWHOLDS.setdefault(item, (n, o, []))[2].append(self.m["sheet"]); self.holds[item] = (n, o)
    lab = f"HOLD {n}"; self.m["hold_refs"].append(lab); return lab
Sheet.hold_label = _hl
E146 = json.load(open("../E146/results_E146.json"))["summary"]
_ROOMT = lambda k: json.load(open("../E485/tables/" + k + ".json")); _G4 = ("G1", "G2", "G3", "G4"); _RP = _ROOMT("E205")["SB_DR82"]; _RC = _ROOMT("peaks_e058fmt")["peak_connected"]; _R49 = _ROOMT("E049")["rules"]["R2"]["totals"]; _RK8 = _ROOMT("E188k"); _R62 = _ROOMT("e062")   # E-517
_lh = lambda f, d=1: "{:.{}f} to {:.{}f}".format(min(f(g) for g in _G4), d, max(f(g) for g in _G4), d); _R600 = (_lh(lambda g: _R62["partB"]["modules"][g]["resid_shed_kW"]), _lh(lambda g: _R62["partB"]["modules"][g]["A"]["R2_capacity_kW"]), _lh(lambda g: _R62["partA"]["modules"][g]["nonlight_design"], 0))
_RDUCT = _ROOMT("E188")["options"]["B"]["rooms"]["G4"]["day"]["V_m3_s"] / 6; _RSH = [v["share"] for v in _RK8["K1"].values()]; _RST = max(v["start_A"] for v in _RK8["K2"].values() if "start_A" in v)
E339 = json.load(open("../E339/results_E339.json")); P10 = E339["P10"]; P10E = P10["earth"]; _t8 = json.load(open("../E488/results_E488.json"))["twin"]["new"]; P10E = dict(P10E, heat_kW=_t8["heat"], chiller_kW=_t8["chiller_kW"], condenser_heat_kW=_t8["condenser_kW"], fans_kW=_t8["fans_kW"], unit_capacity_kW=_t8["each_kW"], design_day_kW=_t8["site_kW"], chiller_COP_40C=2.52); P10N = E339["P10_energy"]; P10W = E339["P10_water"]   # E-339: P10 loads and Earth cooling
_k5 = (_RP["avg_kW"] + 7.7) / (P10["connected_kW"] + 7.7); P10 = dict(P10, connected_kW=_RP["avg_kW"], growth=dict(P10["growth"], design_kW=_R49["design_kW"], target_kW=_R49["target_kW"])); _d5 = {k: P10E[k] * _k5 for k in ("chiller_kW", "fans_kW")}; P10E = dict(P10E, **_d5, design_day_kW=_RP["avg_kW"] + 7.7 + round(_d5["chiller_kW"], 1) + round(_d5["fans_kW"], 1))   # E-517: the Earth twin's load follows the room tables
r1 = lambda v: f"{v:.1f}"
E39 = json.load(open("../E561/power_E561.json")); E61 = E39; _h67 = json.load(open("../E567/totals_E567.json"))["heat_kW"]; [E61["R3"][_b].update(worst_hour=E61["R3"][_b]["worst_hour"] + _h67["busiest_hour"]) for _b in ("moon", "mars")]; E61["R7"].update(main_kW=E61["R7"]["main_kW"] + _h67["cooking_burst"], main_A=(E61["R7"]["main_kW"] + _h67["cooking_burst"]) / .152); _T39 = E39["tiers"]; _w39 = lambda b: [100 * _T39[b]["robots_high"][1], 100 * _T39[b]["robots_low"][1]]; _pz = lambda b, k: [100 * _T39[b]["paused_high"][k], 100 * _T39[b]["paused_low"][k]]
_rg = lambda v, d=1: f"{min(v):.{d}f} to {max(v):.{d}f}"; E557 = json.load(open("../E556/results_E557.json")); _A39 = {b: E61["total"][b]["average"] for b in ("moon", "mars")}; _H39 = E39["R6"]; _e39 = E39["earth"]
P10E = dict(P10E, heat_kW=_e39["heat"], chiller_kW=_e39["chiller"], condenser_heat_kW=_e39["condenser"], fans_kW=_e39["fans"], unit_capacity_kW=_e39["each"], design_day_kW=_e39["site"])   # E-539
def resolved_new(sh, item, note):  # E-146: resolve a galley hold, keeping its number
    n, o = NEWH[item]; NEWHOLDS.setdefault(item, (n, o, []))[2].append(sh.m["sheet"]); RESOLVED[item] = note
RESOLVED = {}
def resolved_hold(sh, item, oi, note):  # E-113: keep the hold number, show it resolved on D-003
    if item not in PIN: raise ValueError("unpinned resolved hold: " + item)   # E-338
    HOLDS.setdefault(item, (PIN[item], oi, []))[2].append(sh.m["sheet"]); RESOLVED[item] = note
PK = json.load(open("peaks_e058.json"))
OUT = sys.argv[1] if len(sys.argv) > 1 else "revP"; os.makedirs(OUT, exist_ok=True)
MP = "../E056/plant_model.json"; MH = hashlib.sha256(open(MP, "rb").read()).hexdigest()
M = json.load(open(MP)); N = M["nodes"]; E49 = json.load(open("../E049/E049_results.json"))["rules"]
MOD = {m["name"]: m for m in E49["R2"]["modules"]}; G = ["G1", "G2", "G3", "G4"]; TOT = E49["R2"]["totals"]; R3 = E49["R3"]
REV = "HA"; SZ = json.load(open("sizing_dr88.json")); SHEETS = [("D-001", "Drawing index, general notes and abbreviations"), ("D-002", "Symbols, line types and tag formats"), ("D-003", "Hold and open item register"), ("D-004", "Revision history (complete)"), ("D-005", "Hold register continued and open items"), ("D-006", "Revision history (continued)"),
    ("D-100", "System block diagram and interfaces"), ("D-200", "Electrical one-line diagram and load schedule"), ("D-210", "Essential buses ESB-01 and ESB-02 one-line"), ("D-201", "Moon power one-line (fission, lunar south pole)"), ("D-202", "Earth twin power one-line (Fresno area)"), ("D-203", "Mars power one-line (fission, northern mid-latitudes)"), ("D-204", "Reactor-to-base power chain and converter station (Moon and Mars)"), ("D-205", "Feeder, breaker and main bus schedule"), ("D-206", "Main board and essential bus locations"), ("D-207", "Protection, fault currents and coordination"),
    ("D-300", "Water, nutrient and condensate P&ID (typical growth module)"), ("D-301", "Water-side sizes, set points and tank fittings"), ("D-302", "Nutrient dosing and residue transfer"), ("D-303", "Plant food pipe routes in a growth room"), ("D-310", "Air, CO2, O2 and heat P&ID (typical growth module)"), ("D-311", "Growth room air and LED cold plates"),
    ("D-320", "Heat rejection P&ID (typical growth module)"), ("D-321", "Module coolant loop sizing"), ("D-330", "Emergency heat sink P&ID (TCS-EM)"), ("D-331", "Emergency loop outside P&ID (TCS-EM)"), ("D-340", "Power-free heater P&ID (typical growth module)"), ("D-400", "Pressure vessel arrangement and module section"), ("D-401", "Moon site plan (lunar south pole)"), ("D-402", "Earth twin site plan (Fresno area)"), ("D-403", "Mars site plan (northern mid-latitudes)"), ("D-404", "Hatch and crossover detail"), ("D-405", "Gravity register (Moon, Mars, Earth twin)"), ("D-406", "Dust lock at the habitat door"), ("D-407", "Earth twin chamber and saddles"), ("D-408", "Earth twin crew lock and breathing system"), ("D-409", "Earth twin cooling"), ("D-410", "Robotic harvest work cell (typical growth room)"), ("D-411", "Harvest cell equipment list and ratings"), ("D-412", "Harvest cell power and control one-line"), ("D-413", "Harvest safety cause and effect, and sequence of operations"), ("D-414", "Harvest cell details: gantry, elevator, drum, tray"), ("D-415", "Mars shared harvest cell and tray carry routes"), ("D-416", "Planting that follows the crew"), ("D-417", "Corridor: ducts, pipes, cables and wall plates"), ("D-418", "Safe openings, signs and escape lights"), ("D-419", "Surface lock"), ("D-420", "Corridor coolers and galley drains"), ("D-421", "The habitat next door"), ("D-422", "Lock and lines at the habitat door"), ("D-423", "What holds the corridor's lines"), ("D-424", "Cables and trays of a growth room"), ("D-425", "What holds the pipes of a growth room"), ("D-426", "How a person reaches high things in a growth room"), ("D-427", "Cooling water of the lamps"), ("D-428", "Waste loop corner of the commons"), ("D-429", "Cables, sensors and lamps of the commons"), ("D-430", "Way under the growth room floor"), ("D-500", "Commons process P&ID: residue loop, thermal step, mill"), ("D-501", "Residue loop flows and sizing"), ("D-510", "Galley plan and cooking-line elevation"), ("D-511", "Galley crop-to-plate flow"), ("D-512", "Galley equipment list and power"), ("D-513", "Commons floor plan and cellar"), ("D-514", "Commons services, smoke and fire water"), ("D-515", "Thresher, dryer and root store: controls"),
    ("D-600", "Safety functions and cause and effect matrix"), ("D-610", "Safety requirements, set points and interfaces"), ("D-611", "Design basis, materials and enriched-oxygen test plan"), ("D-612", "Alarm and trip set points"), ("D-620", "Fire, pressure and explosion protection"), ("D-621", "Fire water: sets, pipes and nozzles"), ("D-622", "Smoke valves: make, wiring and false alarms"), ("D-700", "Spine air and safety devices, alarms, egress routes and storm path"), ("D-800", "Adoption variants and partner interfaces"), ("D-801", "Build and start-up sequence"), ("D-802", "Soil cover, deck and beds (Moon and Mars)"), ("D-803", "Floor structure and air ducts"), ("D-804", "Handrails and grips"), ("D-805", "Materials: pipes, ducts, wires and tanks"), ("D-806", "Materials: structure, cover, seals and crop hardware"), ("D-807", "Joints that open by hand"), ("D-808", "Replacement parts: shelf, mill, printer")]
TOTAL = len(SHEETS); IDX = {s: i + 1 for i, (s, _) in enumerate(SHEETS)}; MANI = []
f3 = lambda v: f"{v:,.3f}"; f1 = lambda v: f"{v:,.1f}"; f0 = lambda v: f"{v:,.0f}"; f2 = lambda v: f"{v:,.2f}"
CROPS = {g: ", ".join(c.replace("_", " ") for c in MOD[g]["crops"]) for g in G}
def S(num):
    s = Sheet(num, dict(SHEETS)[num], IDX[num], TOTAL, REV, MH, date="2027-01-02"); s.checked = "E-569 AI checks; safety gate not yet passed (DR-25)"; return s
def head(sh, sub=None):
    sh.t(0.45, 10.45, f"{sh.m['sheet']}  {sh.m['title']}", size=12, weight="bold", role="ref")
    if sub: sh.t(0.45, 10.22, sub, size=7.5, role="ref", color="#333333")
_H152 = "Room air, humidity and fan coil duty re-sized (E-166, E-188)"; _H153 = "Coolant loops, pumps and exchangers re-sized, G4 first (E-195)"
_H154 = "Room water, condensate and drain-down re-sized (E-185, E-187, E-196)"; _H156 = "Harvest cells, trays and elevators re-sized (E-141, E-143)"
_H157 = "Galley timing and crew hours on the new menu (E-144, E-148, E-215)"; _H158 = "Residue loop and nutrient return re-sized for more dry biomass (E-193, E-194)"
_H159 = "Power-free heater gas for the longer rooms (E-069)"
EARLIER_MARK = {}   # E-365 (OI-502)
_head0 = head
def head(sh, sub=None):
    _head0(sh, sub)
    it = EARLIER_MARK.get(sh.m["sheet"])
    if it:
        lab = {_H152: "HOLD 152", _H153: "HOLD 153", _H154: "HOLD 154", _H156: "HOLD 156", _H157: "HOLD 157", _H158: "HOLD 158", _H159: "HOLD 159"}[it]   # plain text: D-005's register lists the hold; registering it here adds a sheet hold table that collides
        x0, y0 = {"D-410": (5.75, 10.44), "D-510": (4.85, 10.44)}.get(sh.m["sheet"], (0.45, 10.04))   # clear strips found from the Rev ER sheet records
        sh.t(x0, y0, f"Values on this sheet stay on the earlier crop plan until {lab} is done: {it.split(' (')[0][0].lower() + it.split(' (')[0][1:]}.", size=7, role="ref", color="#9a3412")
def notes(sh, x, y, items, title="Notes", w=5.4, size=6.5):
    sh.t(x, y, title, size=8, weight="bold", role="ref"); yy = y - 0.2
    for k, (s, src) in enumerate(items):
        f = min(1.0, size / 6.5); lines = wrap(s, int((w - 0.22) / (0.047 * (0.5 + f / 2)))); sh.t(x, yy, f"{k + 1}.", size=size, role="ref")
        for j, ln in enumerate(lines): sh.t(x + 0.22, yy, ln, size=size, src=src, role="note"); yy -= 0.15 * f
        yy -= 0.03
    return yy
def wrap(s, n):
    out, cur = [], ""; s = s.replace("HOLD ", "HOLD\u00a0")
    for wd in s.split(" "):
        if len(cur) + len(wd) + 1 > n and cur: out.append(cur); cur = wd
        else: cur = (cur + " " + wd).strip()
    return [ln.replace("\u00a0", " ") for ln in out + [cur]]
def save(sh, name, **kw):
    m = sh.finalize(os.path.join(OUT, name), **kw); m["file"] = name + ".png"; MANI.append(m)
    json.dump(m, open(os.path.join(OUT, f"manifest_{m['sheet']}.json"), "w"), indent=0)

from matplotlib.patches import Rectangle
PKM = PK["peaks"]
E62 = json.load(open("e062_out.json")); A62 = E62["partA"]["modules"]; B62 = E62["partB"]["modules"]
for _g in G:
    MOD[_g] = dict(MOD[_g]); MOD[_g]["design_kW"] = A62[_g]["design_kW"]; MOD[_g]["target_kW"] = A62[_g]["target_kW"]
    PKM[_g] = dict(PKM[_g]); PKM[_g]["peak_design"] = A62[_g]["peak_design"]
# E-340: bigger crop plan (DR-87) values for the power sheets; thermal, air and water sheets keep the earlier basis (HOLDs 152 to 154)
E49P = json.load(open("../E485/tables/E049.json"))["rules"]; MODP = {m["name"]: dict(m) for m in E49P["R2"]["modules"]}; TOTP = E49P["R2"]["totals"]; R3P = E49P["R3"]
PKP = json.load(open("../E485/tables/peaks_e058fmt.json")); PKMP = {_g: dict(_v) for _g, _v in PKP["peaks"].items()}; A62P = json.load(open("../E485/tables/e062.json"))["partA"]["modules"]
for _g in G:
    MODP[_g]["design_kW"] = A62P[_g]["design_kW"]; MODP[_g]["target_kW"] = A62P[_g]["target_kW"]; PKMP[_g]["peak_design"] = A62P[_g]["peak_design"]
CROPSP = {g: ", ".join(c.replace("_", " ") for c in MODP[g]["crops"]) for g in G}; E205P = json.load(open("../E485/tables/E205.json"))
_P9 = (MOD, PKM, PK, TOT, R3, CROPS)
def _p10():
    global MOD, PKM, PK, TOT, R3, CROPS; MOD, PKM, PK, TOT, R3, CROPS = MODP, PKMP, PKP, TOTP, R3P, CROPSP
def _p9():
    global MOD, PKM, PK, TOT, R3, CROPS; MOD, PKM, PK, TOT, R3, CROPS = _P9
def bnd(sh, x0, y0, x1, y1):
    sh.line("BND", [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)], arrow=False)

# ---------------- D-002 ----------------
sh = S("D-002"); head(sh, "Symbols, line types, tag formats and instrument letters used anywhere in the set.")
syms = [("tank", "Tank (nutrient, condensate)"), ("stock", "Stock solution tank (small)"), ("pump", "Pump (triangle points to discharge)"), ("fan", "Fan"), ("coil", "Cooling and dehumidifying coil (heat removed)"),
        ("heater", "Heater or thermal step (heat added)"), ("filter", "Filter (diamond, dashed element)"), ("valve", "Isolation valve"), ("check_valve", "Check valve (flow toward the filled side)"), ("orifice", "Restriction orifice (fixed flow limit)"), ("control_valve", "Control valve (actuated)"),
        ("damper", "Damper (manual)"), ("smoke_damper", "Smoke and fire damper (motor actuated)"), ("tray", "Crop tray (root zone)"), ("led", "LED light bar"), ("reactor", "Bioreactor vessel (agitated)"),
        ("box", "Equipment item (named inside)"), ("source", "System by others (double border)"), ("block", "Module or system block"), ("breaker", "Circuit breaker"), ("ats", "Automatic transfer switch (N normal, B backup)"),
        ("instrument", "Field-mounted instrument (ISA bubble)"), ("dot", "Connection (lines join)"), ("psv", "Pressure relief valve (spring)"), ("bfp", "Backflow preventer (reduced-pressure assembly)"), ("hatch", "Pressure-tight hatch (normally closed, self-closing)"), ("shell", "Pressure vessel shell (section)"),
        ("backdraft_damper", "Backdraft damper (gravity; closes on reverse flow)"), ("fpv", "Freeze protection valve (self-acting, no power)"),
        ("mvv", "Millivolt gas valve (thermopile powered)"), ("efv", "Excess-flow valve (shuts on line break)"), ("regulator", "Self-acting pressure regulator"), ("burner", "Gas burner (flame)")]
for i, (typ, name) in enumerate(syms):
    col, row = i % 3, i // 3; x = 0.9 + col * 3.4; yy = 9.6 - row * 0.6
    kw = dict(letters="AT", loop="101") if typ == "instrument" else {}
    if typ in ("block", "source"): kw = dict(w=0.9, h=0.45)
    if typ == "reactor": kw = dict(w=0.4, h=0.55)
    if typ == "box": kw = dict(w=0.8, h=0.4)
    if typ in ("tray", "led"): kw = dict(w=0.8)
    sh.sym(typ, x, yy, **kw); sh.t(x + 0.62, yy - 0.03, name, size=6.5, role="ref")
yo = 9.6 - 11 * 0.6
sh.offsheet(0.6, yo, "D-300", None); sh.t(1.4, yo - 0.03, "Off-sheet connector (points in flow direction; names the sheet)", size=6.5, role="ref")
sh.t(5.6, yo - 0.03, "HOLD 1", size=6, role="ref", weight="bold", color="#922b21", bbox=dict(boxstyle="round,pad=0.15", fc="#fdedec", ec="#922b21", lw=0.7)); sh.t(6.2, yo - 0.03, "Hold tag (set-wide number; register on D-003)", size=6.5, role="ref")
sh.m["symbol_legend"] = [t for t, _ in syms] + ["offsheet"]
sh.t(10.9, 9.95, "Line types (all sheets)", size=8, weight="bold", role="ref")
for i, k in enumerate(LS):
    yy = 9.7 - i * 0.15; sh.ax.plot([10.9, 11.5], [yy, yy], color=LS[k][0], ls=LS[k][1], lw=LS[k][2]); sh.t(11.62, yy - 0.04, LS[k][3], size=6.5, role="ref")
sh.t(10.9, 9.7 - len(LS) * 0.15 - 0.02, "In monochrome prints the service is also given by the line number prefix.", size=6.5, role="ref")
yt = sh.table(10.9, 6.15, ["Item", "Format", "Example"], [("Service equipment", "TYPE-SERVICE-LOCATION", "P-NS-G1, TK-CD-G1"), ("Module equipment", "TYPE-LOCATION", "AHU-G1, PNL-G1, HX-G1"),
     ("Single items", "TYPE-nn", "ATS-01, MDP-01, ESB-01"), ("Habitat (by others)", "TYPE[-SERVICE]-HAB", "PWR-HAB, BKP-HAB, SK-CO2-HAB"), ("Instrument", "LETTERS-LOCATION-loop", "AT-G1-101"),
     ("Line", "SERVICE-LOCATION-nn", "NS-G1-01, E-ATS-01"), ("Breaker", "CB-EQUIPMENT-nn", "CB-MDP-03, CB-ATS-01"), ("Typical module", "location Gn for G1 to G4", "TK-NS-Gn"), ("Location", "module, panel or equipment served", "G1, MDP, ATS")], [1.3, 1.75, 1.95], size=6, rowh=0.15, title="Tag and line number formats")
IL = [("AT", "analyzer transmitter (property noted)"), ("MT", "moisture (humidity) transmitter"), ("TT", "temperature transmitter"), ("PT", "pressure transmitter"), ("LT", "level transmitter"), ("FT", "flow transmitter"), ("FS", "flow switch (proves flow)"),
      ("FCV", "flow control valve"), ("LCV", "level control valve"), ("TCV", "temperature control valve"), ("XV", "shutoff valve (safety layer)"), ("PSV", "pressure safety (relief) valve"), ("C", "controller function (CTL-Gn box)"), ("PDCV", "differential pressure control valve"), ("PDT", "differential pressure transmitter"), ("TS", "temperature switch (safety layer)"), ("TE", "temperature element (thermocouple, thermopile)"), ("TSL", "temperature switch low (self-acting)")]
yi = sh.table(10.9, yt - 0.42, ["Code", "Meaning", "Code", "Meaning"], [IL[k] + IL[k + 9] for k in range(9)], [0.45, 2.35, 0.45, 2.35], size=6, rowh=0.165, title="Instrument letters (ISA style)")
sh.t(10.9, yi - 0.17, "Loop numbers: Gn 101 to 154 air; 201 to 210, 340, 341 water; 301 to 321 and 361 to 364 coolant; 350, 351 heater;", size=6, role="ref"); sh.t(10.9, yi - 0.31, "C1 401 to 432 process; SP 101 to 158 and 207 to 211 spine; EM 501 to 516 emergency.", size=6, role="ref")
sh.table(0.45, 2.3, ["Mark", "Failure position (on loss of power or signal)", "Mark", "Meaning"], [("FC", "fails closed", "SIS-01", "safety layer, independent of CTL-Gn (D-600)"), ("FO", "fails open", "K-LED-Gn", "LED contactor opened by SIS-01 (lights off)"), ("FL", "fails in last position", "AFD, IMD", "relays self-test; loss of health alarms on ANN-01")], [0.55, 2.6, 0.9, 3.1], size=6, rowh=0.17, title="Failure positions and safety devices (marked beside the device on P&IDs)")
sh.t(0.45, 2.8, "Service codes in line numbers: E electrical, W water, NS nutrient solution, CD condensate, A air, CO2 carbon dioxide, CW coolant, SOL solids, OG process off-gas or flue,", size=7, role="ref"); sh.t(0.45, 2.66, "O2 oxygen, FG fuel gas (methane), HW heating loop.", size=7, role="ref")
save(sh, "D-002_Symbols_line_types_tags")

# ---------------- D-100 ----------------
_p10()   # E-340: D-100, D-200 and D-210 on the bigger crop plan
sh = S("D-100"); head(sh, "Schematic only; physical arrangement (pressure vessels, hatches, spacing) on D-400; safety functions on D-600.")
sh.sym("source", 1.9, 6.4, tag="HAB", tag_pos="above", w=2.6, h=6.5, allow_text_over=True)
HB = [("PWR-HAB", "Power plant", 9.0, 0.5), ("BKP-HAB", "Backup source", 8.1, 0.5), ("ECLSS-HAB", "Water processor, air revitalization, O2 removal", 6.4, 1.75), ("TCS-HAB", "Thermal loop and radiators", 4.95, 0.75), ("SK-CO2-HAB", "CO2 storage", 3.95, 0.5)]
for tg, nm, yy, hh in HB:
    sh.sym("box", 1.9, yy, tag=tg if tg not in ("PWR-HAB", "BKP-HAB") else None, tag_pos=None, w=2.1, h=hh, allow_text_over=True); sh.t(1.9, yy + 0.05, tg, size=6.5, ha="center", weight="bold", role="tag", in_symbol=True)
    for j, ln in enumerate(wrap(nm, 34)): sh.t(1.9, yy - 0.13 - 0.12 * j, ln, size=6, ha="center", role="ref", in_symbol=True)
sh.hold(3.0, 8.42, "Backup source type and capacity", "OI-98", ha="right"); resolved_hold(sh, "CO2 storage hardware and daily rate", "OI-100", "(E-190, DR-74): all CO2 returned to the store, see IR-08 (D-610)"); sh.t(4.25, 3.78, "store at least 370 kg usable (E-487)", size=6, ha="center", role="ref", src=["E-487", "DR-74"])
sh.hold(3.0, 7.35, "O2 removal capacity at the habitat (food-system surplus)", "OI-93", ha="right")
sh.sym("block", 6.0, 6.4, tag="SP", tag_pos="above", w=0.9, h=6.5, allow_text_over=True); sh.t(6.0, 6.4, "Spine", size=7, ha="center", role="ref", in_symbol=True, rotation=90)
L = [("E", "E-HAB-01", 9.0, 1), ("E", "E-BKP-01", 8.1, 1), ("W", "W-SP-01", 7.1, 1), ("WW", "WW-SP-01", 6.8, -1), ("A", "A-SP-01", 6.5, 1), ("A", "A-SP-02", 6.2, -1), ("A", "A-SP-03", 5.9, -1), ("CW", "CW-SP-01", 5.15, 1), ("CW", "CW-SP-02", 4.75, -1), ("CO2", "CO2-SP-01", 3.95, 1)]
for kind, lid, yy, d in L:
    pts = [(2.95, yy), (5.55, yy)] if d > 0 else [(5.55, yy), (2.95, yy)]
    sh.line(kind, pts, lid, label_pos=(4.25, yy + 0.03))
resolved_hold(sh, "Location of MDP-01, ATS-01 and ESB-01 (spine or habitat)", "OI-98", "(DR-58): spine segment one, see D-206"); sh.t(6.0, 3.35, "boards: D-206", size=6, ha="center", role="ref", src=["E-151"], in_symbol=True)
for k, g in enumerate(G + ["C1"]):
    yy = 9.1 - k * 1.38
    sh.sym("block", 7.65, yy - 0.35, w=2.2, h=1.1, allow_text_over=True)
    sh.t(7.65, yy - 0.02, g, size=9, weight="bold", ha="center", role="tag", in_symbol=True)
    sh.t(7.65, yy - 0.25, "growth module" if g != "C1" else "commons module", size=6.5, ha="center", role="ref", in_symbol=True)
    sub = CROPS[g] if g != "C1" else "galley, dining, stores, mushroom room, residue loop"
    for j, ln in enumerate(wrap(sub, 34)): sh.t(7.65, yy - 0.45 - 0.13 * j, ln, size=6, ha="center", role="ref", in_symbol=True)
    sh.ax.plot([6.45, 6.55], [yy - 0.35, yy - 0.35], color="k", lw=0.8)
sh.t(6.5, 2.3, "Each module joins the spine through one hatch (D-400).", size=6.5, role="ref"); sh.t(6.5, 2.16, "Service connections: interface table; D-200, D-300, D-310.", size=6.5, role="ref")
sh.sym("box", 4.25, 2.62, tag="TCS-EM", tag_pos=None, w=2.0, h=0.5, allow_text_over=True); sh.t(4.25, 2.68, "TCS-EM emergency loop", size=6.5, ha="center", weight="bold", role="tag", in_symbol=True); sh.t(4.25, 2.5, "RAD-EM-01, P-EM-01A/B (D-330)", size=6, ha="center", role="ref", in_symbol=True)
sh.line("CW", [(5.25, 2.72), (5.65, 2.72), (5.65, 3.15)], "CW-EM-02", label_pos=(5.45, 2.75), arrow=True); sh.line("CW", [(6.35, 3.15), (6.35, 2.52), (5.25, 2.52)], "CW-EM-03", label_pos=(5.8, 2.36))
rows = []; src = []
for g in G:
    m = MOD[g]; rows.append((g, f1(m["lit_area_m2"]), f1(m["lighting_kW"]), f1(PKM[g]["peak_light"]), f1(m["design_kW"]), f1(PKM[g]["peak_design"]), f0(m["transp_kg_d"]), f2(m["o2_kg_d"]))); src.append(["E-049", "E-058", "E-062", "E-485"])
rows.append(("Growth total", f1(TOT["lit_area_m2"]), f1(TOT["lighting_kW"]), f1(PK["total_peak_light"]), f1(TOT["design_kW"]), f1(PK["total_peak_design"]), f0(TOT["transp_kg_d"]), f2(TOT["o2_kg_d"]))); src.append(["E-049", "E-058", "E-062"])
rows.append(("C1 commons", "", "", "", f2(R3["commons_kW"]), f2(R3["commons_kW"]), "", "")); src.append(["E-049"])
rows.append(("Food system total", "", "", "", f1(TOT["design_kW"] + R3["commons_kW"]), f1(PK["peak_connected"]), "", "")); src.append(["C-288", "E-058"])
y = sh.table(9.15, 10.0, ["Module", "Lit area (m2)", "Light avg (kW)", "Light peak (kW)", "Design avg (kW)", "Design peak (kW)", "Transpired (kg/d)", "Crop O2 (kg/d)"], rows, [1.05, 0.78, 0.85, 0.88, 0.9, 0.95, 0.95, 0.84], src_rows=src, size=6, title="Module schedule (average = daily mean; peak = all lights on)")
ir = [(g, f"E-{g}-01, E-{g}-02, E-{g}-03", f"W-{g}-01", f"A-{g}-03 / A-{g}-04", f"CW-{g}-03 / CW-{g}-04", f"CO2-{g}-01") for g in G] + [("C1", "E-C1-01, E-C1-02, E-C1-03", "W-C1-01", "A-C1-01, A-C1-09 / A-C1-10", "CW-C1-03 / CW-C1-04", "CO2-C1-01, CO2-C1-02")]
sh.t(9.15, y - 0.33, "Interface table (line numbers; details on the sheet named in each column)", size=8, weight="bold", role="ref")
y2 = sh.table(9.15, y - 0.45, ["Module", "Power D-200, D-210", "Water D-300", "Air D-310, D-500", "Coolant D-320", "CO2 D-310, D-700"], ir, [0.45, 1.55, 0.68, 1.32, 1.3, 1.2], size=6, unit_in_header=True)
ir2 = [(g, f"CW-{g}-13 / CW-{g}-14", f"HW-{g}-01 / HW-{g}-02", f"O2-{g}-01, FG-{g}-01 (outside shell)") for g in G]
y2 = sh.table(9.15, y2 - 0.12, ["Module", "Emergency coolant D-330", "Power-free heater D-340", "Heater gas D-340"], ir2, [0.45, 1.6, 1.6, 2.3], size=6, unit_in_header=True)
sh.t(9.15, y2 - 0.17, "Power: E-Gn-01 normal (D-200); E-Gn-02 from ESB-01 and E-Gn-03 from ESB-02 (D-210). Spine-internal lines W-SP-02 and W-SP-03 (reserve tank) are on D-300.", size=6, role="ref"); y2 -= 0.14
sh.t(9.15, y2 - 0.17, "C1: power D-200, water D-300, process exhaust A-C1-01 and solids D-500; off-gas oxidized in C1 (D-620). C1 cabin air and coolant: D-501.", size=6, role="ref")
resolved_hold(sh, "C1 cabin air flow rate (supply A-C1-06, return A-C1-07; D-500)", "OI-100", "(E-191): C1 cabin air A-C1-09 and A-C1-10, see D-100 notes"); resolved_hold(sh, "Commons coolant connection", "OI-101", "(E-191): fan coil FCU-C1 on CW-C1-03 and CW-C1-04, see D-100 notes")
yn = notes(sh, 9.15, y2 - 0.45, [("Lighting differs by module because crops differ in daily light need; wheat, in G3 and G4, has by far the highest (E-049). Crop plan DR-87, refitted to the racks (E-485).", ["E-049"]),
    ("Light schedule (DR-82, E-204): G1 and G3 light from 06:00, G2 and G4 from 18:00, each crop for its own photoperiod; peak O2 to remove, net of crew and residue, about 0.036 kg/h (IR-01); habitat supply peak about 0.50 kg/h (IR-10); bigger crop plan (E-217).", ["E-204", "E-217"]),
    ("Peak values assume every light in a module is on at once, using BVAD photoperiods: wheat 20 h, dry bean 18 h, lettuce 16 h, potato, sweet potato, peanut and pepper 12 h; kale is not in BVAD and is taken at 12 h. Staggering photoperiods lowers the peak. Size feeders, panels and coolers on peak.", ["E-058"]),
    (f"Interface requirement on the habitat thermal loop TCS-HAB: accept the food system's {f1(E205P['SB_DR82']['peak_kW'])} kW of peak heat from rooms and galley on the DR-82 light schedule, and with every load and the losses inside the base {f0(_H39['mars']['peak_with_losses'])} kW (E-561), or {f0(_H39['mars']['all'])} if this loop also cools the converter station (D-204). Radiator, scaled from E-060: about {f0(_H39['moon']['radiator_m2'][0])} to {f0(_H39['mars']['radiator_m2'][1])} m2, with the station {f0(_H39['moon']['radiator_with_station_m2'][0])} to {f0(_H39['mars']['radiator_with_station_m2'][1])}. If TCS-HAB is lost, each module's SIS-01 channel sheds that module to survival loads, at most 42.6 kW in total (SF-26, C-253), and the emergency loop TCS-EM with radiator RAD-EM-01 carries that heat (D-330, E-064).", ["E-060", "C-253", "E-064", "E-205", "E-539"]),
    ("Interface requirement on habitat power: BKP-HAB, which backs up ESB-01 and ESB-02 and so the TCS-EM pumps, must not depend on TCS-HAB for its own cooling (" + sh.hold_label("Backup source cooling independent of TCS-HAB", "OI-121") + ").", []),
    ("Spine air: A-SP-01 supply to modules; A-SP-02 O2-rich module return; A-SP-03 C1 thermal-step enclosure exhaust. No bioreactor off-gas goes to the habitat: it is scrubbed and oxidized in C1 (D-620). All returns go to ECLSS-HAB.", []),
    ("C1 cabin air (E-191): 300 m3/h in by A-C1-09 from A-SP-01, out by A-C1-10 to A-SP-02 less the exhaust A-C1-01; 670 m3/h during meals (DR-94) holds O2 and CO2 in limits. Commons heat goes to fan coil FCU-C1 on habitat coolant CW-C1-03 / CW-C1-04, about 16 kW at the cooking peak, because air alone would need about 8,600 m3/h and a spine duct carries about 1,160.", ["E-191"]),
    ("Crop O2 exceeds crew use 13.4 kg/d (C-120), but residue oxidation uses more, so each day the food system is short about 4.7 kg/d (E-217, E-193, E-020); the habitat makes it up (IR-10). In the light, surplus O2 returns in A-SP-02 for ECLSS-HAB to remove (" + sh.hold_label("O2 removal capacity at the habitat (food-system surplus)", "OI-93") + "); more fire risk at case A.", ["E-049", "C-120", "E-057", "E-193", "E-217"])], w=7.3)
save(sh, "D-100_System_block_diagram", holdpos=(0.45, 1.6), holdw=[0.6, 3.9, 0.6], keypos=(5.6, 1.85), keycols=1, keycolw=2.75, holdrowh=0.145)

# ---------------- D-200 ----------------
sh = S("D-200"); head(sh, "Concept one-line, normal side. MDP-01 feeds the normal section of each split-bus panel (LED lighting) and, on D-210, the two transfer switches of the essential buses ESB-01 and ESB-02.")
sh.sym("source", 1.3, 9.2, tag="PWR-HAB", tag_pos=None, w=1.6, h=0.75, allow_text_over=True)
sh.t(1.3, 9.27, "PWR-HAB", size=7, ha="center", weight="bold", role="tag", in_symbol=True); sh.t(1.3, 9.07, "Habitat power plant (by others)", size=6, ha="center", role="ref", in_symbol=True)
sh.line("E", [(1.3, 8.82), (1.3, 8.26)], "E-HAB-01", label_pos=(1.38, 8.5), ha="left")
sh.sym("breaker", 1.3, 8.18, tag="CB-MDP-01", tag_pos="right")
sh.line("E", [(1.3, 8.10), (1.3, 7.62)], "E-HAB-01", show_label=False, arrow=False)
sh.offsheet(1.0, 7.6, "D-210", "MDP-01", direction="left", text=None); sh.t(0.69, 7.4, "bus to D-210", size=6, ha="center", va="top", role="ref")
sh.line("EB", [(1.0, 7.6), (10.55, 7.6)], arrow=False); sh.t(1.45, 7.68, "MDP-01 main bus (normal)", size=6.5, weight="bold", role="tag")
sh.line("E", [(1.75, 7.6), (1.75, 7.33)], arrow=False, unlabeled_ok=True); sh.sym("box", 1.75, 7.18, tag="IMD-MDP-01", tag_pos="below", w=0.42, h=0.26, label="IMD")
resolved_hold(sh, "Ground-fault, arc-fault and insulation alarm settings", "OI-98", "(E-155): planning values on D-207"); sh.t(1.75, 6.72, "settings: D-207", size=6, ha="center", role="ref", src=["E-155"])
sh.t(3.0, 8.55, "Distribution:", size=6, weight="bold", role="ref"); sh.t(3.75, 8.55, "160 V dc primary, 120 V dc at loads", size=6, role="ref"); resolved_hold(sh, "Voltage tolerances and dc bus regulation", "OI-98", "(E-184): bands on D-207"); sh.t(5.85, 8.55, "D-207", size=6, role="ref", src=["E-184"]); resolved_hold(sh, "Panel dc-dc converter rating and location", "OI-98", "(E-181, DR-70): growth rooms on D-400"); resolved_new(sh, "PNL-C1 location and section separation in the commons (D-500)", "(E-182): C1 hatch end, see D-400"); sh.t(6.3, 8.55, "D-400", size=6, role="ref", src=["E-182"])
sh.t(6.95, 8.55, "MDP-01 rating", size=6, role="ref"); resolved_hold(sh, "MDP-01 bus and main breaker rating", "OI-98", "(E-150): see D-205"); sh.t(7.7, 8.55, "D-205", size=6, role="ref", src=["E-150"]); sh.t(8.35, 8.55, "equipment location", size=6, role="ref"); resolved_hold(sh, "Location of MDP-01, ATS-01, ATS-02, ESB-01 and ESB-02 (spine or habitat)", "OI-98", "(DR-58): spine segments one and three, see D-206"); sh.t(9.35, 8.55, "D-206 (DR-58)", size=6, role="ref", src=["E-151"])
sh.t(3.0, 7.93, "Sizes: D-205 (DR-57); board and bus locations: D-206 (DR-58); protection relays and fault currents: D-207 (DR-59).", size=6, role="ref", src=["E-150", "E-151", "E-153"]); sh.t(3.0, 8.25, "All branch circuits:", size=6, weight="bold", role="ref"); sh.t(4.05, 8.25, "breaker ratings", size=6, role="ref"); resolved_hold(sh, "Breaker ratings and trip settings", "OI-98", "(E-176): ratings on D-205 (E-150); trip settings held on D-207"); sh.t(4.85, 8.25, "D-205", size=6, role="ref", src=["E-150", "E-176"])
sh.t(5.45, 8.25, "cable sizes", size=6, role="ref"); resolved_hold(sh, "Feeder cable sizes and routing", "OI-98", "(E-150, E-151): see D-205 and D-206"); sh.t(6.05, 8.25, "D-205, D-206", size=6, role="ref", src=["E-151"]); sh.t(6.65, 8.25, "load split", size=6, role="ref"); resolved_hold(sh, "Split of non-lighting loads (fans, pumps, CTL)", "OI-98", "(E-176): sections A and B on D-210 (E-065)"); sh.t(7.2, 8.25, "D-210", size=6, role="ref", src=["E-065", "E-176"])
sh.t(7.8, 8.25, "panel interlock", size=6, role="ref"); resolved_hold(sh, "Split-bus panel section separation and interlock", "OI-98", "(E-181, DR-70): see D-400 and D-210"); sh.t(8.6, 8.25, "D-400", size=6, role="ref", src=["E-181"]); sh.t(9.2, 8.25, "non-light peak", size=6, role="ref"); resolved_hold(sh, "Non-lighting peak demand (motor starting, cycling)", "OI-98", "(E-178): computed, see the load notes"); sh.t(9.95, 8.25, "see notes", size=6, role="ref", src=["E-178"])
X = {"G1": 2.7, "G2": 4.5, "G3": 6.3, "G4": 8.1, "C1": 9.85}
for i, g in enumerate(G + ["C1"]):
    x = X[g]; cb = f"CB-MDP-{i + 3:02d}"
    sh.line("E", [(x, 7.6), (x, 7.38)], arrow=False, unlabeled_ok=True); sh.sym("breaker", x, 7.3, tag=cb, tag_pos="right" if g != "G4" else None)
    if g == "G4": sh.t(8.5, 7.27, "CB-MDP-06, -09", size=6, weight="bold", role="tag"); sh.sym("breaker", 8.36, 7.3, tag="CB-MDP-09", tag_pos=None); sh.line("E", [(8.36, 7.6), (8.36, 7.38)], arrow=False, unlabeled_ok=True); sh.line("E", [(8.36, 7.22), (8.36, 6.27)], "E-G4-04", label_pos=(8.4, 6.5), ha="left")   # E-488 (F5)
    sh.sym("box", x - 0.42, 6.95, tag=f"AFD-{g}", tag_pos="below", w=0.36, h=0.22, label="AFD"); sh.line("SIG", [(x - 0.42, 7.06), (x - 0.42, 7.3), (x - 0.08, 7.3)], arrow=False)
    if g != "C1": sh.sym("instrument", x + 0.66, 6.98, tag=f"TSH-{g}-134", letters="TSH", loop="134"); sh.line("SIG", [(x + 0.47, 6.98), (x + (0.12 if g != "G4" else 0.32), 6.98), (x + (0.12 if g != "G4" else 0.32), 7.22)], arrow=False)
    sh.line("E", [(x, 7.22), (x, 6.27)], f"E-{g}-01", label_pos=(x + 0.06, 6.85) if g != "G4" else (x - 0.05, 6.5), ha="left" if g != "G4" else "right")
    sh.sym("box", x, 5.6 if g == "C1" else 5.52, tag=f"PNL-{g}", tag_pos=None, w=1.55, h=1.3 if g == "C1" else 1.46, allow_text_over=True)
    sh.ax.plot([x - 0.775, x + 0.775], [5.6, 5.6] if g != "C1" else [5.37, 5.37], color="k", lw=0.6, zorder=6)
    sh.t(x - 0.72, 6.1, f"PNL-{g}", size=6.5, weight="bold", role="tag", in_symbol=True)
    if g != "C1":
        sh.t(x - 0.72, 5.95, "Normal section:", size=6, role="ref", in_symbol=True); sh.sym("box", x + 0.38, 5.96, tag=f"ISO-{g}-LED", tag_pos=None, w=0.7, h=0.13, label=f"ISO-{g}-LED"); sh.sym("box", x + 0.44, 5.81, tag=f"AFD-{g}-BR", tag_pos=None, w=0.6, h=0.13, label=f"AFD-{g}-BR"); sh.t(x - 0.72, 5.8, f"LED-{g} {f1(MOD[g]['lighting_kW'])} kW avg", size=6, src=["E-049"], in_symbol=True); sh.sym("box", x - 0.4, 5.69, tag=f"K-LED-{g}", tag_pos=None, w=0.62, h=0.13, label=f"K-LED-{g}"); sh.sym("box", x + 0.56, 5.69, tag=f"GFP-{g}", tag_pos=None, w=0.4, h=0.13, label=f"GFP-{g}"); sh.t(x - 0.05, 5.665, "(SIS-01)", size=6, role="ref", in_symbol=True)
        sh.t(x - 0.72, 5.47, f"A: FN-{g}-A, P-CW-{g}-A, P-NS-{g}-A", size=6, role="ref", in_symbol=True); sh.t(x - 0.72, 5.34, f"B: FN-{g}-B, P-CW-{g}-B, P-NS-{g}-B", size=6, role="ref", in_symbol=True)
        sh.t(x - 0.72, 5.21, "A+B: CTL, HTR, HTT, P-CD, P-DOS", size=6, role="ref", in_symbol=True)
        sh.sym("box", x - 0.4, 5.09, tag=f"K-SHD-{g}", tag_pos=None, w=0.62, h=0.13, label=f"K-SHD-{g}"); sh.t(x - 0.05, 5.065, "(SIS-01) sheds", size=6, role="ref", in_symbol=True)
        sh.t(x - 0.72, 4.95, f"P-DOS-{g}; fans to low speed", size=6, role="ref", in_symbol=True)
        sh.t(x - 0.72, 4.83, f"{f1(MOD[g]['design_kW'] - MOD[g]['lighting_kW'])} kW at design", size=6, src=["E-062"], in_symbol=True)
        yb = 4.79
    else:
        sh.t(x - 0.72, 5.86, "Normal section:", size=6, role="ref", in_symbol=True)
        for j, (tg, k) in enumerate([("GAL-C1", R3["galley_kW"]), ("BR-C1, TOX-C1", R3["zones"]["residue_loop"]["kW"]), ("MUSH-C1", R3["zones"]["mushroom_room"]["kW"])]): sh.t(x - 0.72, 5.71 - 0.15 * j, f"{tg} {f2(k)} kW", size=6, src=["E-049"], in_symbol=True)
        sh.t(x - 0.72, 5.24, "A and B: FN-C1-02, CTL-C1 1.02 kW", size=6, role="ref", in_symbol=True, src=["E-177"]); sh.t(x - 0.72, 5.1, "Normal: ML-C1, FN-C1-03, FCU-C1", size=6, role="ref", in_symbol=True)
        yb = 4.95
    sh.offsheet(x - 0.62, 4.5, "D-210", f"E-{g}-02", direction="right", text=None); sh.line("EE", [(x, 4.5), (x + 0.2, 4.5), (x + 0.2, yb)], f"E-{g}-02", label_pos=(x + 0.14, 4.66), ha="right")
    sh.offsheet(x - 0.62, 4.2, "D-210", f"E-{g}-03", direction="right", text=None); sh.line("EE", [(x, 4.2), (x + 0.55, 4.2), (x + 0.55, yb)], f"E-{g}-03", label_pos=(x + 0.61, 4.3), ha="left")
sh.t(2.08, 3.92, "Essential feeders: A section from ESB-01 (E-Gn-02), B section from ESB-02 (E-Gn-03); buses, breakers and arc-fault relays on D-210.", size=6, role="ref")
resolved_hold(sh, "Commons lighting and general loads", "OI-98", "(E-177): rated, see PNL-C1 on D-200"); resolved_hold(sh, "Commons process fan, mill and controller loads", "OI-98", "(E-177): rated, see PNL-C1 on D-200")
rows = []; src = []
for g in G:
    m = MOD[g]; rows.append((f"PNL-{g}", f1(m["lighting_kW"]), f1(PKM[g]["peak_light"]), f1(m["design_kW"] - m["lighting_kW"]), f1(m["design_kW"]), f1(PKM[g]["peak_design"]), f1(m["target_kW"]))); src.append(["E-049", "E-058", "E-062", "E-485"])
rows.append(("PNL-C1", "", "", f2(R3["commons_kW"]), f2(R3["commons_kW"]), f2(R3["commons_kW"]), "")); src.append(["E-049"])
rows.append(("Growth total", f1(TOT["lighting_kW"]), f1(PK["total_peak_light"]), f1(TOT["design_kW"] - TOT["lighting_kW"]), f1(TOT["design_kW"]), f1(PK["total_peak_design"]), f1(TOT["target_kW"]))); src.append(["E-049", "E-058", "E-062"])
rows.append(("Food system total", "", "", "", f1(TOT["design_kW"] + R3["commons_kW"]), f1(PK["peak_connected"]), "")); src.append(["C-288", "E-058"])
rows.append(("Harvest cells", "", "", "2.6 to 7.7", "2.6 to 7.7", "10.0", "")); src.append(["E-132", "E-133", "E-134"])
for _b, _n in (("moon", "All loads, Moon"), ("mars", "All loads, Mars")): rows.append((_n, "", "", "", f"{_A39[_b][0]:.0f} to {_A39[_b][1]:.0f}", f1(E61["R3"][_b]["worst_hour"]), "")); src.append(["E-539", "E-557", "E-561", "E-567"])
y = sh.table(11.0, 10.0, ["Panel", "Light avg (kW)", "Light peak (kW)", "Non-light (kW)", "Design avg (kW)", "Design peak (kW)", "Target (kW)"], rows, [0.82, 0.78, 0.8, 0.78, 0.82, 0.92, 0.66], src_rows=src, size=6, title="Load schedule (rounded; totals from unrounded values)")
yn = notes(sh, 11.0, y - 0.25, [
  ("Size feeders, breakers and panels on the peak column (all lights on, BVAD photoperiods, E-058). Non-lighting loads are sized at their design allowance; peaks (E-178, fans per E-188): running " + f"{min(_RSH):.0%} to {max(_RSH):.0%} of it, a start at most {_RST:.0f} A per feeder, bus restart about {_RK8['K3']['drive']['A']:.0f} A" + " (relay 1,600 A), all heaters at once 9.9% of one-out plant; drives limit starts to 180%. Target is a lower model expectation and does not drive sizing (C-253).", ["E-058", "C-253", "E-178", "E-340"]),
  (f"All loads adds the harvest cells, commons light, fans, controller and mill (2.3 kW, E-177), corridor, system and D-514 loads, bay heaters, CO2 freezers on Mars and the heat in the room cables (D-424). {E39['R3']['mars']['limit_95']:.0f} kW is allowed: in the six busiest hours freezers and dryer wait and lamps dim by at most {max(E61['lamps_dimmed_kW'].values()):.1f} kW (DR-240).", ["E-539", "E-557", "E-561", "DR-240"]),
  ("The non-lighting allowance per module covers air handling with cooling and dehumidification, pumps and controls (C-129; cautious against measured LED farms, C-214), split by each module's light and water load (E-062). The split inside a module is held.", ["C-129", "C-214", "E-062"]),
  ("In growth panels the normal section carries the LED lighting, shed first on loss of main power (C-253). The " + f2(R3["commons_kW"]) + " kW of PNL-C1 covers the galley, residue loop and mushroom room only. The mill and its dust fan are shed with the lights (DR-67).", ["C-253", "E-340", "DR-67"]),
  ("Distribution is 160 V dc to the panels; each panel converts to 120 V dc for its loads (DR-14). At peak the two normal feeders of G4, E-G4-01 and E-G4-04, share its lighting (E-488), about " + f0(json.load(open("../E485/tables/E150.json"))["C1"]["g4_normal_A_at_160"]) + " A; the G4 essential loads, about " + f0(MOD["G4"]["design_kW"] - MOD["G4"]["lighting_kW"]) + " kW at design, come through E-G4-02 and E-G4-03 (D-210).", ["E-063", "E-064", "E-150", "E-485"]),
  ("Each PNL-Gn is a split-bus panel: MDP-01 feeds only the normal section, ESB-01 and ESB-02 only the essential ones. Section A (ESB-01) carries fan FN-Gn-A, coolant pump P-CW-Gn-A and nutrient pump P-NS-Gn-A; section B (ESB-02) carries FN-Gn-B, P-CW-Gn-B and P-NS-Gn-B. The controller, the supply-air heater HTR-Gn, the trace heating HTT-Gn and the condensate and dosing pumps are fed from both sections through a diode OR, so they run if either bus is live (DR-16, E-065, E-067). K-SHD-Gn sheds P-DOS-Gn and drops both fans to low speed; it never sheds HTR-Gn or HTT-Gn (SF-12, SF-30).", ["E-065", "E-067"]),
  ("TSH-Gn-134 is a temperature switch in the growth room GR-Gn, set above the SIS-01 trip on TT-Gn-110. It shunt-trips the module's normal feeder breaker (CB-MDP-03 to -06, and -09), cutting the lights without SIS-01 or K-LED-Gn, as a second, different way to stop overheating (SF-29, E-067). Panel connector temperatures are monitored continuously for arc tracking (condition monitoring, E-066).", ["E-066", "E-067"]),
  ("Harvest cells (D-412) are fed from each normal section through CB-PNL-Gn-HV, beside that allowance (E-134).", ["E-132", "E-133", "E-134"]),
  ("Every feeder has arc-fault detection (AFD-G1 to AFD-C1 here; the essential feeders on D-210), and the system has insulation monitoring (IMD-MDP-01); settings are on D-207 and wait for tests in cabin air (E-057). In each growth panel the normal section adds arc-fault detection on every LED rack branch and a lockable isolator ISO-Gn-LED per rack section; LED drivers sit here too, each with its own cutout (E-563, D-426). Wet-zone circuits (racks, pumps) have a ground-fault trip GFP-Gn that opens the circuit on the first fault (SF-10), not only an alarm.", ["E-057", "E-073"]),
  ("Rev AC (E-081): unearthed (floating) dc, with IMD-MDP-01 and an insulation monitor in every panel; touch-safe arc-resistant rack connectors; growth racks stay switched off at ISO-Gn-LED, not only unoccupied, until TP-08 passes (OH-01).", ["E-081"])], w=5.6)
resolved_new(sh, "Galley feed on D-200 and the Moon and Mars load-shed tiers", "(DR-54): lights give way in galley bursts")
sh.t(10.07, 5.75, "DR-54", size=6, role="ref")
sh.t(3.1, 1.22, "Galley machines run through K-GAL-C1, inverter INV-GAL-C1 and panel PNL-GAL-C1 with a power manager (D-512, E-145).", size=6, role="ref", src=["E-145"])
sh.t(3.1, 1.07, f"Galley bursts up to {f1(E146['caps']['13.52']['peak_kW'])} kW are met by dimming crop lights for minutes; about {f2(E146['R2']['tiers'][1]['light_loss_frac_13.52'] * 100)}% of light a sol (DR-54, E-146).", size=6, role="ref", src=["E-146"])
resolved_new(sh, "Per-room light, air, water and feeder tables after wheat moves to G4 (E-482)", "(E-485, DR-199): refitted plan on 15 sheets"); sh.hold(11.75, 10.47, "Running load of each room: two estimates differ by up to 8% (E-485)", "OI-591"); sh.t(12.32, 10.47, "running loads only; other per-room figures: refitted crop plan (E-482, E-485)", size=6, role="ref", va="center", src=["E-485"])
bnd(sh, 3.0, 1.45, 11.0, 2.95) if False else None
sh.t(3.1, 3.02, "Detail 1: contactors inside each growth panel PNL-Gn (E-488)", size=6.5, weight="bold", role="ref")
def _k(x, y, tag, w=0.78): sh.sym("box", x, y, tag=tag, tag_pos=None, w=w, h=0.17, label=tag)
sh.line("E", [(3.1, 2.75), (3.5, 2.75)], "E-Gn-01", label_pos=(3.28, 2.79), arrow=False); _k(3.9, 2.75, "ISO-Gn-LED"); sh.line("E", [(4.29, 2.75), (4.6, 2.75)], arrow=False, unlabeled_ok=True); _k(5.0, 2.75, "K-LED-Gn"); sh.line("E", [(5.39, 2.75), (5.7, 2.75)], arrow=False, unlabeled_ok=True); _k(6.1, 2.75, "K-LED2-Gn"); sh.line("E", [(6.49, 2.75), (6.9, 2.75)], unlabeled_ok=True); sh.t(6.95, 2.75, "LED-Gn branches", size=6, va="center", role="ref"); sh.t(3.1, 1.64, "K-LED-Gn opens on any light trip; K-LED2-Gn is the second contactor for O2 high (SF-18, D-310, D-600).", size=6, va="center", role="ref"); sh.t(3.1, 1.5, "PNL-G4 has the top row twice, one for each of its two feeders; every light trip opens both (E-488).", size=6, va="center", role="ref", src=["E-488"])
sh.line("EE", [(3.1, 2.4), (3.5, 2.4)], "E-Gn-02", label_pos=(3.28, 2.44), arrow=False); _k(3.9, 2.4, "K-BM-Gn-A"); sh.line("EE", [(4.29, 2.4), (4.6, 2.4)], unlabeled_ok=True); sh.t(4.65, 2.4, "FN-Gn-A, P-CW-Gn-A (stop only in battery mode, D-210 note 7); P-NS-Gn-A direct", size=6, va="center", role="ref")
sh.line("EE", [(3.1, 2.1), (3.5, 2.1)], "E-Gn-03", label_pos=(3.28, 2.14), arrow=False); _k(3.9, 2.1, "K-BM-Gn-B"); sh.line("EE", [(4.29, 2.1), (4.6, 2.1)], unlabeled_ok=True); sh.t(4.65, 2.1, "FN-Gn-B, P-CW-Gn-B; P-NS-Gn-B direct", size=6, va="center", role="ref")
sh.t(3.1, 1.86, "A and B through the diode OR:", size=6, va="center", role="ref"); _k(4.98, 1.86, "K-HTR-Gn"); sh.line("EE", [(5.37, 1.86), (5.6, 1.86)], unlabeled_ok=True); sh.t(5.65, 1.86, "HTR-Gn, HTT-Gn;", size=6, va="center", role="ref"); _k(7.1, 1.86, "K-SHD-Gn"); sh.line("EE", [(7.49, 1.86), (7.72, 1.86)], unlabeled_ok=True); sh.t(7.77, 1.86, "P-DOS-Gn, P-TM-Gn, UV-TM-Gn; CTL-Gn and P-CD-Gn direct", size=6, va="center", role="ref")
save(sh, "D-200_Electrical_one_line", holdpos=(3.1, 3.6), holdw=[0.6, 3.9, 0.7], keypos=(8.6, 3.4), keycols=1, keycolw=2.4, holdrowh=0.155)

# ---------------- D-210 ----------------
E65 = json.load(open("e065_out.json")); E67 = json.load(open("e067_out.json")); NF = E67["results"]["T-Q"]["n_checked"]
_RT = json.load(open("../E154/results_E154.json"))["cases"]["B 66 Ah high-rate | T3 1 h"]["upper"]; _D63 = json.load(open("../E348/results_DR106.json"))   # E-348: ten strings (DR-106)
sh = S("D-210"); head(sh, "Essential (survival) supply: buses ESB-01 and ESB-02, each with its own transfer switch, fed from MDP-01 and BKP-HAB (DR-16).")
sh.offsheet(0.5, 9.0, "D-200", "MDP-01", direction="right", text=None); sh.line("EB", [(1.12, 9.0), (2.0, 9.0)], arrow=False); sh.t(1.15, 9.1, "MDP-01 bus (from D-200)", size=6.5, weight="bold", role="tag")
for cb, xx in (("CB-MDP-08", 1.2), ("CB-MDP-02", 1.6)):
    sh.line("E", [(xx, 9.0), (xx, 8.78)], arrow=False, unlabeled_ok=True); sh.sym("breaker", xx, 8.7, tag=cb, tag_pos=None)
sh.t(1.05, 8.55, "CB-MDP-08", size=6, weight="bold", ha="right", role="tag"); sh.t(1.7, 8.67, "CB-MDP-02", size=6, weight="bold", ha="left", role="tag")
sh.line("E", [(1.6, 8.62), (1.6, 7.51), (2.08, 7.51)], "E-ATS-01", label_pos=(1.66, 8.1), ha="left")
sh.line("E", [(1.2, 8.62), (1.2, 4.51), (2.08, 4.51)], "E-ATS-02", label_pos=(1.26, 6.0), ha="left")
sh.sym("ats", 2.4, 7.4, tag="ATS-01", tag_pos="above", w=0.64, h=0.5); sh.sym("ats", 2.4, 4.4, tag="ATS-02", tag_pos="above", w=0.64, h=0.5)
sh.sym("source", 1.4, 2.75, tag="BKP-HAB", tag_pos=None, w=1.3, h=0.6, allow_text_over=True)
sh.t(1.4, 2.8, "BKP-HAB", size=7, ha="center", weight="bold", role="tag", in_symbol=True); sh.t(1.4, 2.63, "Backup source (by others)", size=6, ha="center", role="ref", in_symbol=True)
sh.line("E", [(0.95, 3.05), (0.95, 3.32)], "E-BKP-01", show_label=False, arrow=False); sh.sym("breaker", 0.95, 3.4, tag="CB-BKP-01", tag_pos=None); sh.t(0.85, 3.4, "CB-BKP-01", size=6, weight="bold", ha="right", va="center", role="tag")
sh.line("E", [(0.95, 3.48), (0.95, 7.29), (2.08, 7.29)], "E-BKP-01", label_pos=(0.88, 6.6), ha="right")
sh.line("E", [(1.85, 3.05), (1.85, 3.32)], "E-BKP-02", show_label=False, arrow=False); sh.sym("breaker", 1.85, 3.4, tag="CB-BKP-02", tag_pos=None); sh.t(1.95, 3.4, "CB-BKP-02", size=6, weight="bold", ha="left", va="center", role="tag")
sh.line("E", [(1.85, 3.48), (1.85, 4.29), (2.08, 4.29)], "E-BKP-02", label_pos=(1.91, 3.85), ha="left")
for k, (yb, bus, ats, cbats, n0, sfx) in enumerate(((7.4, "ESB-01", "ATS-01", "CB-ATS-01", 1, "02"), (4.4, "ESB-02", "ATS-02", "CB-ATS-02", 11, "03"))):
    sh.line("EE", [(2.72, yb), (2.9, yb)], f"E-{bus}", show_label=False, arrow=False); sh.sym("breaker", 2.98, yb, tag=cbats, tag_pos=None); sh.t(2.98, yb - 0.17, cbats, size=6, weight="bold", ha="center", va="top", role="tag")
    sh.line("EE", [(3.06, yb), (3.3, yb)], f"E-{bus}", label_pos=(3.1, yb + 0.07), ha="left", arrow=False)
    sh.line("EB", [(3.3, yb), (10.3, yb)], arrow=False); sh.t(3.4, yb - 0.2, f"{bus} essential bus", size=6.5, weight="bold", role="tag")
    sh.line("EE", [(10.1, yb), (10.1, yb - 0.17)], arrow=False, unlabeled_ok=True); sh.sym("breaker", 10.1, yb - 0.25, tag=f"CB-RT-{bus[-2:]}", tag_pos="right"); sh.sym("box", 9.6, yb - 0.25, tag=f"AFD-RT-0{k + 1}", tag_pos="left", w=0.36, h=0.22, label="AFD"); sh.line("SIG", [(9.78, yb - 0.25), (10.02, yb - 0.25)], arrow=False); sh.line("EE", [(10.1, yb - 0.33), (10.1, yb - 0.47)], arrow=False, unlabeled_ok=True)
    sh.sym("box", 10.1, yb - 0.6, tag=f"EN-RT-0{k + 1}", tag_pos=None, w=0.56, h=0.42, allow_text_over=True); sh.t(10.1, yb - 0.9, f"EN-RT-0{k + 1}", size=6, weight="bold", ha="center", va="center", role="tag")
    sh.sym("box", 10.1, yb - 0.6, tag=f"RT-{bus}", tag_pos=None, w=0.44, h=0.26, label="RT"); sh.t(10.45, yb - 0.6, f"RT-{bus}", size=6, weight="bold", ha="left", va="center", role="tag")
    for j, (who, to, txt) in enumerate((("G1", "D-200", "PNL-G1"), ("G2", "D-200", "PNL-G2"), ("G3", "D-200", "PNL-G3"), ("G4", "D-200", "PNL-G4"), ("C1", "D-200", "PNL-C1"), ("EM", "D-330", "P-EM-01A/02A" if k == 0 else "P-EM-01B/02B"))):
        x = 3.9 + 1.1 * j; n = n0 + j; cb = f"CB-ESB-{n:02d}"; lid = f"E-{who}-{sfx}" if who != "EM" else ("E-EM-01" if k == 0 else "E-EM-02")
        sh.line("EE", [(x, yb), (x, yb + 0.22)], arrow=False, unlabeled_ok=True); sh.sym("breaker", x, yb + 0.3, tag=cb, tag_pos="right")
        sh.sym("box", x - 0.32, yb + 0.52, tag=f"AFD-ESB-{n:02d}", tag_pos=None, w=0.36, h=0.16, label="AFD"); sh.line("SIG", [(x - 0.32, yb + 0.44), (x - 0.32, yb + 0.3), (x - 0.08, yb + 0.3)], arrow=False)
        sh.line("EE", [(x, yb + 0.38), (x, yb + 1.0), (x + 0.05, yb + 1.0)], lid, label_pos=(x + 0.06, yb + 0.55), ha="left")
        sh.offsheet(x + 0.05, yb + 1.0, to, lid, direction="right", text=None); sh.t(x + 0.36, yb + 0.83, txt, size=6, ha="center", va="top", role="ref")
    sh.t(10.35, yb + 0.12, f"AFD-ESB-{n0:02d} to -{n0 + 5:02d}", size=6, ha="left", role="ref") if False else None
resolved_hold(sh, "Transfer scheme and timing (ATS-01, ATS-02)", "OI-98", "(E-184): settings on D-207"); sh.t(2.4, 6.95, "transfer: D-207", size=6, ha="center", role="ref", src=["E-184"]); sh.hold(2.85, 2.75, "Backup source type and capacity", "OI-98")
sh.t(3.4, 3.85, "bus ratings", size=6, role="ref", va="center"); resolved_hold(sh, "ESB-01 and ESB-02 ratings (up to the whole non-lighting load on one bus)", "OI-98", "(E-151): see D-205"); sh.t(4.0, 3.85, "D-205", size=6, role="ref", src=["E-151"])
sh.t(4.75, 3.85, "SIS-01 and ANN-01 power", size=6, role="ref", va="center"); sh.hold(6.0, 3.85, "SIS-01 integrity level, proof test interval and power supply", "OI-103")
sh.t(6.75, 3.85, "diode OR rating", size=6, role="ref", va="center"); resolved_hold(sh, "Diode OR rating at each panel", "OI-98", "(E-179, DR-68): rated on D-205"); sh.t(7.55, 3.85, "D-205", size=6, role="ref", va="center", src=["E-179"])
sh.t(8.3, 3.85, "commons loads", size=6, role="ref", va="center"); resolved_hold(sh, "Commons essential load ratings", "OI-98", "(E-177): sized on D-205"); sh.t(9.05, 3.85, "D-205", size=6, role="ref", src=["E-177"])
sh.t(6.75, 3.28, "battery mode", size=6, role="ref", va="center"); resolved_new(sh, "Battery mode switching and control logic (DR-124)", "(E-385): K-BM-Gn-A and -B, see D-210 notes"); sh.t(7.5, 3.28, "E-385", size=6, role="ref", va="center", src=["E-385"])
sh.t(9.45, 3.28, "ride-through", size=6, role="ref", va="center"); resolved_hold(sh, "Ride-through capacity and duration (RT-ESB-01, RT-ESB-02)", "OI-128", "(DR-60): survival loads at least 1 h on one unit alone (E-386), see D-210 notes"); sh.hold(10.2, 3.28, "Ride-through dc-dc converter product, bidirectional, sized for the whole bus", "OI-128")
rows = [("Section A (ESB-01)", "FN-Gn-A, P-CW-Gn-A, P-NS-Gn-A"), ("Section B (ESB-02)", "FN-Gn-B, P-CW-Gn-B, P-NS-Gn-B"), ("A and B (diode OR)", "CTL-Gn, HTR-Gn, HTT-Gn, P-CD-Gn"), ("A and B, shed by K-SHD-Gn", "P-DOS-Gn, P-TM-Gn and UV-TM-Gn, 30 W (not survival loads)"), ("Own bus, never shed (E-162)", "HTR-EB-01 on ESB-01, HTR-EB-02 on ESB-02 (battery bays)"), ("Commons PNL-C1, A and B", "FN-C1-02, CTL-C1"), ("System boards PNL-SYS-A, -B", "SIS-01, ANN-01, CTL-EM, CTL-SP, P-W-RES, spine detectors, dampers and duct valves"), ("Emergency loop", "P-EM-01A on ESB-01, P-EM-01B on ESB-02")]
y = sh.table(11.0, 10.0, ["Supply", "Survival loads (Gn = each growth module)"], rows, [1.45, 3.9], size=6.2, title="Split of the survival loads (DR-16)")
y = sh.table(11.0, y - 0.33, ["Item", "Value", "Source"], [("This design: single failures checked (67-item list, power and hardware)", f"{NF}", "E-067"), ("This design: failures that stop cooling, air, control, heat or nutrient flow", f"{len(E67['results']['T-Q']['failing_single'])}", "E-067"),
     ("For comparison, Rev P on the same list: failures that stop a survival function", f"{len(E67['results']['T-P']['failing_single'])}", "E-067"), ("For comparison, single-bus design on the 43-item power list (not the same list)", f"{len(E65['results']['T-N2']['failing_single'])}", "E-065"),
     ("Added mass for the second bus and fans (t)", f"{f2(E65['added_t'][0])} to {f2(E65['added_t'][1])}", "E-065"), ("Added mass for the Rev Q items (t)", f"{f2(E67['added_t'][0])} to {f2(E67['added_t'][1])}", "E-067")],
     [4.05, 0.8, 0.7], src_rows=[["E-067"]] * 3 + [["E-065"]] * 2 + [["E-067"]], size=6.2, title="Single-failure check (E-065, E-067)")
yn = notes(sh, 11.0, y - 0.27, [
  ("Each bus has its own transfer switch, its own feeder from MDP-01 (CB-MDP-02, CB-MDP-08) and its own feeder from BKP-HAB (CB-BKP-01, CB-BKP-02), so one fault in a bus, switch, breaker or feeder leaves the other live.", []),
  ("Paired loads follow the coolant half loops: fan A, coolant pump A and nutrient pump A on ESB-01; the B items on ESB-02 (D-300, D-310, D-320). Either half loop alone carries the survival heat after shedding (E-062). Single loads take both buses through a diode OR at 120 V, two diodes per leg (DR-68, DR-70).", ["E-062"]),
  (f"RT-ESB-01 and RT-ESB-02 are battery ride-through units, one on each bus, each able to carry the whole bus alone (DR-60, DR-106): {_D63['strings']} strings of 50 high-rate LFP cells, {f1(_D63['kWh'])} kWh, about {f0(_D63['pack_kg_each'])} kg (E-159), through a bidirectional dc-dc converter rated for the whole pre-shed load. They carry the transfer from MDP-01 to BKP-HAB then the survival loads (48 kW) for about 1.3 h on one unit or 2.6 h on both, or the whole bus for about 25 min (64.2 kWh usable each, E-386, E-488); the converter limits fault current (D-207).", ["E-154", "E-159", "E-160"]),
  ("Rating basis: each bus, its transfer switch and its feeders are rated for the case after the other bus fails and before K-SHD-Gn sheds, when one bus carries its own sections plus every diode OR load. The upper bound is the whole design non-lighting load on one bus, about " + f"{_ROOMT('bus_kW') * 1000 / 160:.0f}" + " A at 160 V; in normal service each carries about half, and after load shed the survival load is at most 48 kW (Mars, E-386), about 300 A.", ["E-386", "E-064"]),
  ("Added mass is an allowance (second transfer switch, bus and breakers, extra conductor, four second fans, five diode OR units), not a sourced figure (E-065).", ["E-065"]),
  ("Loads outside the modules that must run in an emergency (the safety layer SIS-01, annunciator ANN-01, emergency loop controller CTL-EM, spine controller CTL-SP and reserve pump P-W-RES, spine detectors and pressure transmitters, smoke dampers and hatch releases) are fed from two system boards in separate fire zones, PNL-SYS-A in C1 and PNL-SYS-B in the spine equipment bay, each from both essential sections through its own diode OR; every SIS-01 module channel and ANN-01 take power from both boards, so one fire, one board or one bus cannot remove the safety layer (D-620). Feeders: CB-ESB-07 and CB-ESB-08 on ESB-01; CB-ESB-17 on ESB-02 feeds both B inputs, so its trip leaves each board on its ESB-01 feeder.", ["E-075"]),
  (f"Battery mode (DR-124, E-385): normally closed K-BM-Gn-A and -B stop the fans and coolant pumps only on a CTL-Gn command with a hardwired permissive (both ATS 'no source', K-LED-Gn open); P-NS-Gn runs; HTR-Gn to 12 degC.", ["E-383", "E-385"]),
  ("K-HTR-Gn is the SIS-01 contactor after each panel diode OR, for HTR-Gn and HTT-Gn. Arc-fault relays AFD-ESB-01 to AFD-ESB-06 and AFD-ESB-11 to AFD-ESB-16 trip their own breakers.", ["E-075"])], w=5.6)

# safety-layer system boards (E-075, E-076): drawn feeders from both buses
for _x, _b, _cb in ((4.6, "PNL-SYS-A", "CB-ESB-07"), (7.3, "PNL-SYS-B", "CB-ESB-08")):
    _w = "in C1" if _b.endswith("A") else "spine bay"
    sh.sym("box", _x, 6.15, tag=_b, tag_pos=None, w=1.4, h=0.34, allow_text_over=True); sh.t(_x, 6.2, _b, size=6.2, weight="bold", ha="center", role="tag", in_symbol=True); sh.t(_x, 6.06, f"{_w}; diode OR", size=6, ha="center", role="ref", in_symbol=True)
    _f = _x + (0.35 if _b.endswith("A") else -0.35)
    sh.line("EE", [(_f, 7.4), (_f, 7.05)], f"E-SYS{_b[-1]}-01", show_label=False, arrow=False); sh.sym("breaker", _f, 6.97, tag=_cb, tag_pos=None); sh.t(_f + 0.1, 6.97, _cb, size=6, weight="bold", va="center", role="tag"); sh.sym("box", _f - 0.35, 6.97, tag="AFD-ESB-" + _cb[-2:], tag_pos="below", w=0.36, h=0.22, label="AFD"); sh.line("SIG", [(_f - 0.17, 6.97), (_f - 0.08, 6.97)], arrow=False)
    sh.line("EE", [(_f, 6.89), (_f, 6.32)], f"E-SYS{_b[-1]}-01", label_pos=(_f + 0.05, 6.6), ha="left")
sh.line("EE", [(10.2, 4.4), (10.2, 4.57)], "E-SYSB-02", show_label=False, arrow=False); sh.sym("breaker", 10.2, 4.65, tag="CB-ESB-17", tag_pos=None); sh.t(10.3, 4.65, "CB-ESB-17", size=6, weight="bold", va="center", role="tag"); sh.sym("box", 10.55, 5.25, tag="AFD-ESB-17", tag_pos="above", w=0.36, h=0.22, label="AFD"); sh.line("SIG", [(10.37, 5.25), (10.28, 5.25), (10.28, 4.72)], arrow=False)
sh.line("EE", [(10.2, 4.73), (10.2, 5.85), (7.65, 5.85), (7.65, 5.98)], "E-SYSB-02", label_pos=(8.3, 5.76), ha="left")
sh.line("EE", [(7.65, 5.85), (4.25, 5.85), (4.25, 5.98)], "E-SYSA-02", label_pos=(5.5, 5.76), ha="left")
sh.t(9.0, 6.0, "K-HTR-Gn: D-200 Detail 1", size=6, ha="center", va="center", role="ref"); sh.line("EE", [(8.45, 7.4), (8.45, 6.6), (8.62, 6.6)], "E-EB-01", show_label=False); sh.t(8.4, 6.42, "E-EB-01", size=6, ha="center", role="lineid", color=LS["EE"][0]); sh.sym("box", 9.0, 6.6, tag="HTR-EB-01", tag_pos=None, w=0.74, h=0.2, label="HTR-EB-01"); sh.t(9.0, 6.42, "battery bay heater;", size=6, ha="center", role="ref"); sh.t(9.0, 6.3, "HTR-EB-02 alike on ESB-02", size=6, ha="center", role="ref"); resolved_new(sh, "Safety feeders E-EM, E-SYSA, E-SYSB and ride-through breakers: loads, sizes and trips (E-488)", "(E-490): 15 and 20 A on 4 AWG, RT breakers 1,600 A; see D-205"); sh.t(3.4, 3.28, "safety feeder sizes: D-205 (E-490)", size=6, va="center", role="ref")
_B = json.load(open("../E348/results_E160_n10.json"))   # E-348: E-160 script unchanged, ten strings, 156.4 kW
_w = _B["R1"]["inside_W_D_H_m"]   # E-488 (F14): this line had sat behind the comment mark
sh.table(8.4, 3.05, ["Bays EB-01, EB-02 (DR-106)", "Value"], [
    ("Inside, W x D x H (m)", f"{_w[0]} x {_w[1]} x {_w[2]}"), (f"Modules, {_B['R1']['modules']} of 25 cells (kg each)", f"{_B['R1']['module_kg']}"),
    ("Heater at night, Mars / Moon (W)", f"{_B['R2']['W']['mars']:.0f} / {_B['R2']['W']['moon']:.0f}"), ("Cell rise, worst event (K)", f"{_B['R3']['dT_K']}"),
    ("Shell + insulation, Mars / Moon (kg)", f"{_B['R4']['kg_each']['mars']:.0f} / {_B['R4']['kg_each']['moon']:.0f}"), ("No heat, Mars, to 0 degC (h)", f"{_B['R5']['mars']['to_0C_h']}")],
    [1.65, 0.9], src_rows=[["E-160", "E-348"]] * 6, size=6.0, rowh=0.15)
resolved_new(sh, "Battery bays EB-01 and EB-02 sized for the ride-through packs", "(E-160): sized, see D-210")
save(sh, "D-210_Essential_buses_one_line", holdpos=(0.45, 2.15), holdw=[0.6, 4.1, 0.7], keypos=(6.05, 2.15), keycols=1, keycolw=2.4, holdrowh=0.155)

# ---------------- D-300 ----------------
_p9()   # E-340: back to the earlier basis for the thermal, air and water sheets
sh = S("D-300"); head(sh, "Spine make-up water header and galley wastewater line; condensate stays in each room (DR-71); one growth module drawn as TYPICAL (G1 to G4); commons module C1 water and solids paths.")
sh.offsheet(0.48, 9.6, "D-100", "W-SP-01", direction="right", text="from ECLSS-HAB")
sh.line("W", [(1.1, 9.6), (1.34, 9.6)], "W-SP-01", show_label=False, arrow=False); sh.sym("check_valve", 1.45, 9.6, tag="CV-W-SP-01", tag_pos=None); sh.t(1.45, 9.73, "CV-W-SP-01", size=6, weight="bold", ha="center", va="bottom", role="tag")
sh.line("W", [(1.56, 9.6), (9.0, 9.6), (9.0, 8.41)], "W-SP-01", label_pos=(1.7, 9.63), ha="left")
sh.sym("control_valve", 9.0, 8.3, tag="XV-W-C1", tag_pos=None, direction="down"); sh.t(8.85, 8.3, "XV-W-C1 FC", size=6, weight="bold", ha="right", va="center", role="tag")
sh.line("W", [(9.0, 8.19), (9.0, 7.6)], "W-C1-01", show_label=False)
sh.dot(2.25, 9.6, "W"); sh.line("W", [(2.25, 9.6), (2.25, 9.08)], "W-SP-02", label_pos=(2.19, 9.42), ha="right", arrow=False)
sh.sym("control_valve", 2.25, 8.97, tag="LCV-SP-208", tag_pos=None, direction="down"); sh.t(2.65, 9.0, "LCV-SP-208", size=6, weight="bold", ha="left", va="center", role="tag"); sh.t(2.65, 8.87, "FC", size=6, weight="bold", ha="left", va="center", role="ref")
sh.line("W", [(2.25, 8.86), (2.25, 8.79)], "W-SP-02", show_label=False)
sh.sym("instrument", 2.75, 9.38, tag="PT-SP-209", letters="PT", loop="209"); sh.line("PC", [(2.75, 9.57), (2.75, 9.6)], arrow=False)
sh.sym("tank", 2.45, 8.55, tag="TK-W-RES", tag_pos=None, w=0.6, h=0.45); sh.t(2.45, 8.55, "TK-W-RES", size=6, ha="center", va="center", weight="bold", role="tag", in_symbol=True)
sh.sym("instrument", 1.7, 8.55, tag="LT-SP-207", letters="LT", loop="207"); sh.line("PC", [(1.89, 8.55), (2.15, 8.55)], arrow=False)
sh.sym("box", 1.0, 8.55, tag="CTL-SP", tag_pos=None, w=0.62, h=0.2, label="CTL-SP"); sh.line("SIG", [(1.51, 8.55), (1.31, 8.55)], arrow=False)
sh.line("SIG", [(2.6, 9.27), (1.15, 9.27), (1.15, 8.65)], arrow=False); sh.line("SIG", [(1.0, 8.65), (1.0, 8.8), (2.05, 8.8), (2.05, 8.97), (2.14, 8.97)], arrow=False)
sh.line("SIG", [(1.0, 8.45), (1.0, 8.29), (3.04, 8.29)], arrow=False)
sh.line("W", [(2.75, 8.45), (2.88, 8.45)], "W-SP-03", show_label=False, arrow=False); sh.sym("pump", 3.04, 8.45, tag="P-W-RES", tag_pos="below")
sh.line("W", [(3.2, 8.45), (3.3, 8.45), (3.3, 8.64)], "W-SP-03", show_label=False, arrow=False); sh.sym("check_valve", 3.3, 8.75, tag="CV-W-RES", tag_pos=None, direction="up"); sh.t(3.5, 8.8, "CV-W-RES", size=6, weight="bold", ha="center", va="center", role="tag", rotation=90)  # E-120: no room left of the valve
sh.line("W", [(3.3, 8.86), (3.3, 9.6)], "W-SP-03", label_pos=(3.24, 9.25), ha="right", rot=90); sh.dot(3.3, 9.6, "W")
resolved_hold(sh, "Reserve water volume, level and header pressure set points", "OI-99", "(E-185): see D-301"); sh.t(1.0, 9.88, "reserve and set points: D-301", size=6, ha="center", role="ref", src=["E-185"])

XS = {"G1": 3.6, "G2": 4.9, "G3": 6.2, "G4": 7.5}
for g, x in XS.items():
    sh.dot(x, 9.6, "W"); sh.line("W", [(x, 9.6), (x, 8.62)], f"W-{g}-01", label_pos=(x - 0.04, 9.25), ha="right", rot=90)
    sh.t(x + 0.15, 8.48, f"{g}, see typical", size=6, ha="center", role="ref")
sh.t(9.06, 8.9, "W-C1-01", size=6, role="lineid", color=LS["W"][0], rotation=90, va="center")
resolved_hold(sh, "Header and branch pipe sizes", "OI-99", "(E-185): sized on D-301"); sh.t(8.2, 9.88, "sizes: D-301", size=6, ha="center", role="ref", src=["E-185"]); resolved_hold(sh, "Make-up water split by module", "OI-99", "(E-185, DR-71): split on D-301"); sh.t(5.55, 9.88, "make-up split: D-301", size=6, ha="center", role="ref", src=["E-185"])
bnd(sh, 0.6, 3.05, 8.05, 8.2)
sh.t(0.7, 7.98, "Typical growth module Gn (G1 to G4); values per schedule", size=7, weight="bold", role="ref")
sh.line("W", [(1.7, 7.75), (1.7, 7.63)], "W-Gn-01", label_pos=(1.76, 7.66), ha="left", arrow=False); sh.t(1.2, 7.78, "from header", size=6, role="ref", ha="center")
sh.sym("valve", 1.7, 7.52, tag="V-W-Gn", tag_pos="left")
sh.line("W", [(1.7, 7.41), (1.7, 7.3)], "W-Gn-01", show_label=False, arrow=False)
sh.sym("bfp", 1.7, 7.2, tag="BFP-Gn", tag_pos="left")
resolved_hold(sh, "Backflow preventer type at each make-up connection (air gap or reduced-pressure assembly)", "OI-99", "(E-185): air gap, see D-301"); sh.t(0.72, 7.36, "air gap (D-301)", size=6, role="ref", src=["E-185"])
sh.line("W", [(1.7, 7.1), (1.7, 6.66)], "W-Gn-01", show_label=False, arrow=False)
sh.sym("control_valve", 1.7, 6.55, tag="LCV-Gn-205", tag_pos="left"); sh.t(1.86, 6.5, "FC", size=6, role="ref", weight="bold")
sh.line("W", [(1.7, 6.44), (1.7, 6.42)], "W-Gn-01", show_label=False, arrow=False); sh.sym("filter", 1.7, 6.31, tag="F-W-Gn", tag_pos=None, w=0.2, h=0.2); sh.t(1.5, 6.31, "F-W-Gn", size=6, weight="bold", ha="right", va="center", role="tag", src=["E-206"])
sh.line("W", [(1.7, 6.2), (1.7, 6.0)], "W-Gn-01", show_label=False)
sh.sym("tank", 1.7, 5.6, tag="TK-NS-Gn", tag_pos=None, w=0.6, h=0.8); sh.t(1.7, 5.6, "TK-NS-Gn", size=6, ha="center", weight="bold", role="tag", in_symbol=True)
INS3 = [("LT", "201", "level"), ("AT", "202", "EC"), ("AT", "203", "pH")]
sh.sym("instrument", 0.98, 4.29, tag="AT-Gn-208", letters="AT", loop="208"); sh.t(0.98, 4.07, "EC, safety", size=6, ha="center", va="top", role="ref"); sh.line("PC", [(1.17, 4.29), (1.45, 5.2)], arrow=False)
sh.sym("box", 1.95, 3.95, tag="SIS-01", tag_pos=None, w=0.72, h=0.26, ref=True, allow_text_over=True); sh.t(1.95, 3.95, "SIS-01 (D-600)", size=6, ha="center", va="center", weight="bold", role="tag", in_symbol=True)
sh.line("SIG", [(0.98, 4.1 - 0.0), (0.98, 4.1)], arrow=False) if False else sh.line("SIG", [(1.17, 4.2), (1.5, 4.2), (1.5, 3.95), (1.59, 3.95)], arrow=False)
for k, (lt, lp, prop) in enumerate(INS3):
    yy = 6.15 - 0.62 * k; sh.sym("instrument", 0.98, yy, tag=f"{lt}-Gn-{lp}", letters=lt, loop=lp); sh.t(0.98, yy - 0.215, prop, size=6, ha="center", va="top", role="ref")
    sh.line("PC", [(1.17, yy), (1.4, min(5.9, max(5.3, yy)))], arrow=False)
    sh.line("SIG", [(0.79, yy), (0.68, yy)], arrow=False)
sh.sym("stock", 2.9, 7.25, tag="TK-STK-Gn", tag_pos="left"); sh.sym("pump", 2.9, 6.6, tag="P-DOS-Gn", tag_pos="left", direction="down")
resolved_hold(sh, "Dosing method and stock recipes", "OI-99", "(E-186): three stocks, see D-302"); sh.t(2.9, 7.9, "stocks A, B, C: D-302", size=6, ha="center", role="ref", src=["E-186"])
sh.line("NS", [(2.9, 7.02), (2.9, 6.76)], "NS-Gn-03", label_pos=(2.96, 6.86), ha="left", arrow=False)
sh.offsheet(2.0, 6.92, "D-500", "NS-C1-01", direction="right"); sh.t(2.31, 7.07, "NS-C1-01", size=6, ha="center", role="lineid", color=LS["NS"][0])
sh.line("NS", [(2.12, 6.8), (2.12, 6.53)], "NS-C1-01", show_label=False, arrow=False); sh.sym("valve", 2.12, 6.44, tag="XV-RN-Gn", tag_pos=None, direction="down", scale=0.8); sh.t(2.23, 6.42, "XV-RN-Gn FC", size=6, weight="bold", va="center", role="tag"); sh.line("NS", [(2.12, 6.35), (2.12, 6.2)], "NS-C1-01", show_label=False, arrow=False); sh.dot(2.12, 6.2, "NS")
sh.line("NS", [(2.9, 6.44), (2.9, 6.2), (1.85, 6.2), (1.85, 6.0)], "NS-Gn-03", show_label=False)
sh.sym("box", 3.55, 3.55, tag="CTL-Gn", tag_pos=None, w=1.3, h=0.38, ref=True, allow_text_over=True); sh.t(3.55, 3.52, "CTL-Gn (see D-310)", size=6, ha="center", weight="bold", role="tag", in_symbol=True)
sh.line("SIG", [(0.68, 6.8), (0.68, 3.55), (2.9, 3.55)], arrow=False); sh.line("SIG", [(0.68, 6.8), (1.59, 6.8)], arrow=False)
sh.line("SIG", [(4.2, 3.55), (4.6, 3.55), (4.6, 6.3), (3.3, 6.3), (3.3, 6.6), (3.06, 6.6)], arrow=False)

sh.line("NS", [(2.0, 5.35), (2.3, 5.35)], "NS-Gn-01", label_pos=(2.33, 5.35), ha="left", arrow=False); sh.dot(2.3, 5.35, "NS")
for _X, _yy, _tp in (("A", 5.6, "above"), ("B", 5.1, "below")):
    sh.line("NS", [(2.3, 5.35), (2.3, _yy), (2.56, _yy)], "NS-Gn-01", show_label=False, arrow=False)
    sh.sym("pump", 2.72, _yy, tag=f"P-NS-Gn-{_X}", tag_pos=_tp)
    sh.line("NS", [(2.88, _yy), (2.98, _yy)], "NS-Gn-01", show_label=False, arrow=False); sh.sym("check_valve", 3.09, _yy, tag=f"CV-NS-Gn-{_X}", tag_pos=None)
    sh.line("NS", [(3.2, _yy), (3.35, _yy), (3.35, 5.35)], "NS-Gn-01", show_label=False, arrow=False)
sh.t(3.16, 5.73, "CV-NS-Gn-A", size=6, weight="bold", ha="center", va="bottom", role="tag"); sh.t(3.16, 4.97, "CV-NS-Gn-B", size=6, weight="bold", ha="center", va="top", role="tag")
sh.dot(3.35, 5.35, "NS"); sh.line("NS", [(3.35, 5.35), (3.6, 5.35)], "NS-Gn-01", show_label=False, arrow=False)
sh.dot(3.45, 5.35, "NS"); sh.line("NS", [(3.45, 5.35), (3.45, 4.85)], "NS-Gn-05", show_label=False, arrow=False); sh.sym("fpv", 3.45, 4.75, tag="FPV-NS-Gn", tag_pos=None, direction="down")
sh.line("NS", [(3.45, 4.65), (3.45, 4.55)], "NS-Gn-05", show_label=False); sh.dot(3.45, 4.55, "NS")
sh.t(3.8, 4.79, "FPV-NS-Gn", size=6, weight="bold", ha="left", va="center", role="tag"); sh.t(3.8, 4.63, "NS-Gn-05", size=6, ha="left", va="center", role="lineid", color=LS["NS"][0])
sh.sym("instrument", 3.77, 5.85, tag="PDT-Gn-341", letters="PDT", loop="341"); sh.line("PC", [(3.77, 5.66), (3.77, 5.45)], arrow=False)
sh.sym("filter", 3.77, 5.35, tag="F-NS-Gn", tag_pos="below")
sh.line("NS", [(3.94, 5.35), (4.35, 5.35), (4.35, 5.6), (4.75, 5.6)], "NS-Gn-04", label_pos=(4.55, 5.63))
sh.sym("led", 5.55, 6.05, tag="LED-Gn", tag_pos="above", w=1.6); sh.sym("tray", 5.55, 5.6, tag="TRAY-Gn", tag_pos=None, w=1.6, allow_text_over=True)
sh.t(5.55, 5.57, "TRAY-Gn (1 to 4 levels)", size=6, ha="center", weight="bold", role="tag", in_symbol=True)
sh.line("NS", [(6.35, 5.6), (6.95, 5.6), (6.95, 4.55), (1.85, 4.55), (1.85, 5.2)], "NS-Gn-02", label_pos=(5.3, 4.58))
sh.t(5.65, 4.3, "Transpired water to module air (D-310)", size=6, role="ref")
sh.offsheet(10.52, 6.86, "D-501", "CD-C1-01", direction="left", text="from FCU-C1"); sh.line("CD", [(9.9, 6.86), (9.2, 6.86), (9.2, 6.66)], "CD-C1-01", label_pos=(9.56, 6.7))
sh.offsheet(7.95, 7.4, "D-310", "CD-Gn-01", direction="left", text="from HX-Gn")
sh.line("CD", [(7.33, 7.4), (5.2, 7.4), (5.2, 7.25)], "CD-Gn-01", label_pos=(6.3, 7.43))
sh.sym("tank", 5.2, 6.95, tag="TK-CD-Gn", tag_pos=None, w=0.5, h=0.55); sh.t(5.2, 6.95, "TK-CD-Gn", size=6, ha="center", weight="bold", role="tag", in_symbol=True)
sh.sym("instrument", 5.75, 6.95, tag="LT-Gn-204", letters="LT", loop="204"); sh.line("PC", [(5.56, 6.95), (5.45, 6.95)], arrow=False)
sh.line("SIG", [(5.94, 6.95), (7.85, 6.95), (7.85, 3.65), (4.2, 3.65)], arrow=False)
sh.line("CD", [(4.95, 6.85), (4.46, 6.85)], "CD-Gn-03", label_pos=(4.7, 6.88))
sh.sym("pump", 4.3, 6.85, tag="P-CD-Gn", tag_pos="below", direction="left")
sh.line("CD", [(4.14, 6.85), (4.0, 6.85)], "CD-Gn-02", show_label=False, arrow=False); sh.sym("check_valve", 3.9, 6.85, tag="CV-CD-Gn", tag_pos="above", direction="left")
sh.line("CD", [(3.79, 6.85), (3.55, 6.85), (3.55, 7.14)], "CD-Gn-02", show_label=False, arrow=False)
sh.dot(3.65, 6.85, "CD"); sh.line("CD", [(3.65, 6.85), (3.65, 6.65)], "CD-Gn-04", show_label=False, arrow=False); sh.sym("fpv", 3.65, 6.55, tag="FPV-CD-Gn", tag_pos=None, direction="down")
sh.line("CD", [(3.65, 6.45), (3.65, 6.4), (5.05, 6.4), (5.05, 6.675)], "CD-Gn-04", label_pos=(4.85, 6.43)); sh.t(3.52, 6.3, "FPV-CD-Gn", size=6, weight="bold", ha="right", va="center", role="tag")
sh.sym("box", 3.55, 7.24, tag="UV-CD-Gn", tag_pos="right", w=0.3, h=0.2, label="UV")
sh.line("CD", [(3.55, 7.34), (3.55, 7.75)], "CD-Gn-02", label_pos=(3.66, 7.56), ha="left", rot=90); sh.t(3.55, 7.82, "to TK-NS-Gn", size=6, role="ref", ha="center")
sh.line("CD", [(2.32, 5.9), (2.0, 5.9)], "CD-Gn-02", label_pos=(2.03, 5.93), ha="left")
sh.line("CD", [(3.55, 7.7), (3.41, 7.7)], arrow=False, unlabeled_ok=True); sh.sym("box", 3.3, 7.7, tag="VB-CD-Gn", tag_pos=None, w=0.22, h=0.13, label="VB"); sh.t(3.15, 7.7, "VB-CD-Gn", size=6, weight="bold", ha="right", va="center", role="tag")
sh.sym("instrument", 4.0, 7.6, tag="FT-Gn-206", letters="FT", loop="206"); sh.line("PC", [(3.81, 7.6), (3.55, 7.6)], arrow=False)
sh.line("SIG", [(4.19, 7.6), (4.6, 7.6), (4.6, 6.3)], arrow=False)
resolved_hold(sh, "Condensate treatment beyond UV (filtration, quality limits)", "OI-99", "(E-187): filter, UV dose and leak check, see D-301"); sh.t(4.3, 7.92, "filter, UV, EC check: D-301", size=6, role="ref", src=["E-187"])
sh.line("SOL", [(5.55, 5.52), (5.55, 3.35), (8.85, 3.35)], "SOL-Gn-01", label_pos=(7.2, 3.38), arrow=False)
sh.line("SOL", [(8.85, 3.35), (9.85, 3.35)], "SOL-C1-03", label_pos=(9.35, 3.38), arrow=False); sh.offsheet(9.85, 3.35, "D-500", "SOL-C1-03", direction="right", text="to BR-C1")
sh.t(5.65, 4.1, "Harvest residue to C1 in bins (manual)", size=6, role="ref")
resolved_hold(sh, "Residue split by module and transfer method", "OI-99", "(E-186, DR-72): see D-302"); sh.t(7.2, 3.15, "residue split: D-302", size=6, ha="center", role="ref", src=["E-186"])
resolved_hold(sh, "Tank vents, overflows, drains and leak detection", "OI-99", "(E-185): see D-301"); sh.t(7.2, 7.68, "vents: D-301", size=6, role="ref", src=["E-185"])
sh.sym("box", 6.6, 3.85, tag="HTT-Gn", tag_pos=None, w=1.02, h=0.2, label="HTT-Gn trace heat")
sh.sym("instrument", 7.6, 3.95, tag="TSL-Gn-340", letters="TSL", loop="340"); sh.line("SIG", [(7.41, 3.95), (7.25, 3.95), (7.25, 3.85), (7.11, 3.85)], arrow=False)
sh.hold(6.3, 7.68, "Trace heating HTT-Gn rating, extent and set point", "OI-127")
# commons
bnd(sh, 8.3, 3.05, 10.75, 8.2); sh.t(8.38, 7.98, "Commons module C1", size=7, weight="bold", role="ref")
sh.sym("box", 9.0, 7.35, tag="GAL-C1", tag_pos=None, w=0.9, h=0.45, allow_text_over=True); sh.t(9.0, 7.38, "GAL-C1", size=6.5, ha="center", weight="bold", role="tag", in_symbol=True); sh.t(9.0, 7.22, "galley", size=6, ha="center", role="ref", in_symbol=True)
sh.line("SOL", [(9.45, 7.35), (10.0, 7.35)], "SOL-C1-02", label_pos=(9.68, 7.38), arrow=False); sh.offsheet(10.0, 7.35, "D-500", "SOL-C1-02", direction="right", text="bran to MUSH-C1")
resolved_hold(sh, "Galley wastewater outlet", "OI-99", "(E-187): sump and pump to ECLSS-HAB")
sh.line("WW", [(9.0, 7.12), (9.0, 6.74)], "WW-C1-01", label_pos=(9.06, 6.93), ha="left"); sh.t(8.92, 6.68, "air gap", size=6, ha="right", va="center", role="ref")
sh.sym("tank", 9.0, 6.35, tag="TK-WW-C1", tag_pos=None, w=0.62, h=0.5); sh.t(9.0, 6.35, "TK-WW-C1", size=6, ha="center", va="center", weight="bold", role="tag", in_symbol=True); sh.t(9.4, 6.4, "sump, strainer,", size=6, role="ref"); sh.t(9.4, 6.26, "vent (D-301)", size=6, role="ref")
sh.line("WW", [(9.0, 6.1), (9.0, 5.91)], "WW-SP-01", show_label=False, arrow=False); sh.sym("pump", 9.0, 5.75, tag="P-WW-C1", tag_pos=None, direction="down"); sh.t(9.22, 5.75, "P-WW-C1", size=6, weight="bold", va="center", role="tag")
sh.line("WW", [(9.0, 5.59), (9.0, 5.3), (8.17, 5.3), (8.17, 9.1), (1.1, 9.1)], "WW-SP-01", label_pos=(1.7, 9.12), ha="left"); sh.offsheet(1.1, 9.1, "D-100", "WW-SP-01", direction="left", text=None); sh.t(0.5, 8.84, "to ECLSS-HAB", size=6, role="ref")
sh.t(8.45, 4.6, "Residue loop, mushroom room, mill", size=6, role="ref"); sh.t(8.45, 4.45, "and thermal step: see D-500.", size=6, role="ref")
rows = []; src = []; _E49P = json.load(open("../E485/tables/E049.json"))["rules"]["R2"]; _MP = {m["name"]: m for m in _E49P["modules"]}; _TP = _E49P["totals"]   # E-372: bigger crop plan (E-340)
for g in G:
    m = _MP[g]; rows.append((g, f0(m["transp_kg_d"]), f0(m["transp_kg_d"] * .98), f1(m["transp_kg_d"] * .02), f1(m["lit_area_m2"]))); src.append(["E-485", "C-253"])
rows.append(("Total", f0(_TP["transp_kg_d"]), f0(_TP["transp_kg_d"] * .98), f0(_TP["transp_kg_d"] * .02), f1(_TP["lit_area_m2"]))); src.append(["E-340", "C-253"])
_R185 = json.load(open("../E485/tables/E185.json")); _I185 = json.load(open("../E485/tables/E185_in.json")); _R186 = json.load(open("../E485/tables/E186.json"))
_W20 = dict(use=_R185["reserve_tank_m3"] * 0.8 * 998, make=_R185["C1"]["makeup"], loss=_R185["C1"]["makeup"] - _I185["food_water_total_kg_d"], lossb=0.1 * _R185["C1"]["transp"], lo=R487["basis_B"]["residue_water_kg_d"], hi=R487["water"]["residue_water_kg_d"])   # E-520: the water notes read the room tables
_W20.update(mk=(_W20["make"] + _W20["lo"], _W20["make"] + _W20["hi"])); _W20.update(days=(_W20["use"] / _W20["mk"][1], _W20["use"] / _W20["mk"][0]), pause=_W20["use"] / _W20["loss"], bound=_W20["use"] / _W20["lossb"])
_hc = sh.hold_label("Condensate recovery fraction (D-300 uses the C-253 planning value until measured)", "OI-84"); resolved_new(sh, _H154, "(E-371, E-372, DR-116, DR-118): bigger crop plan, see D-300 to D-302 and D-321")
y = sh.table(11.0, 10.0, ["Module", "Transpired (kg/d)", "Condensate recovered* (kg/d)", "Loss* (kg/d)", "Lit area (m2)"], rows, [0.65, 1.15, 1.75, 0.8, 0.9], src_rows=src, size=6.2, title=f"Module water schedule, bigger crop plan (E-340, E-372; * rests on {_hc})")
sh.hold(15.35, y - 0.12, "Condensate recovery fraction (D-300 uses the C-253 planning value until measured)", "OI-84")
y = sh.table(11.0, y - 0.45, ["Stream", "Flow (kg/d)", "Source"], [("Water leaving as transpiration (to air, all modules)", f"{_R185['C1']['transp']:,.0f}", "E-372"), ("Condensate returned to its own room's tank*", f"{_R185['C1']['cond']:,.0f}", "E-372"), ("Net make-up drawn from habitat for growth*, before any nutrient return", f"{_W20['mk'][0]:.0f} to {_W20['mk'][1]:.0f}", "E-487"),
     ("  covers condensate loss*", f"{_R185['C1']['makeup'] - _I185['food_water_total_kg_d']:.0f}", "E-372"), ("  covers water leaving in harvested food", f"{_I185['food_water_total_kg_d']:.0f}", "E-372"), ("  covers water leaving in crop residue (" + sh.hold_label("Water in crop residue at harvest: 16 to 66 kg a day, the record used two values (E-487)", "OI-593") + ")", f"{R487['basis_B']['residue_water_kg_d']:.0f} to {R487['water']['residue_water_kg_d']:.0f}", "E-487"), ("Galley water W-C1-01, with dishwasher (in addition)", f"{R488['galley']['per_day_kg']}", "E-488"),
     ("Residue SOL-Gn-01, all modules combined (dry)", f1(_R186["C1"]["total"]), "E-372")],
     [3.3, 0.8, 0.8], src_rows=[["E-185", "E-372"]] * 2 + [["E-487"]] + [["E-185", "E-372"]] * 2 + [["E-487"]] + [["E-187", "E-372"]] + [["E-186", "E-372"]], size=6.2, title=f"Water and solids balance, bigger crop plan (daily means; * rests on {_hc})")
yn = notes(sh, 11.0, y - 0.35, [("Water circulates inside each room (DR-71): plants transpire to air, HX-Gn condenses the vapour (D-310), and P-CD-Gn returns the condensate through UV-CD-Gn to the room's own TK-NS-Gn (CD-Gn-02). W-SP-01 carries only the make-up and galley water, the net draws on the habitat.", ["C-253", "E-185"]),
    ("CTL-SP keeps TK-W-RES full through LCV-SP-208 (FC) on low level at LT-SP-207. If header pressure falls (PT-SP-209), CTL-SP starts P-W-RES, which feeds the header through CV-W-RES; LCV-SP-208 and XV-W-C1 are held shut, so the reserve serves only the growth rooms, and the pump stops on low-low level with an alarm (D-700). FT-Gn-206 meters each condensate return (D-600). Sizes, set points and the reserve test: D-301.", ["E-185"]),
    ("NS-C1-01 brings recovered nutrient solution, about 52 L/d, from D-500 to above the top level of each TK-NS-Gn, once tests pass (HOLD 146); until then it goes to TK-WW-C1. Straw for MUSH-C1 comes from the wheat of G3 and G4.", ["E-487", "C-257"]),
    ("LT-201, AT-202, AT-203, LT-204 and FT-206 signal CTL-Gn, which holds level (LCV-Gn-205) and doses stocks A, B and C through P-DOS-Gn (D-302). AT-Gn-208 (EC, own sensor) stops P-DOS-Gn through SIS-01 on EC high-high (D-600).", []),
    ("P-NS-Gn-A (ESB-01) and P-NS-Gn-B (ESB-02) run in parallel, so either carries the flow; isolation valves to swap one while the other runs are held under OI-99; PDT-Gn-341 trends filter loading. Trace heating HTT-Gn, own thermostat TSL-Gn-340, both buses, protects lines and tanks without HTR-Gn or CTL-Gn (SF-30, E-067).", ["E-067"]),
    ("Freeze protection with no power (SF-31): self-acting freeze protection valves FPV-NS-Gn and FPV-CD-Gn open as the water nears freezing (about 1.7 degC) and drain the lines that cannot drain back through check valves into TK-NS-Gn and TK-CD-Gn; VB-CD-Gn lets air in. Other lines fall to their tanks; trays are open channels. Tanks are freeze tolerant (" + sh.hold_label("Freeze-tolerant tank liner and maximum fill", "OI-138") + "); pump casings that stay flooded below a tank need a freeze-tolerant casing or drain (" + sh.hold_label("Flooded pump casings below tank level (freeze-tolerant casing or drain)", "OI-138") + "). The spine header W-SP-01 falls to ECLSS-HAB and is drained at the habitat end (interface requirement). Insulation alone cannot keep a module above 5 degC for 100 h on Mars (E-068), so the drains, not hold time, protect the lines; the crops are kept above 10 degC by the power-free heater (D-340, E-069).", ["E-068", "E-069"]),
    ("A spurious FPV opening returns some flow to its tank; the drain port must be small enough not to starve the trays (" + sh.hold_label("FPV drain port size and set point", "OI-138") + ").", []),
    ("Line sizes, orifices, the reserve and the air gaps are on D-301 (E-185). Nutrient and condensate tanks: D-301 (E-490).", ["E-185"]),
    ("Make-up quality (E-206): F-W-Gn removes the habitat biocide, silver and iodine, to about one microgram per litre before TK-NS-Gn; silver is in the weekly ion analysis; media " + sh.hold_label("F-W-Gn silver and iodine removal media sized and proven by maker or test", "OI-99") + ". The galley keeps potable water (IR-13).", ["E-206"])], w=5.6)
# Rev FR (DR-156, E-426): thermal-mass water loop, typical room
bnd(sh, 3.9, 0.42, 10.9, 1.52); sh.t(4.0, 1.4, "Thermal-mass water loop, typical Gn (DR-156, E-426)", size=7, weight="bold", role="ref", src=["E-426"])
sh.sym("tank", 4.6, 0.95, tag="TK-TM-Gn", tag_pos=None, w=0.7, h=0.36); sh.t(4.6, 0.95, "TK-TM-Gn", size=6, ha="center", va="center", weight="bold", role="tag", in_symbol=True); sh.t(4.6, 0.6, "panels under floor (D-400)", size=6, ha="center", role="ref", src=["E-423"])
sh.sym("filter", 5.7, 0.95, tag="F-TM-Gn", tag_pos=None); sh.t(5.7, 1.12, "F-TM-Gn", size=6, ha="center", va="bottom", weight="bold", role="tag")
sh.sym("pump", 6.5, 0.95, tag="P-TM-Gn", tag_pos=None); sh.t(6.5, 0.72, "P-TM-Gn", size=6, ha="center", va="top", weight="bold", role="tag")
sh.sym("box", 7.42, 0.95, tag="UV-TM-Gn", tag_pos=None, w=0.34, h=0.2, label="UV"); sh.t(7.42, 0.79, "UV-TM-Gn", size=6, ha="center", va="top", weight="bold", role="tag")
sh.line("W", [(4.95, 0.95), (5.6, 0.95)], unlabeled_ok=True, arrow=False); sh.line("W", [(5.8, 0.95), (6.34, 0.95)], unlabeled_ok=True, arrow=False); sh.line("W", [(6.66, 0.95), (7.25, 0.95)], unlabeled_ok=True, arrow=False)
sh.line("W", [(7.59, 0.95), (8.1, 0.95), (8.1, 1.3), (4.6, 1.3), (4.6, 1.13)], unlabeled_ok=True); sh.t(8.15, 0.95, "SP-TM-Gn sample; W-TM-Gn-01", size=6, role="ref", va="center")
sh.t(8.3, 1.3, "UV-C LED, no mercury; dose 40 mJ/cm2 or more", size=6, role="ref", src=["E-426"]); sh.t(8.3, 1.15, "once-a-day turnover, about 30 W per room", size=6, role="ref", src=["E-426"])
sh.t(7.0, 0.52, "first fill, drains and leak check: OI-535, OI-547", size=6, ha="center", role="ref"); sh.t(8.95, 0.78, "monthly composite sample (E-423)", size=6, role="ref", src=["E-423"]); sh.t(8.95, 0.63, "first load shed in battery mode", size=6, role="ref", src=["E-426"])
resolved_new(sh, "Nutrient, condensate and recovered-nutrient tank and pump sizes (E-488)", "(E-490): TK-NS-Gn 0.80 m3, TK-CD-Gn 0.12 m3, TK-RN-C1 0.19 m3; see D-301")
save(sh, "D-300_Water_nutrient_condensate_PID", holdpos=(3.8, 2.8), holdw=[0.6, 4.9, 0.6], keypos=(0.45, 2.8), keycols=1, keycolw=3.2, holdrowh=0.13)
exec(open("d301_section_gp.py").read())
exec(open("d302_section_fm_fv.py").read())
exec(open("d303_section_go.py").read())

# ---------------- D-310 ----------------
sh = S("D-310"); head(sh, "One growth module drawn as TYPICAL (G1 to G4): air loop, coolant, CO2 supply, instruments, control and safety layer, exchange with the spine.")
bnd(sh, 0.6, 3.05, 8.2, 9.85)
sh.t(0.7, 9.66, "Typical growth module Gn (G1 to G4); values per schedule", size=7, weight="bold", role="ref")
sh.sym("box", 2.485, 6.5, tag="GR-Gn", tag_pos=None, w=2.83, h=3.0, allow_text_over=True); sh.t(1.2, 7.82, "GR-Gn growth room", size=6.5, weight="bold", role="tag", in_symbol=True)
for lv, yy in enumerate((7.25, 6.25)):
    sh.sym("led", 3.35, yy + 0.35, tag="LED-Gn" if not lv else None, tag_pos=None, w=1.0); sh.sym("tray", 3.35, yy, tag="TRAY-Gn" if not lv else None, tag_pos=None, w=1.0)
sh.t(3.2, 5.75, "TRAY-Gn, LED-Gn: 1 to 4 levels", size=6, ha="center", role="ref", in_symbol=True)
sh.t(3.2, 5.6, "transpired vapour to room air", size=6, ha="center", role="ref", in_symbol=True)
sh.sym("box", 3.55, 7.86, tag="K-LED-Gn", tag_pos=None, w=0.66, h=0.18, label="K-LED-Gn"); sh.sym("box", 3.55, 8.13, tag="K-LED2-Gn", tag_pos=None, w=0.7, h=0.2, label="K-LED2-Gn")
sh.sym("box", 3.3, 4.9, tag="K-SHD-Gn", tag_pos=None, w=0.7, h=0.18, label="K-SHD-Gn"); sh.line("SIG", [(1.0, 4.9), (2.95, 4.9)], arrow=False)
INS = [("AT", "101", "O2"), ("AT", "102", "CO2"), ("MT", "103", "RH"), ("TT", "104", "temp."), ("PT", "105", "press.")]
for k, (lt, lp, pr) in enumerate(INS):
    yy = 7.35 - 0.55 * k; sh.sym("instrument", 2.15, yy, tag=f"{lt}-Gn-{lp}", letters=lt, loop=lp); sh.t(1.92, yy, pr, size=6, ha="right", va="center", role="ref", in_symbol=True)
    if k < 4: sh.line("SIG", [(2.15, yy - 0.19), (2.15, yy - 0.36)], arrow=False)
sh.line("SIG", [(2.15, 7.35 - 0.55 * 4 - 0.19), (2.15, 4.06)], arrow=False)
for lp, pr, yy in (("112", "O2", 7.35), ("113", "CO2", 6.8)):
    sh.sym("instrument", 2.58, yy, tag=f"AT-Gn-{lp}", letters="AT", loop=lp); sh.line("SIG", [(2.39, yy), (2.34, yy)], arrow=False)
sh.line("SIG", [(3.88, 3.95), (3.88, 6.6), (3.85, 6.6)], arrow=False)
# safety layer sensors (outside the CTL loop)
SIS = [(lt, lp, pr, 7.42 - 0.318 * k) for k, (lt, lp, pr) in enumerate((("AT", "108", "O2"), ("AT", "143", "O2"), ("AT", "144", "O2"), ("AT", "111", "CO2"), ("AT", "153", "CO2"), ("AT", "154", "CO2"), ("TT", "110", "T"), ("PT", "114", "P")))]
for lt, lp, pr, yy in SIS:
    sh.sym("instrument", 1.45, yy, tag=f"{lt}-Gn-{lp}", letters=lt, loop=lp, scale=0.8); sh.t(1.27, yy + 0.07, pr, size=6, ha="right", va="center", role="ref", in_symbol=True)
    sh.line("SIG", [(1.3, yy), (1.0, yy)], arrow=False)
sh.t(1.12, 7.64, "safety layer (own sensors)", size=6, role="ref", in_symbol=True)
sh.sym("box", 1.35, 4.5, tag="SIS-01", tag_pos=None, w=0.7, h=0.32, ref=True, allow_text_over=True); sh.sym("box", 1.35, 4.05, tag="WDT-Gn", tag_pos=None, w=0.7, h=0.24, label="WDT-Gn"); sh.line("SIG", [(1.7, 4.05), (2.15, 4.05)], arrow=False); sh.t(1.35, 4.5, "SIS-01 (D-600)", size=6, ha="center", va="center", weight="bold", role="tag", in_symbol=True)
sh.line("SIG", [(1.0, 9.42), (1.0, 4.5)], arrow=False)
sh.line("SIG", [(1.0, 8.1), (3.2, 8.1)], arrow=False); sh.line("SIG", [(3.55, 8.03), (3.55, 7.95)], arrow=False)  # E-120: no longer through the K-LED2-Gn label
sh.line("SIG", [(1.7, 4.42), (1.85, 4.42), (1.85, 3.55), (5.95, 3.55), (5.95, 4.69), (5.84, 4.69)], arrow=False)
sh.sym("box", 2.75, 3.85, tag="CTL-Gn", tag_pos=None, w=1.2, h=0.42, allow_text_over=True); sh.t(2.75, 3.82, "CTL-Gn controller", size=6.5, ha="center", weight="bold", role="tag", in_symbol=True)
sh.sym("box", 2.75, 4.42, tag="DFR-Gn", tag_pos=None, w=0.95, h=0.2, label="DFR-Gn fail-on"); sh.line("SIG", [(2.75, 4.06), (2.75, 4.32)], arrow=False); sh.line("SIG", [(3.225, 4.42), (3.88, 4.42)], arrow=False)
sh.sym("instrument", 7.12, 5.75, tag="VT-Gn-131", letters="VT", loop="131"); sh.line("PC", [(6.93, 5.66), (6.06, 5.66)], arrow=False); sh.t(7.34, 5.75, "fan vibration", size=6, ha="left", va="center", role="ref")
sh.sym("instrument", 4.3, 5.56, tag="TT-Gn-133", letters="TT", loop="133"); sh.line("PC", [(4.3, 5.37), (4.3, 5.2)], arrow=False)
sh.t(0.75, 3.2, "Dotted signal lines: what each one carries is listed in the signal table (below). FC fails closed.", size=6, role="ref")
# AHU stack
sh.sym("box", 5.7, 6.45, tag="AHU-Gn", tag_pos=None, w=1.3, h=2.0, allow_text_over=True); sh.t(5.12, 7.32, "AHU-Gn", size=6.5, weight="bold", role="tag", in_symbol=True)
sh.line("A", [(3.9, 7.7), (5.03, 7.7)], "A-Gn-01", label_pos=(4.45, 7.73), arrow=False); sh.t(4.35, 7.9, "return air", size=6, ha="center", role="ref")
sh.line("A", [(5.03, 7.7), (5.7, 7.7), (5.7, 7.37)], "A-Gn-01", show_label=False)
# E-189: ethylene filter as a side stream with its own fan
sh.line("A", [(3.9, 7.4), (4.03, 7.4)], "A-Gn-05", show_label=False, arrow=False); sh.sym("filter", 4.2, 7.4, tag="F-TC-Gn", tag_pos=None); sh.t(4.2, 7.17, "F-TC-Gn", size=6, weight="bold", ha="center", va="center", role="tag")
sh.line("A", [(4.37, 7.4), (4.51, 7.4)], "A-Gn-05", show_label=False, arrow=False); sh.sym("fan", 4.68, 7.4, tag="FN-TC-Gn", tag_pos=None); sh.t(4.7, 7.17, "FN-TC-Gn", size=6, weight="bold", ha="center", va="center", role="tag")
sh.line("A", [(4.85, 7.4), (4.95, 7.4), (4.95, 7.7)], "A-Gn-05", label_pos=(5.0, 7.53), ha="left")
sh.sym("instrument", 6.2, 7.6, tag="AT-Gn-109", letters="AT", loop="109"); sh.line("PC", [(6.01, 7.6), (5.7, 7.6)], arrow=False); sh.t(6.45, 7.6, "smoke", size=6, va="center", role="ref")
sh.line("SIG", [(6.2, 7.79), (6.2, 9.42), (1.0, 9.42)], arrow=False)
sh.sym("filter", 5.7, 7.18, tag="F-A-Gn", tag_pos=None); sh.t(5.42, 7.12, "F-A-Gn", size=6, weight="bold", ha="right", role="tag", in_symbol=True)
sh.line("A", [(5.7, 7.01), (5.7, 6.9)], arrow=False, unlabeled_ok=True)
sh.sym("coil", 5.7, 6.65, tag="HX-Gn", tag_pos=None, h=0.42); sh.t(5.45, 6.97, "HX-Gn", size=6, weight="bold", ha="right", role="tag", in_symbol=True); sh.t(5.45, 6.84, "A, B", size=6, ha="right", role="ref", in_symbol=True)
sh.ax.plot([5.49, 5.91], [6.645, 6.645], color="k", lw=1.2, zorder=7)
for _lt, _yy in (("A", 6.77), ("B", 6.52)): sh.t(5.95, _yy, _lt, size=6, weight="bold", ha="left", va="center", role="ref")  # E-120: off the coil
sh.line("A", [(5.7, 6.44), (5.7, 6.38)], arrow=False, unlabeled_ok=True)
sh.sym("coil", 5.7, 6.23, tag="HX-Gn-E", tag_pos=None, h=0.3); sh.t(5.94, 6.26, "HX-Gn-E", size=6, weight="bold", ha="left", va="center", role="tag")
sh.offsheet(4.0, 6.62, "D-330", "CW-Gn-13", direction="right", text=None); sh.line("CW", [(4.62, 6.62), (5.3, 6.62), (5.3, 6.33), (5.49, 6.33)], "CW-Gn-13", label_pos=(4.84, 6.68))
sh.line("CW", [(5.49, 6.21), (5.3, 6.21), (5.3, 6.05), (4.62, 6.05)], "CW-Gn-14", label_pos=(4.83, 6.09), arrow=False); sh.offsheet(4.62, 6.05, "D-330", "CW-Gn-14", direction="left")
sh.line("A", [(5.7, 6.08), (5.7, 6.03)], arrow=False, unlabeled_ok=True); sh.line("A", [(5.45, 5.97), (5.45, 6.03), (5.95, 6.03), (5.95, 5.97)], arrow=False, unlabeled_ok=True)
sh.sym("fan", 5.45, 5.8, tag="FN-Gn-A", tag_pos=None); sh.t(5.0, 5.8, "FN-Gn-A", size=6, weight="bold", ha="right", va="center", role="tag", in_symbol=True)
sh.sym("fan", 5.95, 5.8, tag="FN-Gn-B", tag_pos=None); sh.t(6.4, 5.8, "FN-Gn-B", size=6, weight="bold", ha="left", va="center", role="tag", in_symbol=True)
for _X, _xf in (("A", 5.45), ("B", 5.95)):
    sh.line("A", [(_xf, 5.63), (_xf, 5.58)], arrow=False, unlabeled_ok=True); sh.sym("backdraft_damper", _xf, 5.5, tag=f"BDD-Gn-{_X}", tag_pos=None)
sh.t(5.0, 5.53, "BDD-Gn-A", size=6, weight="bold", ha="right", va="bottom", role="tag"); sh.t(6.4, 5.53, "BDD-Gn-B", size=6, weight="bold", ha="left", va="bottom", role="tag")
sh.line("A", [(5.45, 5.42), (5.45, 5.36), (5.95, 5.36), (5.95, 5.42)], arrow=False, unlabeled_ok=True)
sh.line("A", [(5.7, 5.36), (5.7, 5.2), (5.26, 5.2)], "A-Gn-02", show_label=False, arrow=False)
sh.sym("heater", 5.05, 5.2, tag="HTR-Gn", tag_pos="below")
sh.line("A", [(4.84, 5.2), (3.9, 5.2)], "A-Gn-02", label_pos=(4.5, 5.23)); sh.t(4.62, 4.98, "supply air", size=6, ha="center", role="ref")
resolved_hold(sh, "Fan flow, duct sizes, filtration grade", "OI-100", "(E-188, DR-73): see D-311"); sh.t(6.85, 5.45, "air flow: D-311", size=6, role="ref", src=["E-188"])
sh.line("SIG", [(3.35, 3.95), (6.6, 3.95), (6.6, 5.5), (6.35, 5.5)], arrow=False)
# coolant and condensate
sh.offsheet(7.62, 7.15, "D-320", "CW-Gn-01", direction="left", text=None); sh.line("CW", [(7.0, 7.15), (6.05, 7.15), (6.05, 6.85), (5.91, 6.85)], "CW-Gn-01", label_pos=(6.7, 7.18))
sh.line("CW", [(5.91, 6.7), (6.15, 6.7), (6.15, 6.9), (7.0, 6.9)], "CW-Gn-02", label_pos=(6.7, 6.93), arrow=False); sh.offsheet(7.0, 6.9, "D-320", "CW-Gn-02", direction="right")
sh.offsheet(7.62, 6.6, "D-320", "CW-Gn-07", direction="left", text=None); sh.line("CW", [(7.0, 6.6), (5.91, 6.6)], "CW-Gn-07", label_pos=(6.7, 6.63))
sh.line("CW", [(5.91, 6.45), (6.35, 6.45), (6.35, 6.33), (7.0, 6.33)], "CW-Gn-08", label_pos=(6.7, 6.36), arrow=False); sh.offsheet(7.0, 6.33, "D-320", "CW-Gn-08", direction="right")
sh.t(7.35, 7.42, "half loops A, B: D-320", size=6, ha="center", role="ref")
sh.line("CD", [(5.91, 6.17), (6.25, 6.17), (6.25, 6.03), (7.0, 6.03)], "CD-Gn-01", label_pos=(6.62, 6.06)); sh.offsheet(7.0, 6.03, "D-300", "CD-Gn-01", direction="right"); sh.t(7.62, 6.03, "pan A, B, E", size=6, va="center", role="ref")
# CO2
sh.offsheet(7.62, 4.45, "D-100", "CO2-Gn-01", direction="left", text="from SK-CO2-HAB")
sh.line("CO2", [(7.0, 4.45), (6.51, 4.45)], "CO2-Gn-01", label_pos=(6.765, 4.31), arrow=False); sh.sym("orifice", 6.47, 4.45, tag="RO-CO2-Gn", tag_pos=None); sh.t(6.4, 4.27, "RO-CO2-Gn", size=6, weight="bold", ha="center", va="top", role="tag"); sh.line("CO2", [(6.43, 4.45), (6.41, 4.45)], "CO2-Gn-01", show_label=False, arrow=False)
sh.sym("valve", 6.3, 4.45, tag="V-CO2-Gn", tag_pos="above")
sh.line("CO2", [(6.19, 4.45), (5.83, 4.45)], "CO2-Gn-01", show_label=False, arrow=False)
sh.sym("control_valve", 5.72, 4.45, tag="XV-CO2-Gn", tag_pos=None); sh.t(5.72, 4.25, "XV-CO2-Gn FC", size=6, weight="bold", ha="center", va="top", role="tag")
sh.line("CO2", [(5.61, 4.45), (5.31, 4.45)], "CO2-Gn-01", show_label=False, arrow=False)
sh.sym("check_valve", 5.2, 4.45, tag="CV-CO2-Gn", tag_pos="above", direction="left")
sh.line("CO2", [(5.09, 4.45), (4.72, 4.45)], "CO2-Gn-01", show_label=False, arrow=False)
sh.sym("control_valve", 4.6, 4.45, tag="FCV-Gn-106", tag_pos=None); sh.t(4.6, 4.25, "FCV-Gn-106 FC", size=6, weight="bold", ha="center", va="top", role="tag")
sh.line("CO2", [(4.48, 4.45), (4.3, 4.45), (4.3, 5.2)], "CO2-Gn-01", show_label=False); sh.dot(4.3, 5.2, "A")
sh.line("SIG", [(3.35, 3.8), (3.7, 3.8), (3.7, 4.8), (4.6, 4.8)], arrow=False)
resolved_hold(sh, "CO2 set point and supply rate", "OI-100", "(E-188): see D-311"); sh.t(6.95, 4.88, "CO2: D-311", size=6, role="ref", src=["E-188"])
# exchange with spine
sh.line("A", [(2.2, 8.0), (2.2, 8.9), (6.95, 8.9)], "A-Gn-03", label_pos=(5.6, 8.93)); sh.offsheet(6.95, 8.9, "D-100", "A-Gn-03", direction="right", text="to spine A-SP-02")
sh.sym("smoke_damper", 3.6, 8.9, tag="DMP-Gn-01", tag_pos="below"); sh.t(3.78, 9.05, "FC", size=6, weight="bold", role="ref")
sh.sym("valve", 6.3, 8.9, tag="XV-Gn-31", tag_pos=None); sh.t(6.3, 9.05, "XV-Gn-31 FC", size=6, weight="bold", ha="center", role="tag")
sh.offsheet(7.62, 8.35, "D-100", "A-Gn-04", direction="left", text=None); sh.line("A", [(7.0, 8.35), (2.85, 8.35), (2.85, 8.0)], "A-Gn-04", label_pos=(5.6, 8.38))
sh.sym("valve", 6.3, 8.35, tag="XV-Gn-32", tag_pos=None); sh.t(6.3, 8.5, "XV-Gn-32 FC", size=6, weight="bold", ha="center", role="tag"); sh.sym("smoke_damper", 4.4, 8.35, tag="DMP-Gn-02", tag_pos="below"); sh.t(4.58, 8.5, "FC", size=6, weight="bold", role="ref"); sh.t(7.31, 8.07, "from spine A-SP-01", size=6, ha="center", role="ref")
sh.line("SIG", [(2.15, 3.75), (0.8, 3.75), (0.8, 9.55), (4.4, 9.55), (4.4, 8.72)], arrow=False); sh.line("SIG", [(3.6, 9.55), (3.6, 9.28)], arrow=False)
resolved_hold(sh, "Exchange air flow rate", "OI-100", "(E-166): flow per room set, see D-310"); sh.t(1.1, 9.25, "36 to 180 m3/h (DR-209)", size=6, role="ref", va="center", src=["E-522", "DR-209"]); resolved_hold(sh, "Alarm and trip set points (O2, CO2, temperature, smoke)", "OI-103", "(E-192, DR-75): see D-612"); sh.t(2.12, 8.25, "set points: D-612", size=6, ha="right", role="ref", src=["E-192"])
resolved_hold(sh, "Trace contaminant filter media and change interval", "OI-100", "(E-189): side stream, see D-311"); sh.t(6.1, 8.12, "ethylene filter: D-311", size=6, ha="right", role="ref", src=["E-189"])
# right panel
y = sh.table(11.0, 10.0, ["Parameter", "Case A", "Case B", "Source"], [("Total pressure (kPa abs)", "56.5", "66.2", "REQ-011, REQ-036"), ("O2 fraction (%)", "34", "28.5", "REQ-011, REQ-036"),
    ("O2 partial pressure (kPa)", f1(56.5 * .34), f1(66.2 * .285), "derived"), ("Temperature (degC)", "18 to 27", "18 to 27", "REQ-011"),
    ("Crew RH, min mean / comfort (%)", "25 / 30 to 60", "25 / 30 to 60", "NASA-STD-3001"),
    ("Crew CO2 limit, 1 h mean (mmHg)", "3", "3", "NASA-STD-3001"), ("  same limit as fraction (ppm)", f0(3 / 7.50062 / 56.5 * 1e6), f0(3 / 7.50062 / 66.2 * 1e6), "derived")],
    [2.3, 0.85, 0.85, 1.4], src_rows=[["REQ-011", "REQ-036"]] * 4 + [["NASA-STD-3001"]] * 3, size=6.2, title="Atmosphere (both cases)")
sh.t(11.0, y - 0.15, "Growth room RH and temperature set points, reheat need: see D-311 (E-188).", size=6.2, role="ref", src=["E-188"]); resolved_hold(sh, "Growth room RH and temperature set points; reheat need", "OI-100", "(E-188): see D-311")
rows = []; src = []; _p10()   # E-340: D-310 module table on the bigger crop plan
for g in G:
    m = MOD[g]; rows.append((g, f1(m["design_kW"]), f1(PKM[g]["peak_design"]), f1(m["transp_kg_d"] * 2.45e3 / 86400), f0(m["transp_kg_d"]), f2(m["o2_kg_d"]))); src.append(["E-049", "E-057", "E-058", "E-062", "E-485"])
rows.append(("Total", f1(TOT["design_kW"]), f1(PK["total_peak_design"]), f1(TOT["transp_kg_d"] * 2.45e3 / 86400), f0(TOT["transp_kg_d"]), f2(TOT["o2_kg_d"]))); src.append(["E-049", "E-058", "E-062"]); _p9()
y = sh.table(11.0, y - 0.55, ["Module", "Heat avg (kW)", "Heat peak (kW)", "Latent avg (kW)", "Transpired (kg/d)", "Crop O2 (kg/d)"], rows, [0.65, 0.85, 0.9, 0.95, 1.05, 0.9], src_rows=src, size=6.2, title="Heat and gas, bigger crop plan (E-340); HX-Gn, CW: D-321")
yn = notes(sh, 11.0, y - 0.35, [("Heat to coolant is taken equal to module electrical input (E-049), an upper bound: some heat leaves with exchange air A-Gn-03 and through the shell. Latent part = transpired water times its latent heat of vaporization (E-057).", ["E-049", "E-057"]),
    ("Crop O2 " + f2(TOTP["o2_kg_d"]) + " kg/d exceeds crew use 13.4 kg/d; the light surplus (peak 0.036 kg/h) goes to ECLSS-HAB (IR-01), but over the day the food system is short about 4.7 kg/d (IR-10). Rising O2 adds fire risk, most at case A (E-057).", ["E-340", "C-120", "E-217", "E-057"]),
    ("A model controller held CO2 at 1,233 to 1,662 ppm (C-267), well below the crew limit in both cases; the set point is 1,200 ppm (D-311).", ["C-267"]),
    ("Rev AC: XV-Gn-31 and XV-Gn-32, pressure-tight and spring-closed at the module wall, close within 4.5 s on decompression (SF-14, SF-35), on smoke (SF-04, D-622) or by hand switch HS-Gn-361 at the hatch.", ["E-081", "E-540", "E-543"]),
    ("Spine air A-Gn-04 enters the room directly as exchange air; O2-rich room air leaves in A-Gn-03 (air duct). There is no separate O2 line.", []),
    ("Night boost (DR-138, E-406): one room at a time, 450 m3/h of spine air (4 crew at 127 mmHg), branch 0.25 m (D-417); locked out during commons meals (670 of the duct's 1,164 m3/h). DMP-Gn-01/02 open from a fifth to full as room O2 goes from 0.20 to 0.35 point over the corridor; at most 180 m3/h a room. Only during a meal the four share 446 m3/h; in a boost three share 414. Lamps dim from 0.40 point (E-544, E-556). Entry check: D-612. " + sh.hold_label("Night boost: maker of the dampers and of the fan (E-406, E-544)", "OI-542") + ".", ["E-405", "E-406", "E-522", "E-544", "E-556"]),
    ("HX-Gn has two coil sections, A and B, each on its own coolant half loop to the habitat loop (D-320), so one leak or pump loss leaves half the cooling. A separate coil body HX-Gn-E downstream, on the food system's own emergency loop TCS-EM (D-330), carries the survival heat if the habitat loop is lost, and also while the A and B body is replaced (E-066, E-067). Two fans in parallel, FN-Gn-A on essential bus ESB-01 and FN-Gn-B on ESB-02, each with its own backdraft damper (BDD-Gn-A, BDD-Gn-B, gravity, closes on reverse flow so a stopped fan does not short-circuit the other), move air through both coil bodies, so one fan or bus failure keeps air on every coil (DR-16, E-065).", ["E-064", "E-065", "E-067"]),
    ("If CTL-Gn stops, the hardwired relay DFR-Gn runs both fans and both coolant pumps at fixed speed and SIS-01 holds the lights off (SF-24, E-067). Radiation-tolerant CTL-Gn: " + sh.hold_label("Radiation-tolerant CTL-Gn hardware or hot standby", "OI-137") + ". Trends: VT-Gn-131, TT-Gn-133 (coil approach), motor currents. TSH-Gn-134 (diverse cut, SF-29) is on D-200.", ["E-067"]),
    ("HTR-Gn is one supply-air heater with two duties: reheat under CTL-Gn, and room freeze protection on low temperature (SF-12). Fed from both essential buses, never shed; rated 12.5 kW, the larger duty, in three stages (E-180, DR-69). Trace heating of lines and tanks: D-300.", ["E-180"]),
    ("SIS-01 uses its own sensors and relays (signal table) and acts on its own final elements, or through its own relay where it shares a device with CTL-Gn (D-600). CTL-Gn uses paired analyzers (AT-Gn-101 with AT-Gn-112 for O2, AT-Gn-102 with AT-Gn-113 for CO2), alarms if they disagree, and dims LED-Gn as O2 rises. With no power dampers shut, lights off.", ["E-057"])], w=5.6, size=6.0)
SGL = ["CTL-Gn to FN-Gn-A/B, TCV-Gn-107/117 (D-320), FCV-Gn-106, DMP-Gn-01/02, HTR-Gn, LED-Gn dimming, LCV-Gn-205 and P-DOS-Gn (D-300): normal control.",
       "CTL-Gn and WDT-Gn to DFR-Gn: healthy signal; if it is lost, DFR-Gn runs FN-Gn-A/B and P-CW-Gn-A/B at fixed speed (SF-24).",
       "WDT-Gn to ANN-01: alarm when CTL-Gn stops or a set point leaves fixed limits.",
       "SIS-01 inputs: AT-Gn-108, AT-Gn-143, AT-Gn-144 (O2, 2 of 3 at canopy height), AT-Gn-109, AT-Gn-111, AT-Gn-153, AT-Gn-154 (CO2, 2 of 3 at crew height), TT-Gn-110, PT-Gn-114 (here); LS, FS and TS switches (D-320); AT-Gn-208 (D-300).",
       "SIS-01 outputs: close XV-Gn-31/32 on decompression (SF-14, SF-35) and on smoke; close DMP-Gn-01/02 and XV-CO2-Gn, stop FN-Gn-A/B on smoke, open K-LED-Gn and K-SHD-Gn; CTL-Gn cannot override (D-600)."]
_y = 1.95; sh.t(6.35, _y, "Signal table (dotted lines on this sheet)", size=7, weight="bold", role="ref"); _y -= 0.19
for ln0 in SGL:
    for ln in wrap(ln0, 104): sh.t(6.35, _y, ln, size=6, role="ref"); _y -= 0.135
    _y -= 0.03
resolved_hold(sh, "HTR-Gn rating (larger of reheat and freeze protection duty)", "OI-98", "(E-180, DR-69): rated in the notes")
resolved_new(sh, "Per-room light, air, water and feeder tables after wheat moves to G4 (E-482)", "(E-485, DR-199): refitted plan on 15 sheets"); sh.t(11.75, 10.47, "per-room figures: refitted crop plan (E-482, E-485)", size=6, role="ref", va="center", src=["E-485"])
save(sh, "D-310_Air_CO2_O2_heat_PID", holdpos=(0.45, 2.02), holdw=[0.6, 4.4, 0.7], keypos=(0.45, 2.78), keycols=4, keycolw=2.78, holdrowh=0.145)
exec(open("d311_section_gv.py").read())

# ---------------- D-320 ----------------
sh = S("D-320"); head(sh, "Module coolant drawn as TYPICAL (G1 to G4): two independent half loops A and B, each from one HX-Gn coil section through its own plate exchanger to the habitat thermal loop TCS-HAB.")
bnd(sh, 0.6, 3.05, 10.6, 9.3); sh.t(0.7, 9.08, "Typical growth module Gn (G1 to G4); values per schedule", size=7, weight="bold", role="ref")
HL = {"A": dict(y0=7.75, n=0, dis="CW-Gn-21", suc="CW-Gn-02", ret="CW-Gn-01", tk="CW-Gn-05", byp="CW-Gn-06", tcv="TCV-Gn-107"),
      "B": dict(y0=5.35, n=10, dis="CW-Gn-22", suc="CW-Gn-08", ret="CW-Gn-07", tk="CW-Gn-11", byp="CW-Gn-12", tcv="TCV-Gn-117")}
XP, XC, XF, X3, XS, XH = 2.85, 3.35, 3.95, 4.2, 4.45, 5.3   # Rev R: pump, check valve, FT, A3, FS/TS, exchanger (suction valve A5 added)
for X, d in HL.items():
    y0 = d["y0"]; n = d["n"]; L = lambda k: str(300 + n + k)
    sh.t(0.7, y0 + 1.02, f"Half loop {X}", size=6.5, weight="bold", role="ref")
    sh.offsheet(0.62, y0, "D-310", d["suc"], direction="right"); sh.t(0.93, y0 - 0.17, "from HX-Gn", size=6, ha="center", va="top", role="ref"); sh.t(0.93, y0 - 0.29, f"section {X}", size=6, ha="center", va="top", role="ref")  # E-120
    sh.line("CW", [(1.24, y0), (2.24, y0)], d["suc"], label_pos=(1.72, y0 + 0.1), arrow=False)
    sh.sym("instrument", 1.45, y0 + 0.42, tag=f"TT-Gn-{L(3)}", letters="TT", loop=L(3)); sh.line("PC", [(1.45, y0 + 0.23), (1.45, y0)], arrow=False)
    sh.dot(1.95, y0, "CW"); sh.line("CW", [(1.95, y0), (1.95, y0 + 0.35)], d["tk"], label_pos=(2.01, y0 + 0.2), ha="left", arrow=False)
    sh.sym("tank", 1.95, y0 + 0.55, tag=f"TK-CW-Gn-{X}", tag_pos=None, w=0.36, h=0.4); sh.t(1.74, y0 + 0.86, f"TK-CW-Gn-{X}", size=6, weight="bold", ha="right", role="tag")
    sh.line("CW", [(1.95, y0 + 0.75), (1.95, y0 + 0.84)], d["tk"], show_label=False, arrow=False); sh.sym("psv", 1.95, y0 + 0.95, tag=f"PSV-Gn-{L(6)}", tag_pos="right")
    if X == "A": sh.line("CW", [(1.95, y0 + 1.06), (1.95, y0 + 1.2), (2.75, y0 + 1.2)], "CW-Gn-23", label_pos=(2.35, y0 + 1.23), arrow=False); sh.sym("box", 3.1, y0 + 1.2, tag="TK-CT-Gn", tag_pos=None, w=0.7, h=0.16, label="TK-CT-Gn")
    else: sh.line("CW", [(1.95, y0 + 1.06), (1.95, y0 + 1.15), (2.45, y0 + 1.15)], "CW-Gn-24", show_label=False); sh.t(2.5, y0 + 1.15, "CW-Gn-24 to TK-CT-Gn", size=6, va="center", role="ref")
    _cs, _cr = ("CW-Gn-15", "CW-Gn-16") if X == "A" else ("CW-Gn-17", "CW-Gn-18")   # E-488 (F6): cold-plate branch, off the pump discharge and back to the coil side (D-311)
    sh.dot(4.72, y0, "CW"); sh.line("CW", [(4.72, y0), (4.72, y0 + 0.52)], _cs, label_pos=(4.76, y0 + 0.3), ha="left"); sh.t(4.72, y0 + 0.57, "D-311", size=6, weight="bold", ha="center", role="ref")
    sh.dot(2.57, y0, "CW"); sh.line("CW", [(2.57, y0 - 0.31), (2.57, y0 - 0.04)], _cr, show_label=False); sh.t(2.62, y0 - 0.3, f"{_cr}, D-311", size=6, ha="left", va="center", role="lineid", color=LS["CW"][0])   # warm return goes to the pump suction, not to the coil supply
    sh.sym("instrument", 2.68, y0 + 0.55, tag=f"LS-Gn-{L(5)}", letters="LS", loop=L(5)); sh.line("PC", [(2.49, y0 + 0.55), (2.13, y0 + 0.55)], arrow=False)
    sh.sym("valve", 2.35, y0, tag=f"V-CW-Gn-{X}5", tag_pos=None); sh.t(2.22, y0 - 0.19, f"V-CW-Gn-{X}5", size=6, weight="bold", ha="center", va="center", role="tag")
    sh.line("CW", [(2.46, y0), (XP - 0.16, y0)], d["suc"], show_label=False, arrow=False)
    sh.sym("pump", XP, y0, tag=f"P-CW-Gn-{X}", tag_pos="above")
    sh.line("CW", [(XP + 0.16, y0), (XC - 0.11, y0)], d["dis"], show_label=False, arrow=False); sh.sym("check_valve", XC, y0, tag=f"CV-CW-Gn-{X}", tag_pos="below")
    sh.sym("instrument", XF, y0 + 0.42, tag=f"FT-Gn-{L(2)}", letters="FT", loop=L(2)); sh.line("PC", [(XF, y0 + 0.23), (XF, y0)], arrow=False)
    sh.line("CW", [(XC + 0.11, y0), (XH - 0.5, y0)], d["dis"], label_pos=(XC + 0.17, y0 + 0.03), ha="left")
    sh.sym("instrument", XS, y0 + 0.42, tag=f"FS-Gn-{L(7)}", letters="FS", loop=L(7)); sh.line("PC", [(XS, y0 + 0.23), (XS, y0)], arrow=False); sh.line("SIG", [(XS, y0 + 0.61), (XS, y0 + 1.1)], arrow=False)
    sh.sym("instrument", XS, y0 - 1.1, tag=f"TS-Gn-{L(8)}", letters="TS", loop=L(8)); sh.line("PC", [(XS, y0 - 0.91), (XS, y0 - 0.7)], arrow=False)
    if X == "A": sh.line("SIG", [(XS + 0.19, y0 - 1.1), (8.7, y0 - 1.1), (8.7, 8.2), (8.85, 8.2)], arrow=False)
    else: sh.line("SIG", [(XS + 0.19, y0 - 1.1), (10.3, y0 - 1.1), (10.3, y0 + 1.1)], arrow=False)
    sh.sym("box", XH, y0 - 0.35, tag=f"HX-CW-Gn-{X}", tag_pos=None, w=1.0, h=0.95, allow_text_over=True); sh.ax.plot([XH - 0.5, XH + 0.5], [y0 - 0.825, y0 + 0.125], color="k", lw=0.8, zorder=6)
    sh.t(XH, y0 + 0.2, f"HX-CW-Gn-{X}", size=6, weight="bold", ha="center", role="tag"); sh.t(XH + 0.15, y0 - 0.6, "plate", size=6, ha="center", role="ref", in_symbol=True)
    sh.line("CW", [(XH - 0.5, y0 - 0.7), (3.71, y0 - 0.7)], d["ret"], show_label=False, arrow=False)
    sh.sym("control_valve", 3.6, y0 - 0.7, tag=d["tcv"], tag_pos=None); sh.t(3.6, y0 - 0.86, d["tcv"] + " FO", size=6, weight="bold", ha="center", va="top", role="tag")
    sh.line("CW", [(3.49, y0 - 0.7), (1.24, y0 - 0.7)], d["ret"], label_pos=(2.5, y0 - 0.86)); sh.offsheet(1.24, y0 - 0.7, "D-310", d["ret"], direction="left", text=f"to HX-Gn section {X}")
    sh.sym("instrument", 1.6, y0 - 1.1, tag=f"TT-Gn-{L(1)}", letters="TT", loop=L(1)); sh.line("PC", [(1.6, y0 - 0.91), (1.6, y0 - 0.7)], arrow=False)
    sh.dot(3.9, y0 - 0.7, "CW"); sh.line("CW", [(3.9, y0 - 0.7), (3.9, y0 - 0.4), (1.86, y0 - 0.4)], d["byp"], label_pos=(2.95, y0 - 0.58), arrow=False)
    sh.sym("control_valve", 1.75, y0 - 0.4, tag=f"PDCV-Gn-{L(4)}", tag_pos=None); sh.t(1.75, y0 - 0.52, f"PDCV-Gn-{L(4)}", size=6, weight="bold", ha="center", va="top", role="tag")
    sh.line("CW", [(1.64, y0 - 0.4), (1.5, y0 - 0.4), (1.5, y0)], d["byp"], show_label=False); sh.dot(1.5, y0, "CW")
    if X == "A": sh.line("SIG", [(2.68, y0 + 0.74), (2.68, y0 + 1.1), (9.6, y0 + 1.1), (9.6, 8.36)], arrow=False)
    else: sh.line("SIG", [(2.68, y0 + 0.74), (2.68, y0 + 1.1), (10.3, y0 + 1.1), (10.3, 8.2), (9.95, 8.2)], arrow=False)
# habitat side headers (shifted right in Rev R)
sh.offsheet(8.22, 8.6, "D-100", "CW-Gn-03", direction="left", text="from TCS-HAB (CW-SP-01)")
sh.line("CW", [(7.6, 8.6), (6.5, 8.6), (6.5, 5.35), (5.8, 5.35)], "CW-Gn-03", label_pos=(7.05, 8.63)); sh.dot(6.5, 7.75, "CW"); sh.line("CW", [(6.5, 7.75), (5.8, 7.75)], "CW-Gn-03", show_label=False)
sh.line("CW", [(5.8, 4.65), (6.9, 4.65), (6.9, 8.05), (7.6, 8.05)], "CW-Gn-04", label_pos=(7.25, 8.08)); sh.offsheet(7.6, 8.05, "D-100", "CW-Gn-04", direction="right", text="to TCS-HAB (CW-SP-02)")
sh.dot(6.9, 7.05, "CW"); sh.line("CW", [(5.8, 7.05), (6.9, 7.05)], "CW-Gn-04", show_label=False, arrow=False)
for _tg, _x, _y, _tp in (("V-CW-Gn-A1", 6.15, 7.75, "above"), ("V-CW-Gn-A2", 6.15, 7.05, "below"), ("V-CW-Gn-B1", 6.15, 5.35, "above"), ("V-CW-Gn-B2", 6.15, 4.65, "below")): sh.sym("valve", _x, _y, tag=_tg, tag_pos=_tp)
for _X, _y0 in (("A", 7.75), ("B", 5.35)):
    sh.sym("valve", X3, _y0, tag=f"V-CW-Gn-{_X}3", tag_pos="below"); sh.sym("valve", 4.35, _y0 - 0.7, tag=f"V-CW-Gn-{_X}4", tag_pos="above")
sh.sym("box", 9.4, 8.2, tag="SIS-01", tag_pos=None, w=1.1, h=0.32, ref=True, allow_text_over=True); sh.t(9.4, 8.2, "SIS-01 (D-600)", size=6, ha="center", va="center", weight="bold", role="tag", in_symbol=True)
sh.sym("box", 9.4, 5.3, tag="CTL-Gn", tag_pos=None, w=1.1, h=0.32, ref=True, allow_text_over=True); sh.t(9.4, 5.3, "CTL-Gn (D-310)", size=6, ha="center", va="center", weight="bold", role="tag", in_symbol=True)
sh.t(8.85, 7.9, "SIS-01: low level, low flow or", size=6, role="ref"); sh.t(8.85, 7.76, "high temperature on a half loop", size=6, role="ref"); sh.t(8.85, 7.62, "opens K-LED-Gn and K-SHD-Gn;", size=6, role="ref"); sh.t(8.85, 7.48, "both halves hot: module shed,", size=6, role="ref"); sh.t(8.85, 7.34, "TCS-EM full (SF-03, SF-05, SF-26)", size=6, role="ref")
sh.t(8.85, 5.0, "CTL-Gn reads TT-Gn-301, 303,", size=6, role="ref"); sh.t(8.85, 4.86, "311, 313 and FT-Gn-302, 312;", size=6, role="ref"); sh.t(8.85, 4.72, "runs both pumps; sets TCVs", size=6, role="ref")
resolved_hold(sh, "Coolant type, loop temperatures and capacity", "OI-101", "(E-195): water; see D-321"); resolved_hold(sh, "Pump flow and head", "OI-101", "(E-195): see D-321"); sh.t(6.3, 9.02, "coolant, pump and exchanger sizing: D-321", size=6, ha="center", role="ref", src=["E-195"])
resolved_hold(sh, "Interface exchanger duty margin and approach temperature", "OI-101", "(E-195): see D-321")
sh.t(0.75, 3.55, "Each half loop has its own pump, plate exchanger, expansion tank (relief PSV, fill, vent and drain at the tank), level switch, flow switch and temperature switch; only the habitat headers are shared.", size=6, role="ref")
sh.t(0.75, 3.4, "Room temperature control is by TCV-Gn-107 and TCV-Gn-117 through CTL-Gn; the safety trips SF-03 and SF-05 are on D-600. If TCS-HAB is lost, the separate coil HX-Gn-E on TCS-EM takes the survival heat (D-330).", size=6, role="ref")
rows = []; src = []; _E62P = json.load(open("../E485/tables/e062.json")); _A2, _B2 = _E62P["partA"]["modules"], _E62P["partB"]["modules"]   # E-366: bigger crop plan (E-340)
for g in G:
    a = _A2[g]; b = _B2[g]; rows.append((g, f1(a["design_kW"]), f1(a["peak_design"]), f1(a["peak_design"] / 2), f1(b["resid_shed_kW"]))); src.append(["E-485", "E-062"])
rows.append(("Total", f1(_E62P["partA"]["totals"]["design"]), f1(_E62P["partA"]["totals"]["peak"]), f1(_E62P["partA"]["totals"]["peak"] / 2), "")); src.append(["E-340", "E-366"])
resolved_new(sh, "Coolant loops, pumps and exchangers re-sized, G4 first (E-195)", "(E-366): water passes on the bigger crop plan, see D-320, D-321")
_rng = lambda d, k, f=1.0: f"{min(v[k] * f for v in d.values()):.1f} to {max(v[k] * f for v in d.values()):.1f}"
y = sh.table(11.0, 10.0, ["Module", "Heat avg (kW)", "Heat peak (kW)", "Each half loop (kW)", "Left after shed (kW)"], rows, [0.7, 0.85, 0.9, 1.05, 1.1], src_rows=src, size=6.2, title="Heat to reject (size each half loop for half the peak)")
yn = notes(sh, 11.0, y - 0.35, [("Heat to coolant is taken equal to module electrical input (E-049, non-lighting split per E-062), an upper bound, as on D-310.", ["E-049", "E-062"]),
  ("LED cold plates (DR-73): each half loop also feeds cold plates HX-Gn-L on half the LED-Gn fixtures, A through CW-Gn-15 and CW-Gn-16, B through CW-Gn-17 and CW-Gn-18, held at 19 degC or warmer by a jet and a self-acting valve (D-427, E-564). Each module loop is closed and separated from the habitat loop by its plate exchanger, so a module leak loses that half loop's coolant only and habitat coolant never enters the growth room. Pump P-CW-Gn-A is on essential bus ESB-01 and P-CW-Gn-B on ESB-02 (D-210), so one bus fault also leaves one half loop. Isolation valves V-CW-Gn-A1, V-CW-Gn-A2, V-CW-Gn-B1 and V-CW-Gn-B2 on the habitat side of each exchanger let a leaking exchanger be shut off from TCS-HAB and repaired while the other half loop runs. On the module side, V-CW-Gn-A3 and V-CW-Gn-A4 close in the exchanger, so it can be swapped without draining the half loop; the suction valve V-CW-Gn-A5 with V-CW-Gn-A3 closes in the pump, its check valve and flow transmitter, so the pump can be swapped the same way. Half loop B alike (V-CW-Gn-B3 to V-CW-Gn-B5). The expansion tank stays on the loop side (E-066, E-068). Each coolant pump has motor current and vibration monitoring for CTL-Gn trends.", ["E-066", "E-067"]),
  ("Loss of one half loop (leak, pump or exchanger): LS-Gn-305 or LS-Gn-315 low-low trips SIS-01, which switches the lights off and sheds non-survival loads (K-SHD-Gn). What is left, " + _rng(_B2, "resid_shed_kW") + " kW, is well inside the " + _rng(_A2, "peak_design", 0.5) + " kW the other half loop carries (E-062, E-340). With lights off only, " + _rng(_A2, "nonlight_design") + " kW of non-lighting heat would stay on, about equal to what one half loop carries, so there would be no margin; load shed is what makes one loop enough.", ["E-062", "E-340"]),
  ("Safety-layer switches per half loop: level (LS-Gn-305, a leak), flow (FS-Gn-307, pump stop or blockage), temperature (TS-Gn-308, habitat-side flow lost or fouling); B half alike. TT-Gn-110 room temperature high-high (D-310) is the backstop, and covers a coil valve stuck shut. Every coolant failure mode has a safety-layer sensor and action (E-063).", ["E-063"]),
  ("SF-26 acts per module: if both half loops of a module run hot (TS-Gn-308 and TS-Gn-318), that module's SIS-01 channel sheds it to survival loads, removes power from its TCV-Gn-321 (fails open) and starts the emergency loop TCS-EM at full duty through its own contact; any channel can start TCS-EM and a false start is safe. If the habitat loop TCS-HAB is lost, every module trips this way on its own sensors, so no cross-module logic is needed; survival heat is then at most 42.6 kW in total (C-253). TCS-EM shares no pump, pipe, exchanger or radiator with TCS-HAB (D-330, E-064).", ["C-253", "E-064"]),
  ("PDCV-Gn-304 and PDCV-Gn-314 are self-acting bypasses: each opens on rising pump differential pressure as its TCV closes, so the pump keeps minimum flow.", []),
  ("After 15 min, and once humidity is under 80%, CTL-Gn may bring back the half of the lamps on the live loop. HTR-Gn dries the air: on from 72%, full at 76% (E-521). Restoring the lost half loop is a repair task.", ["E-521"]),
  ("Rev AB (E-080): relief valves PSV-Gn-306 and PSV-Gn-316 discharge to closed catch tank TK-CT-Gn, not the room. TK-CW-Gn 12 L (needs 7 to 10: swelling, 3% spare before LS trips, gas cushion 120 to 225 kPa), TK-CT-Gn 19 L, emptied by hand; places: D-430 (E-569). Each module half loop runs above the habitat loop pressure, so a failed plate exchanger leaks module coolant out, not habitat fluid in; the habitat-side fluid must be non-toxic (interface IR-06).", ["E-080"]),
  ("With no power at all the half loops cannot be heated or drained, so each half loop drains itself with no power, pushed by nitrogen (" + (resolved_hold(sh, "Freeze-tolerant coolant for the module half loops", "OI-138", "(E-196): no liquid survives; drained with no power, nitrogen push, D-321 Detail A") or "D-321 Detail A") + "; E-068, E-195, E-196).", ["E-068", "E-195", "E-196"])], w=5.6)
save(sh, "D-320_Heat_rejection_PID", holdpos=(5.25, 2.0), holdw=[0.6, 4.4, 0.7], keypos=(0.45, 2.75), keycols=3, keycolw=3.4)
exec(open("d321_section_ha.py").read())

# ---------------- D-330 ----------------
E64 = json.load(open("e064_out.json")); Q64 = E64["Q_kW"]; A64 = E64["radiator_m2_range"]; RT64 = E64["radiator_t"]; S164 = E64["options"]["S1"]["mass"]
sh = S("D-330"); head(sh, "Emergency heat sink TCS-EM, inside loop: the food system's own glycol loop, independent of TCS-HAB; it rejects heat through HX-EM-01 to the outside loop on D-331 (DR-65). Module branch is TYPICAL.")
bnd(sh, 0.6, 3.05, 10.6, 9.5); sh.t(2.75, 9.33, "TCS-EM inside pump skid and interface exchanger (one for the food system)", size=7, weight="bold", role="ref")
# return header up the left side into the skid
sh.line("CW", [(8.6, 5.3), (0.9, 5.3), (0.9, 8.3), (1.45, 8.3)], "CW-EM-03", label_pos=(6.3, 5.33)); sh.t(8.65, 5.3, "from G1 to G4", size=6, va="center", role="ref")
sh.dot(1.6, 8.3, "CW"); sh.line("CW", [(1.45, 8.3), (2.1, 8.3)], "CW-EM-03", show_label=False, arrow=False)
sh.line("CW", [(1.6, 8.3), (1.6, 8.6)], "CW-EM-05", label_pos=(1.66, 8.45), ha="left", arrow=False)
sh.sym("tank", 1.6, 8.8, tag="TK-EM-01", tag_pos=None, w=0.36, h=0.4); sh.t(1.38, 8.7, "TK-EM-01", size=6, weight="bold", ha="right", role="tag")
sh.line("CW", [(1.6, 9.0), (1.6, 9.06)], "CW-EM-05", show_label=False, arrow=False); sh.sym("psv", 1.6, 9.17, tag="PSV-EM-505", tag_pos="left")
sh.sym("instrument", 2.2, 8.85, tag="LS-EM-504", letters="LS", loop="504"); sh.line("PC", [(2.01, 8.85), (1.78, 8.85)], arrow=False)
# two pumps in parallel
sh.dot(2.1, 8.3, "CW")
for X, yy in (("A", 8.7), ("B", 7.9)):
    sh.line("CW", [(2.1, 8.3), (2.1, yy), (2.44, yy)], "CW-EM-01", show_label=False, arrow=False)
    sh.sym("pump", 2.6, yy, tag=f"P-EM-01{X}", tag_pos="below")
    sh.line("CW", [(2.76, yy), (3.09, yy)], "CW-EM-01", show_label=False, arrow=False); sh.sym("check_valve", 3.2, yy, tag=f"CV-EM-01{X}", tag_pos=None); sh.t(3.2, yy + 0.16, f"CV-EM-01{X}", size=6, weight="bold", ha="center", va="bottom", role="tag")
    sh.line("CW", [(3.31, yy), (3.6, yy), (3.6, 8.3)], "CW-EM-01", show_label=False, arrow=False)
sh.dot(3.6, 8.3, "CW")
sh.line("CW", [(3.6, 8.3), (5.75, 8.3)], "CW-EM-01", label_pos=(4.7, 8.14))
sh.sym("instrument", 4.15, 8.75, tag="FS-EM-501", letters="FS", loop="501"); sh.line("PC", [(4.15, 8.56), (4.15, 8.3)], arrow=False)
sh.sym("instrument", 5.2, 8.75, tag="TT-EM-502", letters="TT", loop="502"); sh.line("PC", [(5.2, 8.56), (5.2, 8.3)], arrow=False)
# radiator and bypass
sh.sym("box", 6.6, 8.3, tag="HX-EM-01", tag_pos=None, w=1.7, h=0.85, allow_text_over=True); sh.t(6.6, 8.44, "HX-EM-01", size=6.5, weight="bold", ha="center", role="tag", in_symbol=True); sh.t(6.6, 8.26, "interface exchanger", size=6, ha="center", role="ref", in_symbol=True); sh.t(6.6, 8.1, "outside loop: D-331", size=6, ha="center", role="ref", in_symbol=True)
sh.dot(5.5, 8.3, "CW"); sh.line("CW", [(5.5, 8.3), (5.5, 7.45), (6.49, 7.45)], "CW-EM-04", label_pos=(5.9, 7.29), arrow=False)
sh.sym("control_valve", 6.6, 7.45, tag="TCV-EM-506", tag_pos=None); sh.t(6.6, 7.33, "TCV-EM-506 FC", size=6, weight="bold", ha="center", va="top", role="tag")
sh.line("CW", [(6.71, 7.45), (7.7, 7.45), (7.7, 8.3)], "CW-EM-04", show_label=False, arrow=False); sh.dot(7.7, 8.3, "CW")
sh.line("CW", [(7.45, 8.3), (9.3, 8.3), (9.3, 5.9), (2.2, 5.9)], "CW-EM-02", label_pos=(8.1, 8.33)); sh.t(2.15, 5.9, "to G1 to G4", size=6, ha="right", va="center", role="ref")
sh.sym("instrument", 8.6, 8.75, tag="TT-EM-503", letters="TT", loop="503"); sh.line("PC", [(8.6, 8.56), (8.6, 8.3)], arrow=False)
# typical module branch
bnd(sh, 2.35, 3.85, 8.1, 5.12); sh.t(2.45, 4.97, "Typical growth module Gn branch (G1 to G4)", size=6.5, weight="bold", role="ref")
sh.dot(7.5, 5.9, "CW"); sh.line("CW", [(7.5, 5.9), (7.5, 4.55), (6.62, 4.55)], "CW-Gn-13", label_pos=(7.05, 4.58)); sh.offsheet(6.62, 4.55, "D-310", "CW-Gn-13", direction="left", text="to HX-Gn-E")
sh.offsheet(2.6, 4.25, "D-310", "CW-Gn-14", direction="right", text=None); sh.t(2.91, 4.07, "from HX-Gn-E", size=6, ha="center", va="top", role="ref")
sh.line("CW", [(3.22, 4.25), (3.89, 4.25)], "CW-Gn-14", label_pos=(3.55, 4.28), arrow=False)
sh.sym("control_valve", 4.0, 4.25, tag="TCV-Gn-321", tag_pos=None); sh.t(4.0, 4.08, "TCV-Gn-321 FO", size=6, weight="bold", ha="center", va="top", role="tag")
sh.line("CW", [(4.11, 4.25), (4.8, 4.25), (4.8, 5.3)], "CW-Gn-14", show_label=False); sh.dot(4.8, 5.3, "CW")
sh.sym("box", 5.75, 4.15, tag="CTL-Gn", tag_pos=None, w=1.05, h=0.24, ref=True, allow_text_over=True); sh.t(5.75, 4.15, "CTL-Gn (D-310)", size=6, ha="center", va="center", weight="bold", role="tag", in_symbol=True)
sh.line("SIG", [(5.22, 4.15), (4.55, 4.15), (4.55, 4.6), (4.0, 4.6)], arrow=False); sh.t(5.75, 4.0, "sets standby position", size=6, ha="center", va="top", role="ref")
sh.dot(8.3, 5.9, "CW"); sh.line("CW", [(8.3, 5.9), (8.3, 5.71)], "CW-EM-06", label_pos=(8.2, 5.78), ha="right", arrow=False); sh.sym("control_valve", 8.3, 5.6, tag="PDCV-EM-507", tag_pos=None, direction="down")
sh.t(8.75, 5.62, "PDCV-EM-507", size=6, weight="bold", ha="left", va="center", role="tag"); sh.line("CW", [(8.3, 5.49), (8.3, 5.3)], "CW-EM-06", show_label=False); sh.dot(8.3, 5.3, "CW")
# control and safety
sh.sym("box", 3.0, 6.75, tag="SIS-01", tag_pos=None, w=1.1, h=0.34, ref=True, allow_text_over=True); sh.t(3.0, 6.75, "SIS-01 (D-600)", size=6, ha="center", va="center", weight="bold", role="tag", in_symbol=True)
sh.sym("box", 7.3, 6.75, tag="CTL-EM", tag_pos=None, w=1.2, h=0.34, allow_text_over=True); sh.t(7.3, 6.75, "CTL-EM controller", size=6, ha="center", va="center", weight="bold", role="tag", in_symbol=True)
sh.line("SIG", [(4.15, 8.94), (4.15, 9.1), (4.6, 9.1), (4.6, 7.0), (3.3, 7.0), (3.3, 6.92)], arrow=False)
sh.line("SIG", [(2.2, 9.04), (2.2, 9.2), (4.6, 9.2), (4.6, 9.1)], arrow=False)
sh.t(3.3, 6.48, "starts P-EM-01A/B (SF-26)", size=6, ha="right", va="top", role="ref")
sh.line("SIG", [(3.4, 6.58), (3.4, 6.15), (4.0, 6.15), (4.0, 4.36)], arrow=False)
sh.line("SIG", [(8.6, 8.94), (8.6, 9.1), (8.85, 9.1), (8.85, 6.75), (7.9, 6.75)], arrow=False)
sh.line("SIG", [(6.7, 6.75), (6.6, 6.75), (6.6, 7.34)], arrow=False)
sh.t(0.75, 3.62, "CTL-EM runs both pumps at standby flow through the self-acting header bypass PDCV-EM-507 and the module valves at their standby position, and holds the supply", size=6, role="ref")
sh.t(0.75, 3.48, "temperature (TT-EM-503) with the radiator bypass TCV-EM-506, so the loop cannot freeze or stick between uses. SIS-01 alarms on low flow (FS-EM-501) or low tank level", size=6, role="ref")
sh.t(0.75, 3.34, "(LS-EM-504) (SF-27). On SF-26 a module's SIS-01 channel runs both pumps at full duty and removes power from that module's TCV-Gn-321 (fails open, FO); if the habitat loop is lost, every module trips. Pump power: D-210.", size=6, role="ref")
resolved_hold(sh, "Emergency loop fluid (freeze tolerant), temperatures, flow and pump head", "OI-121", "(DR-65): glycol/water inside, HFE-type outside (D-331)")
resolved_hold(sh, "RAD-EM-01 location, orientation, dust protection and panel layout", "OI-121", "(DR-66, E-174): flat, facing up, three banks; Mars panels cleaned")
resolved_hold(sh, "Moon site only: low-latitude midday sink (radiator shading or selective view)", "OI-121", "(E-174): not at the polar site, Sun near the horizon")
R173 = json.load(open("../E368/results_E173_P10.json")); _g = 1 + R173["R3"]["over_basis_pct"] / 100
_B2E = json.load(open("../E485/tables/e062.json"))["partB"]["modules"]; _R3E = json.load(open("../E485/tables/E049.json"))["rules"]["R3"]; _QE = json.load(open("../E368/E173_inputs_P10.json"))["survival_base_kW"]   # E-368: bigger crop plan
rows = [(g, f1(_B2E[g]["resid_shed_kW"])) for g in G] + [("C1 commons allowance (margin)", f2(_R3E["commons_kW"])), ("Spine coils, pumps and fans (E-169, E-173)", f1(R173["R3"]["heat_kW"] - _QE)), ("Sizing load (kW)", f1(R173["R3"]["heat_kW"]))]
y = sh.table(11.0, 10.0, ["Load", "Heat (kW)"], rows, [2.6, 0.9], src_rows=[["E-062", "E-485"]] * 4 + [["E-340"], ["E-169", "E-173"], ["E-064", "E-173", "E-368"]], size=6.2, title="Heat TCS-EM must carry (survival, after load shed; bigger crop plan, E-368)")
y = sh.table(11.0, y - 0.45, ["Item", "Value", "Source"], [("Radiator panel area, one face counted (m2)", f"{f0(R173['R3']['area_m2'][0])} to {f0(R173['R3']['area_m2'][1])}", "E-173"), ("Radiator mass at 14 kg/m2 (t)", f"{f1(R173['R3']['radiator_t'][0])} to {f1(R173['R3']['radiator_t'][1])}", "E-173"),
     ("Added mass, whole loop (t)", f"{f1(S164[0] * _g)} to {f1(S164[1] * _g)}", "E-173"), ("Duty without TCS-HAB", "14 sols or more", "E-064"), ("Room limit in emergency (degC)", "30", "E-064")],
     [2.4, 1.1, 0.8], src_rows=[["E-064", "E-173"]] * 3 + [["E-064"]] * 2, size=6.2, title="Sizing (E-064, grown by E-173)")
yn = notes(sh, 11.0, y - 0.35, [
  ("TCS-EM shares no pump, pipe, exchanger or radiator with the habitat loop TCS-HAB. Its only link to the habitat is power, on two separate paths: P-EM-01A on its own feeder E-EM-01 from essential bus ESB-01 and P-EM-01B on E-EM-02 from ESB-02 (D-210). BKP-HAB must not depend on TCS-HAB for its own cooling (D-100).", ["E-064"]),
  ("Sizing load is the survival heat left after load shed in G1 to G4 (E-062, on the bigger crop plan, E-340, E-368) plus the whole commons load as margin until the commons coolant connection is defined. Both sites are carried (D-001). The area is panel area counting one radiating face, the same basis as the 14 kg/m2 panel mass; a second face that sees cold sky would only add margin. The range is a radiation balance with the panel at about 17 degC and the sky range assumed in E-057, which covers Moon and Mars; NASA's lunar habitat design (48 m2 double sided for 17 kW) is a cross-check only. Duty is 14 sols, the longer of the two day lengths.", ["E-062", "E-057", "E-064"]),
  ("Two pumps in parallel on separate buses, each with its own check valve, so one pump failure does not stop the loop. The radiator, tank and headers are single passive items: TCS-EM is the second heat path, so losing cooling needs both TCS-EM and the habitat loop to fail. Splitting the radiator into isolatable banks is held: " + sh.hold_label("RAD-EM-01 panel banks with isolation valves (damage tolerance)", "OI-121") + ".", []),
  ("Rejected options (E-064): stored ice would need about 149 t for 14 sols; a water evaporator or sublimator would use about 24 t of water and does not work in Mars air near water's triple point; one loop per module adds about 0.4 t with no safety gain for this hazard.", ["E-064"]),
  ("Tray and tank water warming from 24 to 30 degC buys only about 0.5 to 0.7 h with the specified trays (E-064 scaled by E-400), so TCS-EM must start on the SF-26 trip, not by hand.", ["E-064", "E-400"]),
  ("The radiator bypass TCV-EM-506 fails closed (FC): on loss of power or signal the bypass shuts and all loop flow passes through HX-EM-01, so a valve failure cannot bypass the only emergency heat path (E-067, DR-65).", ["E-067", "DR-65"]),
  ("Spine fan coils add about 0.9 kW in survival (E-169); headers run in the spine from the far end (DR-64).", ["E-169", "E-170", "DR-64"])], w=5.6)
save(sh, "D-330_Emergency_heat_sink_PID", holdpos=(11.0, yn - 0.3), holdw=[0.6, 4.4, 0.7], keypos=(0.45, 2.75), keycols=3, keycolw=3.4)
exec(open("d331_section_eu.py").read())

# ---------------- D-340 ----------------
H69 = json.load(open("../E485/tables/e069_heat.json")); X69 = json.load(open("../E485/tables/e069_explore.json")); R69 = H69["results"]; A69 = json.load(open("../E375/P/E069/e069_amend_a1_out.json"))["mars_cons_100h"]   # E-375: current room (DR-88) and bigger crop plan
MC = R69["mars_cons_100h"]["options"]; MN = R69["mars_nom_100h"]["options"]; LC = R69["moon_cons_100h"]["options"]
sh = S("D-340"); resolved_new(sh, _H159, "(E-375): current room and bigger crop plan, see D-340"); head(sh, "Power-free heater drawn as TYPICAL (G1 to G4): burns stored methane in stored oxygen outside the shell and carries the heat in by a pumpless loop (DR-18).")
bnd(sh, 0.6, 3.35, 6.3, 9.55); sh.t(0.7, 9.38, "Outside the pressure shell, at the module end (Mars air or lunar vacuum)", size=6.5, weight="bold", role="ref")
bnd(sh, 7.0, 3.35, 10.6, 9.55); sh.t(7.1, 9.38, "Inside growth module Gn", size=6.5, weight="bold", role="ref")
sh.ax.plot([6.65, 6.65], [3.35, 9.55], color="k", lw=3.0, zorder=3); sh.t(6.65, 3.2, "SHL-Gn shell (D-400)", size=6, ha="center", va="top", role="ref")
# gas trains
for gas, kind, yy, lid in (("OX", "O2", 8.45, "O2-Gn-01"), ("ME", "FG", 6.85, "FG-Gn-01")):
    _yc = yy - 0.03; _yh = yy + 0.31
    sh.sym("box", 1.05, _yc, tag=f"RVT-Gn-{gas}", tag_pos=None, w=0.74, h=0.9, allow_text_over=True); sh.t(0.7, _yc + 0.5, f"RVT-Gn-{gas}", size=6, weight="bold", role="tag")
    for _g, _tx in (("A", 0.86), ("B", 1.22)):
        sh.sym("tank", _tx, _yc - 0.05, tag=f"TK-{gas}-Gn-{_g}", tag_pos=None, w=0.24, h=0.55); sh.t(_tx, _yc - 0.05, _g, size=6, weight="bold", ha="center", va="center", role="ref", in_symbol=True)
        sh.line(kind, [(_tx, _yc + 0.225), (_tx, _yh)], lid, show_label=False, arrow=False)
    sh.t(0.7, _yc - 0.59, f"TK-{gas}-Gn-A", size=6, weight="bold", role="tag"); sh.t(0.7, _yc - 0.72, f"TK-{gas}-Gn-B", size=6, weight="bold", role="tag")
    sh.line(kind, [(0.86, _yh), (1.55, _yh), (1.55, yy), (1.89, yy)], lid, show_label=False, arrow=False)
    _px, _py = (1.45, yy + 0.67) if gas == "OX" else (1.58, yy - 0.62)
    sh.sym("instrument", _px, _py, tag=f"PI-{gas}-Gn", letters="PI", loop=gas, scale=0.8)
    sh.line("PC", [(_px, _py + (-0.15 if gas == "OX" else 0.15)), (_px, _yh if gas == "OX" else yy)], arrow=False)
    sh.sym("valve", 2.0, yy, tag=f"V-{gas}-Gn-1", tag_pos="below")
    sh.line(kind, [(2.11, yy), (2.44, yy)], lid, show_label=False, arrow=False); sh.sym("efv", 2.55, yy, tag=f"EFV-{gas}-Gn", tag_pos="below")
    sh.line(kind, [(2.66, yy), (3.09, yy)], lid, show_label=False, arrow=False); sh.sym("regulator", 3.2, yy, tag=f"PCV-{gas}-Gn", tag_pos="below")
    sh.line(kind, [(3.4, yy), (4.39, yy)], lid, show_label=False, arrow=False); sh.dot(3.75, yy, kind)
    sh.line(kind, [(3.75, yy), (3.75, yy + 0.3)], lid, show_label=False, arrow=False); sh.sym("psv", 3.75, yy + 0.41, tag=f"PSV-{gas}-Gn", tag_pos="left")
    sh.sym("mvv", 4.5, yy, tag=f"MVV-Gn-{gas}", tag_pos="above")
    if gas == "OX": sh.sym("control_valve", 4.05, yy, tag="XV-OX-Gn-2", tag_pos=None); sh.t(4.05, yy - 0.15, "XV-OX-Gn-2", size=6, weight="bold", ha="center", va="top", role="tag")
    sh.line(kind, [(4.61, yy), (4.7, yy)], lid, label_pos=(4.72, yy - 0.3) if gas == "OX" else (4.74, yy - 0.2), arrow=False); sh.sym("box", 4.8, yy, tag=f"FA-{gas}-Gn", tag_pos=None, w=0.2, h=0.14, label="FA"); sh.t(4.98 if gas == "OX" else 5.24, yy - 0.13 if gas == "OX" else yy + 0.15, f"FA-{gas}-Gn", size=6, weight="bold", ha="left", va="center", role="tag")
    sh.line(kind, [(4.9, yy), (4.95, yy)], lid, show_label=False, arrow=False)  # E-120: arrowhead overlapped FA
# power-free gas shutoff reachable from inside (E-071)
sh.line("MC", [(2.0, 6.96), (2.0, 7.1), (1.72, 7.1), (1.72, 7.62)], unlabeled_ok=True, arrow=False); sh.line("MC", [(1.72, 7.78), (1.72, 9.08), (4.89, 9.08)], unlabeled_ok=True, arrow=False); sh.line("MC", [(5.61, 9.08), (7.15, 9.08)], unlabeled_ok=True, arrow=False); sh.line("MC", [(2.0, 8.56), (2.0, 8.7), (1.72, 8.7)], unlabeled_ok=True, arrow=False); sh.dot(1.72, 8.7, "MC"); sh.sym("box", 5.25, 9.08, tag="FL-Gn-354", tag_pos=None, w=0.72, h=0.16, label="FL-Gn-354"); sh.sym("box", 1.72, 7.7, tag="FL-Gn-355", tag_pos=None, w=0.72, h=0.16, label="FL-Gn-355")
sh.sym("box", 7.45, 9.08, tag="HS-Gn-353", tag_pos=None, w=0.6, h=0.2, label="HS-Gn-353"); sh.t(7.8, 9.08, "pull: gas off", size=6, ha="left", va="center", role="ref")
# combustion box
sh.sym("box", 5.5, 7.65, tag="CMB-Gn", tag_pos=None, w=1.1, h=2.4, allow_text_over=True); sh.t(5.5, 8.68, "CMB-Gn", size=6.5, weight="bold", ha="center", role="tag", in_symbol=True); sh.t(5.5, 8.54, "sealed box", size=6, ha="center", role="ref", in_symbol=True)
sh.sym("burner", 5.68, 7.45, tag="BNR-Gn", tag_pos=None, allow_text_over=True); sh.t(5.68, 7.18, "BNR-Gn", size=6, weight="bold", ha="center", va="top", role="tag", in_symbol=True)
sh.sym("burner", 5.18, 7.3, tag="PLT-Gn", tag_pos=None, scale=0.6, allow_text_over=True); sh.t(5.18, 7.15, "PLT-Gn", size=6, weight="bold", ha="center", va="top", role="tag", in_symbol=True)
sh.line("FG", [(4.5, 6.74), (4.5, 6.55), (5.18, 6.55), (5.18, 6.98)], "FG-Gn-02", label_pos=(4.93, 6.3), ha="center")
sh.line("O2", [(4.5, 8.34), (4.5, 7.75), (5.18, 7.75), (5.18, 7.45)], "O2-Gn-02", label_pos=(4.73, 7.78), ha="center")
sh.sym("box", 5.5, 8.1, tag="HX-HL-Gn", tag_pos=None, w=0.85, h=0.3, allow_text_over=True); sh.t(5.5, 8.1, "HX-HL-Gn", size=6, weight="bold", ha="center", va="center", role="tag", in_symbol=True)
sh.sym("box", 5.62, 6.72, tag="IGN-Gn", tag_pos=None, w=0.5, h=0.24, allow_text_over=True); sh.t(5.62, 6.72, "IGN-Gn", size=6, weight="bold", ha="center", va="center", role="tag", in_symbol=True)
# flue
sh.line("OG", [(5.75, 8.85), (5.75, 9.2), (6.2, 9.2)], "OG-Gn-05", label_pos=(5.82, 8.9), ha="left"); sh.t(6.2, 9.26, "flue to outside", size=6, ha="right", va="bottom", role="ref")
# thermopile and thermostat circuit
# Rev Z (E-078): metered power-free pilot start, explosion vent, separated relief outlets
sh.line("FG", [(4.0, 6.85), (4.0, 6.35)], "FG-Gn-03", label_pos=(4.05, 6.62), ha="left", arrow=False); sh.sym("tank", 4.0, 6.2, tag="TK-PL-Gn", tag_pos=None, w=0.2, h=0.3); sh.t(3.88, 6.2, "TK-PL-Gn", size=6, weight="bold", ha="right", va="center", role="tag")
sh.line("FG", [(4.0, 6.05), (4.0, 6.0), (4.29, 6.0)], "FG-Gn-03", show_label=False, arrow=False); sh.sym("valve", 4.4, 6.0, tag="XV-PL-Gn", tag_pos=None); sh.t(4.4, 5.85, "XV-PL-Gn", size=6, weight="bold", ha="center", va="top", role="tag")
sh.line("FG", [(4.51, 6.0), (4.7, 6.0), (4.7, 6.55)], "FG-Gn-03", show_label=False, arrow=False)
sh.sym("box", 5.25, 8.92, tag="EV-Gn-01", tag_pos=None, w=0.55, h=0.14, label="EV-Gn-01")
sh.line("O2", [(3.75, 8.98), (3.75, 9.25), (3.56, 9.25)], "O2-Gn-03", label_pos=(3.82, 9.15), ha="left", arrow=False); sh.sym("box", 3.25, 9.25, tag="VO-OX-Gn", tag_pos=None, w=0.6, h=0.14, label="VO-OX-Gn")
sh.line("FG", [(3.75, 7.38), (3.75, 7.62), (3.56, 7.62)], "FG-Gn-04", label_pos=(3.82, 7.48), ha="left", arrow=False); sh.sym("box", 3.25, 7.62, tag="VO-ME-Gn", tag_pos=None, w=0.6, h=0.14, label="VO-ME-Gn")
sh.line("O2", [(4.28, 8.45), (4.28, 8.16)], "O2-Gn-02", show_label=False, arrow=False); sh.sym("valve", 4.28, 8.05, tag="XV-PL-OX-Gn", tag_pos=None, direction="down"); sh.line("O2", [(4.28, 7.94), (4.5, 7.94)], "O2-Gn-02", show_label=False, arrow=False); sh.t(4.13, 8.0, "XV-PL-OX-Gn", size=6, weight="bold", ha="right", va="center", role="tag")
sh.line("PC", [(4.05, 6.85), (4.05, 8.34)], arrow=False); sh.t(4.1, 7.75, "loaded by", size=6, role="ref"); sh.t(4.1, 7.62, "methane", size=6, role="ref")
sh.sym("instrument", 5.7, 6.12, tag="TSH-Gn-146", letters="TSH", loop="146"); sh.line("PC", [(5.7, 6.31), (5.7, 6.45)], arrow=False); sh.line("SIG", [(5.7, 5.93), (5.7, 5.25)], arrow=False)
sh.sym("instrument", 5.0, 5.75, tag="TE-Gn-351", letters="TE", loop="351"); sh.line("PC", [(5.19, 5.75), (5.35, 5.75), (5.35, 6.45)], arrow=False)
sh.sym("instrument", 8.0, 5.75, tag="TSL-Gn-350", letters="TSL", loop="350"); sh.line("PC", [(8.0, 5.94), (8.0, 6.95)], arrow=False)
sh.line("SIG", [(7.81, 5.75), (6.1, 5.75), (6.1, 5.3), (4.2, 5.3), (4.2, 8.73), (4.38, 8.73)], arrow=False)
sh.line("SIG", [(4.2, 7.13), (4.38, 7.13)], arrow=False); sh.line("SIG", [(4.81, 5.75), (4.2, 5.75)], arrow=False)
sh.t(4.15, 5.15, "millivolt circuit (no external power)", size=6, ha="left", va="top", role="ref")
# heating loop by thermosiphon
sh.line("HW", [(5.93, 8.15), (8.0, 8.15), (8.0, 8.45), (8.3, 8.45)], "HW-Gn-01", label_pos=(7.3, 8.18))
sh.sym("heater", 8.9, 8.45, tag="RP-Gn", tag_pos="above", w=1.1, h=0.36)
sh.line("HW", [(9.45, 8.45), (10.0, 8.45), (10.0, 4.6), (6.0, 4.6), (6.0, 7.9), (5.93, 7.9)], "HW-Gn-02", label_pos=(8.3, 4.63))
sh.dot(10.0, 8.45, "HW"); sh.line("HW", [(10.0, 8.45), (10.0, 8.8)], "HW-Gn-03", label_pos=(10.06, 8.62), ha="left", arrow=False)
sh.sym("tank", 10.0, 9.05, tag="TK-HL-Gn", tag_pos="left", w=0.32, h=0.38)
sh.sym("tray", 8.9, 7.05, tag=None, tag_pos=None, w=1.4); sh.t(8.9, 6.82, "crop trays (D-300)", size=6, ha="center", va="top", role="ref")
sh.sym("instrument", 8.5, 7.75, tag="AT-Gn-148", letters="AT", loop="148"); sh.t(8.5, 7.48, "CO, own battery", size=6, ha="center", va="top", role="ref")
sh.sym("instrument", 7.55, 7.75, tag="AT-Gn-352", letters="AT", loop="352"); sh.t(7.55, 7.48, "CO and CH4", size=6, ha="center", va="top", role="ref"); sh.t(7.55, 7.34, "alarm ANN-01", size=6, ha="center", va="top", role="ref")
sh.t(7.15, 4.32, "RP-Gn: two panels behind the wall racks; thermosiphon, no pump (D-430).", size=6, role="ref")
sh.hold(7.15, 4.0, "Thermosiphon head, flow and glycol mix (Moon and Mars gravity)", "OI-144")
sh.hold(5.5, 7.8, "Eductor flue recirculation ratio (flame temperature) and burner qualification", "OI-144", ha="center")
sh.hold(8.3, 5.75, "Thermostat set point (TSL-Gn-350)", "OI-103")
rows = [("Crop floor held (degC)", "10; warm crops 15"), ("Window with no power (h)", "100"),
        ("Mars: heat to hold 10 degC per module, 75 mm aerogel (kW)", f1(H511["kW_a_room"])),
        ("Mars: burner box, as drawn for 50 mm (kW)", f1(MC["combustion"]["best"]["P_hold_kW_max_module"])),
        ("Mars: gas for 4 modules, conservative (t)", f1(H511["gas_t"])),
        ("Mars: added mass with composite tanks, 4 modules (t)", "{} to {}".format(*(f1(v) for v in H511["composite_t"]))),
        ("Moon: heat to hold 10 degC per module (kW)", f1(LC["combustion"]["best"]["P_hold_kW_max_module"])),
        ("Moon: added mass, 4 modules, conservative (t)", f2(LC["combustion"]["best"]["added_kg"] / 1e3))]
y = sh.table(11.0, 10.26, ["Item", "Value"], rows, [4.1, 1.2], src_rows=[["E-069", "E-485"]] * 2 + [["E-511"]] * 4 + [["E-069", "E-485"]] * 2, size=6.2, title="Sizing (E-069 tank masses; Mars at 75 mm, E-511; Moon, E-375)")
yn = notes(sh, 11.0, y - 0.24, [
  ("Heat comes from methane burned in stored oxygen; nothing needs external power. The pilot burner PLT-Gn is fed through the pilot outlets of the millivolt valves (O2-Gn-02, FG-Gn-02) and lit by IGN-Gn, a spark igniter with its own sealed primary lithium cell triggered by the thermostat contact, with a manual piezo button as backup; both are proved at the monthly test (E-071). The thermopile in the pilot flame (TE-Gn-351) holds MVV-Gn-ME and MVV-Gn-OX open; the self-acting thermostat TSL-Gn-350 in the tray zone switches the main burner (SF-32). If the pilot goes out the thermopile output falls and both valves close, main and pilot (SF-33).", ["E-069"]),
  ("Combustion stays outside the pressure shell in the sealed box CMB-Gn, venting to outside through OG-Gn-05. Only the closed glycol loop HW-Gn-01 and HW-Gn-02 enters the module, so no flame, oxygen or combustion gas enters the cabin.", []),
  ("Each gas bank (TK-OX-Gn, TK-ME-Gn) has a shutoff valve, an excess-flow valve that shuts on a line break, a self-acting regulator and a relief valve venting outside. The shutoff valves V-OX-Gn-1 and V-ME-Gn-1 are spring-closing and held open by a pull cable that passes the shell through a sealed feedthrough: pulling handle HS-Gn-353 inside the module shuts both with no power (SF-34); fusible links FL-Gn-354 (burner box) and FL-Gn-355 (banks) in the cable melt in a fire and shut both the same way. Each bank is split into groups A and B. The oxygen bank stands in revetment RVT-Gn-OX and the methane bank in revetment RVT-Gn-ME, apart. The revetments are open-topped regolith walls: they stop fragments sideways and leaked gas disperses upward. Gauges PI-OX-Gn and PI-ME-Gn are read and logged once a sol (DR-150); the pressure-decay check is monthly (D-611). A gas-driven eductor in CMB-Gn recirculates flue gas to hold flame temperature in pure O2.", ["E-071"]),
  ("The electric heaters HTR-Gn (D-310) stay the normal path. The burner fires only when the room falls below the thermostat set point, so the gas is used only when power is lost.", []),
  ("Mars (DR-19): banks sized for the full 100 h with gas from Earth in composite tanks, about " + "{} to {}".format(*(f1(v) for v in H511["composite_t"])) + " t for four modules behind 75 mm of aerogel, with the leak limit of 8 W/K a room counted (E-511); the tanks can be refilled later with Mars-made gas. Methane and oxygen was the lightest power-free option; wax heat store (PCM) about " + f0(MC["pcm"]["best"]["added_kg"] / 1e3) + " t; batteries about " + f0(MC["battery"]["best"]["added_kg"] / 1e3) + " t; radioisotope units (GPHS) need about " + f0(MC["gphs"]["best"]["puo2_kg"]) + " kg of PuO2, 40 times the limit. These four comparisons are for 50 mm (E-375).", ["E-069", "DR-19"]),
  ("Moon: methane and oxygen meet the limit with margin; both gases are carried from Earth.", ["E-069"]),
  ("Inside the room (E-569, D-430): two panels, each 11.0 x 0.72 m on Mars, a quarter of that on the Moon; 74 L of 50% glycol. By a sum it runs by weight alone; HOLD 56 stays. CMB-Gn is at the shell, or it would freeze.", ["E-569"]),
  ("Rev Y (E-077): XV-OX-Gn-2 is held open by methane pressure and shuts the oxygen if methane pressure falls, so the box cannot burn oxygen-rich; TSH-Gn-146 on the box wall opens the millivolt circuit and closes both MVVs on over-temperature; HX-HL-Gn is double-walled with a leak tell-tale and the glycol loop sits at cabin pressure, above the box, so a crack leaks glycol out, not flue gas in; AT-Gn-148 is a CO alarm on its own battery. AT-Gn-352 has two heads: CO 1.50 m up at the right side of the cooler HX-Gn, methane at the ceiling, 4.56 m; AT-Gn-148 hangs at the left side of the cooler, 1.50 m up (E-568, D-426).", ["E-077", "E-568"]),
  ("Rev Z (E-078): on the thermostat call the self-acting valve XV-PL-Gn releases the metered pilot charge in TK-PL-Gn (refilled through FG-Gn-03 only while the pilot burns); IGN-Gn sparks; XV-PL-OX-Gn on the same actuator admits the pilot oxygen; the trial starts only after the thermostat has called for 1 min, so the box is vented first; if the thermopile does not prove flame before the charge is spent, no more gas flows until a manual reset. FA-OX-Gn and FA-ME-Gn (fixed ratio orifice, check valve and flame arrestor) sit in each burner inlet. The box stays open to the flue, so it is purged before ignition; explosion vent EV-Gn-01 faces away from the shell. Relief outlets VO-OX-Gn and VO-ME-Gn sit on opposite sides of the bank area, pointing up, at least 3 m apart and from the flue (planning).", ["E-078"]),
  ("Rev FO (DR-148, E-418): each gas switches automatically from bank A to bank B with a reserve-in-use signal, and the bank gauges are read inside the room.", ["E-418"])], w=5.6, size=6.1)
save(sh, "D-340_Power_free_heater_PID", holdpos=(0.45, 1.75), holdw=[0.6, 4.4, 0.7], keypos=(0.45, 2.75), keycols=3, keycolw=3.4)

# ---------------- D-400 ----------------
import math
from matplotlib.patches import Polygon as _Poly, Circle as _Circ
GR, CM, SPN = SZ["growth"], SZ["commons"], SZ["spine"]; PITCH = SZ["bay_pitch"]
_F68z = json.load(open("../E376/G/E068/e068_freeze_out.json"))["sites"]   # E-376: freeze hold on the current room
_F68b = json.load(open("../E400/sb/E068/freeze_best.json"))["sites"]; _F68l = json.load(open("../E400/sb/E068/freeze_low.json"))["sites"]   # E-400: specified trays
_R401 = R486["rooms"]; _h401m = [x for g in ("G1", "G2", "G3", "G4") for x in P490[g]["moon_h"]]; _h401a = [x for g in ("G1", "G2", "G3", "G4") for x in P490[g]["mars_h"]]; _w486 = " / ".join(f"{v['added_L'] / 1000:.1f}" for v in _R401.values())   # E-486: TK-TM-Gn by room
sh = S("D-400"); sh.scale = "As noted"; head(sh, "Plan of the food system as pressure vessels (to scale, 1 in = 8 m on the plan) and section through a typical growth module (1 in = 2.5 m). Dimensions in m.")
K = 1 / 8.0; X0, Y0 = 1.9, 6.15  # plan origin (spine axis, spine start)
def vessel(cx, y_near, L, D, hd, up=True, label=None):
    sgn = 1 if up else -1; w = D * K / 2; pts = []
    ya = y_near; yb = y_near + sgn * L * K
    for i in range(0, 21): a = math.pi * i / 20; pts.append((cx + w * math.cos(a), ya - sgn * hd * K * math.sin(a)) if False else None)
    pts = [(cx - w, ya), (cx - w, yb)] + [(cx - w * math.cos(math.pi * i / 20), yb + sgn * hd * K * math.sin(math.pi * i / 20)) for i in range(1, 20)] + [(cx + w, yb), (cx + w, ya)] + [(cx + w * math.cos(math.pi * i / 20), ya - sgn * hd * K * math.sin(math.pi * i / 20)) for i in range(1, 20)]
    sh.ax.add_patch(_Poly(pts, closed=True, fc="#f4f6f7", ec="k", lw=1.4, zorder=3))
rs = SPN["D"] * K / 2; Lsp = SPN["len"] * K
sh.ax.add_patch(Rectangle((X0, Y0 - rs), Lsp, 2 * rs, fc="#eaf2f8", ec="k", lw=1.4, zorder=3))
sh.t(X0 + 0.3, Y0, "SP spine", size=6.5, ha="left", va="center", weight="bold", role="tag", in_symbol=True)
sh.ax.add_patch(Rectangle((X0 + Lsp + 0.07, Y0 - 1.36 * K), 2.64 * K, 2.72 * K, fc="#eaf2f8", ec="k", lw=1.2, zorder=3)); sh.ax.add_patch(Rectangle((X0 + Lsp + 0.07 + 2.64 * K, Y0 - .9 * K), 1.8 * K, 1.8 * K, fc="white", ec="k", lw=.8, zorder=3)); sh.ax.add_patch(Rectangle((X0 + Lsp + 0.07 + 4.44 * K, Y0 - .5 * K), 3.95 * K, 1.0 * K, fc="white", ec="k", lw=.7, zorder=3)); sh.ax.add_patch(Rectangle((X0 + Lsp + 0.07 + .55 * K, Y0 + 1.36 * K), 1.4 * K, 1.5 * K, fc="none", ec="k", lw=.9, ls="--", zorder=3)); sh.t(X0 + Lsp + 0.12, Y0 - 0.3, "SL-SP-01 surface lock, stair (D-419)", size=6, role="ref", src=["E-548"]); sh.t(X0 + Lsp + 0.12, Y0 - 0.43, "SHL-SC, second connector (dashed)", size=6, role="ref"); sh.t(X0 + Lsp + 0.12, Y0 - 0.56, "to habitat, about 48 m, no route (" + sh.hold_label("Second connector route, length and structure", "OI-102") + ")", size=6, role="ref")   # E-338 (OI-435); sh.t(X0 + Lsp + 0.12, Y0 - 0.56, "(route not to scale)", size=6, role="ref")
sh.sym("hatch", X0 + Lsp + 0.06, Y0, tag="HT-SP-04", tag_pos=None, scale=0.45); sh.t(X0 + Lsp + 0.45, Y0 + 0.25, "HT-SP-04, HT-SL-01", size=6, weight="bold", ha="left", role="tag")
sh.ax.add_patch(Rectangle((0.7, Y0 - rs * 0.6), X0 - 0.7, 1.2 * rs, fc="white", ec="k", lw=1.0, ls="--", zorder=3)); sh.t(0.75, Y0 - 0.38, "connector to habitat", size=6, role="ref"); sh.hold(0.75, Y0 - 0.66, "First habitat connector: length, route, structure and interface", "OI-278"); sh.t(0.75, Y0 - 0.51, "(about 20 m, not to scale)", size=6, role="ref")
PL = {"C1": (0, True, CM), "G2": (1, True, GR), "G4": (2, True, GR), "G1": (0, False, GR), "G3": (1, False, GR)}
for mname, (b, up, V) in PL.items():
    cx = X0 + (b + 0.5) * PITCH * K; yn0 = Y0 + (rs if up else -rs) + (0.1 if up else -0.1) + ((V["head_depth"] * K) if up else -(V["head_depth"] * K))
    vessel(cx, yn0, V["cyl_len"], V["D"], V["head_depth"], up)
    sh.t(cx, yn0 + (1 if up else -1) * V["cyl_len"] * K / 2, mname, size=9, ha="center", va="center", weight="bold", role="tag")
    hy = Y0 + (rs + 0.05 if up else -rs - 0.05)
    sh.sym("hatch", cx, hy, tag=f"HT-{mname}-01", tag_pos=None, h=0.14, w=0.5, ref=False) if False else sh.sym("hatch", cx, hy + (0.06 if up else -0.06), tag=f"HT-{mname}-01", tag_pos=None, scale=0.45)
    sh.t(cx, Y0 + (0.5 if up else -0.5), f"HT-{mname}-01", size=6, weight="bold", role="tag", ha="center", va="center")
sh.t(X0 + 2.5 * PITCH * K, Y0 - rs - 1.4, "open bay (expansion)", size=6, ha="center", role="ref")
_lcx = X0 + 0.5 * PITCH * K; _lyn = Y0 + rs + 0.1 + CM["head_depth"] * K; _lap = _lyn + CM["cyl_len"] * K + CM["head_depth"] * K
# DR-38 (Rev AM): Lookout in its own small room LK-C1-01 behind pressure hatch HT-LK-01, closed when empty
_lkw = 2.4 * K; _lkh = 3.0 * K; _lk0 = _lap - 0.02
sh.ax.add_patch(Rectangle((_lcx - _lkw / 2, _lk0), _lkw, _lkh, fc="#eaf2f8", ec="k", lw=1.1, zorder=5))
sh.sym("hatch", _lcx, _lk0 + 0.03, tag="HT-LK-01", tag_pos=None, scale=0.25); sh.t(_lcx - _lkw / 2 - 0.05, _lk0 + 0.04, "HT-LK-01", size=6, weight="bold", ha="right", va="center", role="tag")
sh.t(_lcx - _lkw / 2 - 0.05, _lk0 + _lkh - 0.06, "LK-C1-01 Lookout room (DR-38)", size=6, ha="right", va="center", role="ref")
_lap = _lk0 + _lkh
sh.ax.add_patch(_Poly([(_lcx + 0.075 * math.cos(math.pi * i / 3), _lap - 0.11 + 0.075 * math.sin(math.pi * i / 3)) for i in range(6)], closed=True, fc="#d6eaf8", ec="k", lw=0.9, zorder=6))
sh.t(_lcx, _lap + 0.1, "WIN-C1-01", size=6, weight="bold", ha="center", va="bottom", role="tag"); sh.t(_lcx, _lap + 0.24, "Lookout (DR-27)", size=6, ha="center", va="bottom", role="ref")
_LK_ITEM = "Lookout window panes, shutters and cover cut"; _LK_N = 76  # numbered last so existing HOLD numbers do not shift (E-086)
sh.holds[_LK_ITEM] = (_LK_N, "OI-187"); sh.m["hold_refs"].append(f"HOLD {_LK_N}")
sh.t(_lcx - 0.85, _lap + 0.29, f"HOLD {_LK_N}", size=6, role="hold", ha="center", va="center", weight="bold", color="#922b21", bbox=dict(boxstyle="round,pad=0.15", fc="#fdedec", ec="#922b21", lw=0.7))
for _xo, (_ma, _mb) in (("XO-01", ("C1", "G2")), ("XO-02", ("G2", "G4")), ("XO-03", ("G1", "G3"))):
    _ba, _ua, _Va = PL[_ma]; _bb, _ub, _Vb = PL[_mb]; _xa = X0 + (_ba + 0.5) * PITCH * K + _Va["D"] * K / 2; _xb = X0 + (_bb + 0.5) * PITCH * K - _Vb["D"] * K / 2
    _yy = Y0 + (1 if _ua else -1) * (rs + 0.1 + _Vb["head_depth"] * K + (_Vb["cyl_len"] / 2 + {"XO-01": 5.0, "XO-02": 6.0, "XO-03": 6.0}[_xo]) * K)   # E-481
    sh.sym("box", (_xa + _xb) / 2, _yy, tag=_xo, tag_pos=None, w=_xb - _xa + 0.04, h=0.15)
    sh.t(_xa - 0.06, _yy, _xo, size=6, weight="bold", ha="right", va="center", role="tag")
for kseg in (1, 2): sh.sym("hatch", X0 + kseg * PITCH * K, Y0, tag=f"HT-SP-0{kseg + 1}", tag_pos=None, scale=0.45); sh.t(X0 + kseg * PITCH * K + 0.07, Y0, f"HT-SP-0{kseg + 1}", size=6, weight="bold", ha="left", va="center", role="tag")
# section cut marker through G2 (typical)
_cx2 = X0 + 1.5 * PITCH * K; _yc = Y0 + rs + 0.1 + GR["head_depth"] * K + GR["cyl_len"] * K * 0.3; _w2 = GR["D"] * K / 2
sh.ax.plot([_cx2 - _w2 - 0.12, _cx2 + _w2 + 0.12], [_yc, _yc], color="k", lw=0.9, ls="-.", zorder=7)
for _sx in (-1, 1):
    sh.ax.annotate("", xy=(_cx2 + _sx * (_w2 + 0.12), _yc - 0.16), xytext=(_cx2 + _sx * (_w2 + 0.12), _yc), arrowprops=dict(arrowstyle="-|>", color="k", lw=0.9), zorder=7)
    sh.t(_cx2 + _sx * (_w2 + 0.2), _yc + 0.03, "A", size=7, weight="bold", ha="center", va="bottom", role="ref")
sh.sym("hatch", X0 - 0.06, Y0, tag="HT-SP-01", tag_pos=None, scale=0.45); sh.t(X0 - 0.15, Y0 + 0.25, "HT-SP-01", size=6, weight="bold", ha="right", role="tag")
def dim(x0, y0, x1, y1, txt, src=("E-113",), off=(0, 0.07), rot=0, ha="center"):
    sh.ax.annotate("", xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle="<|-|>,head_length=0.35,head_width=0.12", color="#333333", lw=0.7), zorder=7)
    sh.t((x0 + x1) / 2 + off[0], (y0 + y1) / 2 + off[1], txt, size=6, src=list(src), role="label", ha=ha, rotation=rot, va="bottom" if not rot else "center")
dim(X0, Y0 - 3.25, X0 + Lsp, Y0 - 3.25, f"spine {f1(SPN['len'])} m (3 bays of {f2(PITCH)} m)", off=(0, -0.2))
cxa = X0 + 0.5 * PITCH * K; cxb = X0 + 1.5 * PITCH * K
dim(cxa, Y0 + 3.05, cxb, Y0 + 3.05, f"bay {f2(PITCH)} m", off=(0, 0.04))
g4x = X0 + 2.5 * PITCH * K; yb4 = Y0 + rs + 0.1 + GR["head_depth"] * K
dim(g4x + GR["D"] * K / 2 + 0.15, yb4 - GR["head_depth"] * K, g4x + GR["D"] * K / 2 + 0.15, yb4 + (GR["cyl_len"] + GR["head_depth"]) * K, f"overall {f2(GR['overall_len'])} m", rot=90, off=(0.12, 0), ha="left") if False else None
sh.t(g4x + GR["D"] * K / 2 + 0.12, yb4 + GR["cyl_len"] * K / 2, f"cylinder {f2(GR['cyl_len'])} m", size=6, src=["E-049"], role="label", rotation=90, va="center")
sh.t(g4x + GR["D"] * K / 2 + 0.3, yb4 + GR["cyl_len"] * K / 2, f"overall {f2(GR['overall_len'])} m", size=6, src=["E-113"], role="label", rotation=90, va="center")
sh.t(0.7, 2.55, "Plan: vessels are drawn to scale; module axes are perpendicular to the spine; one hatch per module at the spine end; crossovers XO-01 to XO-03 join neighbouring modules.", size=6, role="ref")
# section
CX, CY = 8.6, 6.3; KS = 0.4
sh.sym("shell", CX, CY, tag="SHL-Gn", tag_pos=None, w=GR["D"] * KS, allow_text_over=True); sh.t(CX + 1.3, CY + 1.55, "SHL-Gn", size=6.5, weight="bold", role="tag")
sh.t(CX, CY + GR["R"] * KS + 0.55, "Section A: typical growth module Gn", size=7.5, weight="bold", ha="center", role="ref")
sh.ax.plot([CX - 1.0, CX - 1.0 + 2 * KS], [CY - GR["R"] * KS - 0.75, CY - GR["R"] * KS - 0.75], color="k", lw=1.5); sh.t(CX - 1.0 + 2 * KS + 0.08, CY - GR["R"] * KS - 0.78, "section scale bar: 2 m", size=6, src=["E-113"], role="label")
fy = CY - 1.275 * KS; cy_top = CY + 1.275 * KS; hw = GR["floor_width"] / 2 * KS
from matplotlib.patches import Circle as _Circ; sh.ax.add_patch(_Circ((CX, CY), GR["room_circle_D"] / 2 * KS, fill=False, ec="#7f8c8d", lw=0.6, ls="--", zorder=4))  # DR-41 room circle inside the wall band
sh.ax.plot([CX - hw, CX + hw], [fy, fy], color="k", lw=1.6, zorder=6); sh.ax.plot([CX - hw, CX + hw], [cy_top, cy_top], color="#7f8c8d", lw=0.8, ls="--", zorder=6)
# E-115 / DR-42: three EDEN-type cells across the room: rack 0.575, corridor 1.0, rack 0.575 (x3), centred
_RKE = ((-3.33, -2.71), (-1.71, -1.105), (-1.105, -0.50), (0.50, 1.105), (1.105, 1.71), (2.71, 3.33)); _RK = [(a + b) / 2 for a, b in _RKE]; _RW = [b - a for a, b in _RKE]   # E-519: posts only at the back, on 1.105 (shared) and 3.30
for _i, _xc in enumerate(_RK):
    x0 = CX + _xc * KS
    sh.sym("box", x0, fy + 1.125 * KS, tag="RK-Gn" if _i == 0 else None, tag_pos=None, w=_RW[_i] * KS, h=2.25 * KS, allow_text_over=True)
    sh.ax.plot([x0 - _RW[_i] / 2 * KS, x0 + _RW[_i] / 2 * KS], [fy + 1.125 * KS, fy + 1.125 * KS], color="#1e8449", lw=1.2, zorder=6)
sh.t(CX + _RK[0] * KS, fy - 0.14, "RK-Gn", size=6, weight="bold", ha="center", va="top", role="tag")
# DR-46 / E-128: upper tier over the four central rows, 2.70 to 4.47 m above the floor, one tall-crop level
_TB, _TT = SZ["tier"]["base_m"], SZ["tier"]["top_m"]
for _i, _xc in enumerate(_RK[1:5]):
    x0 = CX + _xc * KS
    sh.sym("box", x0, fy + (_TB + _TT) / 2 * KS, tag="RKU-Gn" if _i == 0 else None, tag_pos=None, w=0.605 * KS, h=(_TT - _TB) * KS, allow_text_over=True)
    sh.ax.plot([x0 - 0.3025 * KS, x0 + 0.3025 * KS], [fy + (_TB + 0.6) * KS] * 2, color="#1e8449", lw=1.2, zorder=6)
sh.t(CX - 2.25 * KS, fy + 3.55 * KS, "RKU-Gn", size=6, weight="bold", ha="center", va="center", role="tag")
sh.t(CX - 2.25 * KS, fy + 3.25 * KS, "upper tier", size=6, ha="center", va="center", role="label")
sh.t(CX + 0.86, fy + 0.12, "aisle", size=6, ha="center", role="ref")
sh.t(CX + 0.1, fy - 0.3, "underfloor: tanks TK-NS-Gn,", size=6, role="ref"); sh.t(CX + 0.1, fy - 0.43, "TK-CD-Gn, pumps; TK-WM", size=6, role="ref"); sh.t(CX + 0.1, fy - 0.56, "in G1 and G4 (D-621)", size=6, role="ref")
for _k in range(4): sh.ax.add_patch(Rectangle((CX - 1.04 + _k * 0.21, fy - 0.40), 0.19, 0.016, fc="#aed6f1", ec="#1f4e79", lw=0.5, zorder=6))   # E-476: water panels 0.5 m wide, schematic
sh.t(CX - 0.62, fy - 0.53, "TK-TM-Gn", size=6, ha="center", weight="bold", role="tag"); sh.t(CX - 0.62, fy - 0.65, "water panels", size=6, ha="center", role="ref", src=["E-423"])
pass  # E-128: overhead note moved to note 1; the upper tier now fills this space  # E-125: clear of the liner dimension
dim(CX - GR["R"] * KS, CY - GR["R"] * KS - 0.22, CX + GR["R"] * KS, CY - GR["R"] * KS - 0.22, f"outside diameter {f2(GR['D'])} m", off=(0, -0.2))
dim(CX - hw, fy + 0.0, CX + hw, fy + 0.0, "", src=()) if False else None
sh.t(CX + 0.9, fy - 0.15, f"floor {f2(GR['floor_width'])} m wide", size=6, src=["E-113"], role="label", ha="center")
dim(CX - 0.86, fy, CX - 0.86, cy_top, f"{f2(2.55)} m clear", off=(0.06, 0), rot=90, ha="left")
dim(CX, fy, CX, CY + GR["R_in"] * KS, f"{f2(GR['crown_above_floor'])} m to skin", off=(-0.06, 0.45), rot=90, ha="right")  # E-125
dim(CX + 0.19, fy, CX + 0.19, CY + GR["room_circle_D"] / 2 * KS, f"{f2(GR['room_circle_D'] / 2 + GR['floor_below_axis'])} m to liner", src=("E-124",), off=(-0.02, 0.45), rot=90, ha="right")  # E-125
dim(CX, CY - GR["R"] * KS, CX, fy, f"{f2(GR['underfloor_depth'])} m", off=(-0.06, 0), rot=90, ha="right")

# Rev X (E-076): two relief valves on the shell crown, hatch equalization detail, gas banks beyond the vessel end
for _px, _tg, _ha in ((CX - 0.35, "PSV-Gn-02", "right"), (CX + 0.35, "PSV-Gn-03", "left")):
    _ys = CY + math.sqrt((GR["R"] * KS) ** 2 - 0.35 ** 2)
    sh.line("PC", [(_px, _ys), (_px, _ys + 0.12)], arrow=False); sh.sym("psv", _px, _ys + 0.23, tag=_tg, tag_pos=None); sh.t(_px + (-0.14 if _ha == "right" else 0.14), _ys + 0.23, _tg, size=6, weight="bold", ha=_ha, va="center", role="tag")
sh.sym("box", 5.6, 3.85, tag="DT-HT-Gn", tag_pos=None, w=2.0, h=1.0, allow_text_over=True, ref=True); sh.t(4.65, 4.24, "HT-Gn-01 (typical)", size=6, weight="bold", role="ref", in_symbol=True)
sh.ax.plot([5.9, 5.9], [3.42, 3.85], color="k", lw=3.0, zorder=6)
sh.t(4.68, 3.5, "module side", size=6, role="ref", in_symbol=True); sh.t(5.99, 3.5, "spine (door)", size=6, ha="left", role="ref", in_symbol=True)
sh.line("A", [(5.25, 3.66), (5.49, 3.66)], "A-Gn-09", show_label=False, arrow=False); sh.sym("valve", 5.6, 3.66, tag="MPEV-Gn-01", tag_pos=None); sh.t(5.56, 3.8, "MPEV-Gn-01", size=6, weight="bold", ha="center", role="tag", in_symbol=True)
sh.line("A", [(5.71, 3.66), (6.5, 3.66)], "A-Gn-09", label_pos=(6.25, 3.69), arrow=False)
resolved_new(sh, "Hatch clear openings: modules, spine segments, far end and crossovers", "(DR-196, E-480, E-481): 1.02 x 2.032 m; crossovers 0.76 x 1.22 m, D-404"); sh.t(4.65, 4.42, "Detail: D-404", size=6.5, weight="bold", role="ref", src=["E-480"]); sh.sym("instrument", 5.9, 4.07, tag="PDT-Gn-138", letters="PDT", loop="138"); sh.sym("box", 4.98, 3.98, tag="SBA-Gn-01", tag_pos=None, w=0.6, h=0.16, label="SBA-Gn-01")
sh.line("PC", [(5.71, 4.07), (5.42, 4.07), (5.42, 3.9)], arrow=False); sh.line("PC", [(6.09, 4.07), (6.38, 4.07), (6.38, 3.9)], arrow=False)
_gx = X0 + 1.5 * PITCH * K
for _dx, _tg, _ha in ((-0.45, "RVT-G3-OX", "right"), (0.45, "RVT-G3-ME", "left")):
    sh.sym("box", _gx + _dx, 3.12, tag=_tg, tag_pos=None, w=0.22, h=0.12); sh.t(_gx + _dx + (-0.16 if _ha == "right" else 0.16), 3.12, _tg, size=6, weight="bold", ha=_ha, va="center", role="tag")
sh.t(4.92, 3.12, "gas banks apart, at least 10 m from any shell (not to scale)", size=6, va="center", role="ref", src=["E-079"])
resolved_hold(sh, "Shell material (metallic or inflatable) and wall thickness", "OI-102", "(DR-40); shell set, see D-400"); sh.t(CX - 1.5, CY + 1.75, "Al-Li 2195 shell (DR-40)", size=6, ha="center", va="center", src=["E-112"], role="ref")
sh.hold(CX + 1.5, CY - 1.8, "Rack anchoring loads, ring frames, floor structure", "OI-102", ha="center")
sh.hold(0.7, 2.3, "Vessel gap, external access and penetrations", "OI-102")
for x0, L, lab in ((0.7, 10 / 8.0, "0"), ):
    sh.ax.plot([x0, x0 + L], [2.05, 2.05], color="k", lw=1.5); sh.ax.plot([x0, x0], [2.0, 2.1], color="k", lw=1); sh.ax.plot([x0 + L, x0 + L], [2.0, 2.1], color="k", lw=1)
sh.t(x0 + L + 0.08, 2.02, "plan scale bar: 10 m", size=6, src=["E-113"], role="label")
rows = [("Growth module (4)", f2(GR["D"]), f2(GR["cyl_len"]), f3(GR["head_depth"]), f2(GR["overall_len"]), f0(GR["vol"])), ("Commons C1 (1)", f2(CM["D"]), f2(CM["cyl_len"]), f3(CM["head_depth"]), f2(CM["overall_len"]), f0(CM["vol"])),
        ("Spine SP (1)", f2(SPN["D"]), f2(SPN["len"]), f3(SPN["D"] / 4), f2(SPN["len"] + SPN["D"] / 4), f0(SPN["vol"]))]   # E-333 (E-332 B2): one head, at the far end; the habitat end joins the connector
y = sh.table(11.0, 10.0, ["Vessel", "Diameter (m)", "Cylinder (m)", "Head depth (m)", "Overall (m)", "Volume (m3)"], rows, [1.2, 0.8, 0.8, 0.85, 0.75, 0.8], src_rows=[["E-113"], ["E-113"], ["E-117", "E-062"]], size=6.2, title="Vessel schedule (diameters outside; volumes inside the skin, note 3)")
V = json.load(open("../E333/volume_eh.json"))   # E-333 (E-332 F1): cost block derived from the current vessel volumes by derive_volume.py
y = sh.table(11.0, y - 0.45, ["Item", "Value", "Source"], [("Pressurized volume, box layout (m3)", f0(V["e049_layout_m3"]), "E-049"), ("Pressurized volume, vessels (m3)", f0(V["vessel_total_m3"]), "E-333"),
     (f"Already in the baseline: {f0(V['p9_basis_m3'])} m3 at 9.16 kg/m3 (t)", f1(V["baseline_volume_charge_t"]), "E-034"), ("Vessel structure, sized (t; was 52.3 at 13.4 kg/m3)", "{:.0f} to {:.0f}".format(*R503a["R3"]["structure_total_t"]), "E-503"), (f"Added to the 117.1 t baseline, with {f1(V['tier_t'])} t upper tier (t ESM)", f1(V["added_t_dr44"] + V["tier_t"]), "DR-46"), ("  share of the baseline (%)", f1(V["added_pct_dr44"]), "DR-44")],
     [2.8, 0.9, 0.8], src_rows=[["E-049"], ["E-333"], ["E-034", "E-049"], ["DR-44", "E-121"], ["DR-46", "E-128"], ["DR-44"]], size=6.2, rowh=0.16, title="Cost of the vessel shape (ESM, DR-44 structure factor)")
yn = notes(sh, 11.0, y - 0.22, [(f"Growth and commons vessels are {f2(GR['D'])} m outside, the largest that fits the cargo bay with clearance (E-104, DR-39). Ring frames, wall, liner and outside stiffening take 0.15 m per side (DR-41), so the room circle is {f2(GR['room_circle_D'])} m and holds the room cross-section ({f2(GR['floor_width'])} m by 2.55 m). Spine: 2.0 m by 2.55 m passage, wall {f2(SPN['allowance_m'])} m per side, {f2(SPN['D'])} m outside (E-117). Insulation goes on before the soil (D-802). The floor sits on a chord; the segment below holds tanks and pumps. Ducts and cable trays run over and beside the upper tier (DR-46). Openings to the room: " + sh.hold_label("Openings through floor and ceiling for air in a leak, 0.045 m2 or more per vessel (E-475)", "OI-574") + "." + ("" if resolved_hold(sh, "Allowance for frames, insulation, liner and floor beams beyond the room envelope", "OI-102", "(DR-41); allowance set, see D-400") else ""), ["E-113", "E-117"]),
  (f"Ends are 2:1 semi-elliptical heads (depth one quarter of the diameter). Vessels stand 1.0 m apart (bay pitch {f2(PITCH)} m), so the spine is {f1(SPN['len'])} m. Growth rooms and the commons fly as bolted halves, the spine as three 8.7 m pieces joined between doorways (DR-39, D-801).", ["E-113", "E-198", "E-484"]),
  (f"The round shape multiplies the pressurized volume by {f1(V['ratio'])}. Floors, frames and racks are sized on D-803; the shells alone are 9.9 to 12.3 kg/m3 (DR-40, E-489). Volumes are inside the 0.03 m skin; the spine leaves out its end cap (5 m3). The crown over the walkway holds one upper rack tier (DR-46, E-128).", ["E-113", "E-117", "E-121", "E-333"]),
  ("Every module joins the spine through one pressure-tight hatch, normally closed and self-closing (HT-Gn-01; egress on D-700). Crossover tunnels XO-01 (C1 to G2), XO-02 (G2 to G4) and XO-03 (G1 to G3) bridge the 1.0 m vessel gap with a hatch at each end (places and sizes: D-404), so crew can reach a neighbouring module and its own spine segment (DR-15).", ["DR-15", "E-481"]),
  (f"Racks RK-Gn: bolted to the floor, braced to the ring frames; 3 cells across, 1.0 m corridors, posts at the back only so trays lift out (E-519) in two {f2(SZ['tier']['half_run_m'])} m runs, less two bays at each crossover, plus four at the far head (E-482); upper tier RKU-Gn over the middle rows, elevators TEL-Gn at the row ends (DR-46).", ["E-115", "E-128", "E-482"]),
  ("With no power, water tanks TK-TM-Gn (" + _w486 + " t in G1 to G4 on the Moon, half on Mars) keep a room above 5 degC for " + f"{min(_p5('moon', 'settled')):.0f}" + " to " + f"{max(_p5('moon', 'settled')):.0f}" + " h under its soil on the Moon and " + f"{min(_m5('settled')):.0f}" + " to " + f"{max(_m5('settled')):.0f}" + " h on Mars; before it " + f"{min(_p5('moon', 'before_soil')):.0f}" + " to " + f"{max(_p5('moon', 'before_soil')):.0f}" + " and " + f"{min(_m5('before_soil')):.0f}" + " to " + f"{max(_m5('before_soil')):.0f}" + " h (E-507, E-510; " + sh.hold_label("Thermal-mass water: titanium panels under floor, no silver (DR-154, DR-216); blanket test (E-401)", "OI-534") + "). The D-300 drains protect the lines (" + sh.hold_label("Shell insulation type and thickness", "OI-138") + "); the power-free heater keeps the crops above 10 degC, with its gas bottles and sealed burner box CMB-Gn outside the shell at the module end (D-340, E-069).", ["E-068", "E-069", "E-376", "E-400", "E-401", "E-416"]),
  ("Spine hatches HT-SP-02 and HT-SP-03, at the two bay lines inside the spine, split it into three segments; normally closed, self-closing, opened by hand (E-081). HT-SP-01 at the habitat connector closes the same way (D-700).", []),
  ("Section A is cut across G2 where marked; it is typical of G1 to G4.", []),
  ("Spine ends: the habitat end joins the connector through HT-SP-01; the far end is a 2:1 head, depth " + f2(SPN["D"] / 4) + " m, with hatch HT-SP-04 into the surface lock (D-419); the second connector back to the habitat joins its side port (DR-15). " + sh.hold_label("Second connector route, length and structure", "OI-102") + ".", ["E-062", "DR-15"]),
  ("Design internal pressure is at least the higher cabin case, 66.2 kPa absolute (case B), against vacuum outside. Each vessel has two relief valves venting outside (PSV-Gn-02 and PSV-Gn-03 shown; lift 73.0 kPa, D-611), so one stuck valve leaves relief. Every hatch has an equalization valve MPEV-Gn-01 worked from either side and a pressure display PDT-Gn-138 on both faces (detail). The hatch is a plug door on the spine side, seated by spine pressure, so it isolates a leaking module; its bolts and hooks hold the reverse case (D-404). To leave a leaking module, open MPEV-Gn-01 (bore 0.25 m, E-084): it holds the hatch within 1.0 kPa against a 100 mm hole, so seal-break assist SBA-Gn-01 opens it. MPEV-Gn-01 closes when released (spring return); the bleed reaches one spine segment only; with the 100 mm hole that segment falls with the module (1.0 to 3.2 min to the escape floor, E-475), so MPEV-Gn-01 is opened only to leave or to rescue and the segment hatches are closed behind. Margin and proof test pressure are held.", ["REQ-036", "D-611", "E-077", "E-475"])], w=5.6, size=6.0)
sh.t(11.0, yn - 0.05, "Vessel design pressure margin, test pressure, relief:", size=6.5, role="ref", va="center"); sh.hold(13.75, yn - 0.05, "Vessel design pressure margin, proof test pressure and overpressure relief", "OI-102")
# E-116 / DR-43: typical growth room plan, work area over the girth joint
from matplotlib.patches import Rectangle as _Rect, Arc as _Arc
_PS = 1 / 7.5; _px0, _py0 = 7.95, 2.62; _Rm = GR["D"] / 2; _cyl = GR["cyl_len"]; _hd = GR["head_depth"]; _ycx = _py0 + _Rm * _PS
_xc0 = _px0 + _hd * _PS; _xc1 = _xc0 + _cyl * _PS
sh.ax.plot([_xc0, _xc1], [_ycx + _Rm * _PS] * 2, color="k", lw=1.0, zorder=5); sh.ax.plot([_xc0, _xc1], [_ycx - _Rm * _PS] * 2, color="k", lw=1.0, zorder=5)
sh.ax.add_patch(_Arc((_xc0, _ycx), 2 * _hd * _PS, 2 * _Rm * _PS, theta1=90, theta2=270, lw=1.0, zorder=5)); sh.ax.add_patch(_Arc((_xc1, _ycx), 2 * _hd * _PS, 2 * _Rm * _PS, theta1=-90, theta2=90, lw=1.0, zorder=5))
_hw = GR["floor_width"] / 2 * _PS
sh.ax.plot([_xc0, _xc1], [_ycx + _hw] * 2, color="#7f8c8d", lw=0.5, ls="--", zorder=5); sh.ax.plot([_xc0, _xc1], [_ycx - _hw] * 2, color="#7f8c8d", lw=0.5, ls="--", zorder=5)
_wa = 0.20 * _cyl; _mid = _xc0 + _cyl / 2 * _PS; _wa0 = _mid - _wa / 2 * _PS; _wa1 = _mid + _wa / 2 * _PS
sh.ax.add_patch(_Rect((_wa0, _ycx - _hw), _wa1 - _wa0, 2 * _hw, fc="#fef9e7", ec="none", zorder=4))
sh.ax.plot([_mid, _mid], [_ycx - _Rm * _PS, _ycx + _Rm * _PS], color="#922b21", lw=0.8, ls="--", zorder=6)
for _xc in _RK:
    for _a, _b in ((_xc0 + 0.6 * _PS, _wa0), (_wa1, _xc1 - 0.6 * _PS - (1.217 * _PS if _xc == _RK[-1] else 0))):   # E-481: two outer bays left out at a crossover
        sh.ax.add_patch(_Rect((_a, _ycx + (_xc - _RW[_RK.index(_xc)] / 2) * _PS), _b - _a, _RW[_RK.index(_xc)] * _PS, fc="#d5f5e3", ec="#1e8449", lw=0.5, zorder=5))
sh.t(_px0 + 0.02, _ycx + _Rm * _PS + 0.12, "Typical growth room plan (DR-43), 1 in = 7.5 m", size=6.5, weight="bold", role="ref", src=["E-116"])
sh.t(_px0 - 0.05, _ycx, "hatch", size=6, ha="right", va="center", role="ref")
for _sg in (-1, 1):   # E-482: two bays each side of the cooling coil at the far end
    _yb = _ycx + (1.4 if _sg > 0 else -2.617) * _PS; sh.ax.add_patch(_Rect((_mid + 6.9335 * _PS, _yb), 0.575 * _PS, 1.217 * _PS, fc="#a9dfbf", ec="#1e8449", lw=0.6, zorder=6))
sh.ax.add_patch(_Rect((_mid + 6.95 * _PS, _ycx - 1.2 * _PS), 0.5 * _PS, 2.4 * _PS, fc="#d6eaf8", ec="#1f618d", lw=0.5, zorder=6)); sh.ax.plot([_mid + 5.62 * _PS, _mid + 6.38 * _PS], [_ycx + 3.62 * _PS] * 2, color="#922b21", lw=2.4, zorder=7)
sh.t(_mid + 6.0 * _PS, _ycx + _Rm * _PS + 0.02, "XO", size=6, ha="center", weight="bold", role="ref", src=["E-481"])
for _ya, _yb in ((-0.6, -2.226), (0.6, 1.413)):  # E-181 / DR-70: panel cabinets in the hatch-end head, normal and A one side, B the other
    _x1 = _xc0 - 0.6 * _PS; _x0 = _xc0 - 1.108 * _PS
    sh.ax.add_patch(_Rect((_x0, _ycx + min(_ya, _yb) * _PS), _x1 - _x0, abs(_yb - _ya) * _PS, fc="#d6eaf8", ec="#1f618d", lw=0.5, zorder=6))
sh.t(_px0 + 0.02, _ycx - _Rm * _PS - 0.22, "PNL-Gn at the hatch end: normal and A one side, B the other (DR-70)", size=6, va="top", role="ref", src=["E-181"]); sh.t(_px0 + 0.02, _ycx - _Rm * _PS - 0.36, "PNL-C1: same place at the C1 hatch end, B across the hatch (E-182)", size=6, va="top", role="ref", src=["E-182"])
sh.t(_mid, _ycx - _Rm * _PS - 0.08, "work area over girth joint (dashed)", size=6, ha="center", va="top", role="ref")
resolved_new(sh, "Module thermal mass for the unpowered freeze hold (E-400)", "(DR-134, E-401): water tanks TK-TM-Gn, see D-400")
sh.t(0.7, 1.05, "Sizes are nominal: at this stage no tolerances are set (D-001).", size=6, role="ref"); sh.t(0.7, 0.88, "Left cold and empty, the spine (26.1 m) shortens about 72 mm at -100 degC on Mars and 114 mm", size=6, role="ref", src=["E-488"]); sh.t(0.7, 0.71, "at -170 degC on the Moon, so its stands must let it slide (HOLD 179, D-801). On Mars", size=6, role="ref", src=["E-488"]); sh.t(0.7, 0.54, "growth rooms carry 75 mm of insulation, the rest 50 mm (DR-206, HOLD 63).", size=6, role="ref")
save(sh, "D-400_Pressure_vessel_arrangement", holdpos=(5.25, 2.0), holdw=[0.6, 4.4, 0.7], keypos=(0.45, 1.75), holdrowh=0.155)

# ---------------- D-500 ----------------
sh = S("D-500"); head(sh, "Commons module C1 process: residue bioreactor, enclosed thermal step, mushroom room and enclosed mill. Water is on D-300; power on D-200.")
bnd(sh, 0.6, 3.05, 10.3, 9.7); sh.t(0.7, 9.48, "Commons module C1", size=7, weight="bold", role="ref")
sh.offsheet(0.62, 7.2, "D-300", "SOL-C1-03", direction="right", text="residue from G1 to G4")
sh.line("SOL", [(1.24, 7.2), (2.3, 7.2)], "SOL-C1-03", label_pos=(1.77, 7.23))
sh.sym("box", 2.75, 7.2, tag="EN-C1-03", tag_pos=None, w=1.2, h=1.4, allow_text_over=True); sh.t(1.55, 6.6, "EN-C1-03", size=6, weight="bold", role="tag"); sh.sym("reactor", 2.75, 7.2, tag="BR-C1", tag_pos="below", w=0.8, h=1.0); sh.sym("box", 1.75, 6.85, tag="PG-C1-01", tag_pos=None, w=0.62, h=0.18, label="PG-C1-01"); sh.t(2.75, 6.42, "2.75 m3 working", size=6, ha="center", va="top", src=["E-049"])
sh.offsheet(0.62, 9.0, "D-700", "CO2-C1-01", direction="right", text="CO2 blanket")
sh.line("CO2", [(1.24, 9.0), (1.92, 9.0)], "CO2-C1-01", label_pos=(1.05, 9.14), ha="left", arrow=False); sh.sym("orifice", 1.68, 9.0, tag="RO-C1-03", tag_pos=None); sh.t(1.55, 9.14, "RO-C1-03", size=6, weight="bold", ha="left", role="tag"); sh.sym("control_valve", 2.03, 9.0, tag="XV-BL-C1", tag_pos=None); sh.t(2.03, 8.86, "XV-BL-C1 FO", va="top", size=6, weight="bold", ha="center", role="tag")
sh.line("CO2", [(2.14, 9.0), (2.19, 9.0)], "CO2-C1-01", show_label=False, arrow=False); sh.sym("valve", 2.3, 9.0, tag="HV-BL-C1", tag_pos=None); sh.t(2.3, 8.72, "HV-BL-C1 lockable", size=6, weight="bold", ha="center", va="top", role="tag")
sh.line("CO2", [(2.41, 9.0), (2.85, 9.0), (2.85, 7.72)], "CO2-C1-01", show_label=False)
sh.sym("box", 1.0, 6.45, tag="CYL-N2-C1", tag_pos=None, w=0.7, h=0.16, label="CYL-N2-C1"); sh.t(1.0, 6.3, "nitrogen purge, PG-C1-01", size=6, ha="center", va="top", role="ref")
sh.sym("psv", 3.02, 7.98, tag="PSV-C1-01", tag_pos="right"); sh.line("OG", [(3.02, 7.7), (3.02, 7.87)], "OG-C1-05", label_pos=(3.4, 7.76), ha="left", arrow=False)
sh.line("A", [(3.05, 8.2), (3.05, 8.75), (8.9, 8.75)], "OG-C1-02", label_pos=(4.2, 8.78), show_label=True) if False else None
sh.sym("instrument", 1.95, 8.3, tag="PT-C1-401", letters="PT", loop="401"); sh.line("PC", [(2.14, 8.3), (2.25, 8.3), (2.25, 8.05), (2.45, 8.05), (2.45, 7.7)], arrow=False)
sh.sym("instrument", 4.75, 6.68, tag="AT-C1-432", letters="AT", loop="432", scale=0.75); sh.t(4.75, 6.5, "CH4", size=6, ha="center", va="top", role="ref"); sh.sym("instrument", 1.45, 7.82, tag="AT-C1-430", letters="AT", loop="430", scale=0.75); sh.t(1.45, 7.62, "O2", size=6, ha="center", va="top", role="ref"); sh.sym("instrument", 2.45, 8.25, tag="AT-C1-431", letters="AT", loop="431", scale=0.75); sh.t(2.62, 8.25, "O2", size=6, va="center", role="ref"); sh.sym("instrument", 1.95, 7.82, tag="AT-C1-402", letters="AT", loop="402"); sh.line("PC", [(2.14, 7.82), (2.38, 7.82), (2.38, 7.62)], arrow=False); sh.t(1.95, 7.6, "CH4, H2S", size=6, ha="center", va="top", role="ref")
sh.line("OG", [(2.6, 7.7), (2.6, 8.9), (4.65, 8.9)], "OG-C1-02", label_pos=(6.05, 8.93), arrow=False); sh.sym("box", 4.9, 8.9, tag="SCR-C1", tag_pos=None, w=0.56, h=0.22, label="SCR-C1"); sh.line("OG", [(5.15, 8.9), (6.82, 8.9)], "OG-C1-02", show_label=False, arrow=False); sh.sym("check_valve", 6.93, 8.9, tag="CV-OG-C1", tag_pos="below"); sh.line("OG", [(7.04, 8.9), (7.49, 8.9)], "OG-C1-02", show_label=False, arrow=False); sh.sym("control_valve", 7.6, 8.9, tag="XV-OG-C1", tag_pos=None); sh.line("OG", [(7.71, 8.9), (8.02, 8.9)], "OG-C1-02", show_label=False, arrow=False); sh.sym("box", 8.2, 8.9, tag="FA-C1-01", tag_pos="below", w=0.36, h=0.22, label="FA"); sh.t(7.62, 8.7, "XV-OG-C1 FC", size=6, weight="bold", ha="center", va="top", role="tag"); sh.line("OG", [(8.38, 8.9), (9.6, 8.9), (9.6, 8.02), (6.45, 8.02), (6.45, 7.32), (5.37, 7.32)], "OG-C1-02", label_pos=(8.9, 8.93)); sh.t(6.6, 8.06, "to TOX-C1 burner", size=6, role="ref")
sh.line("OG", [(3.02, 8.09), (3.02, 9.08), (3.55, 9.08)], "OG-C1-09", label_pos=(3.3, 9.11), arrow=False); sh.offsheet(3.55, 9.08, "D-620", "OG-C1-09", direction="right"); sh.t(4.25, 9.08, "relief vent to outside", size=6, va="center", role="ref")
sh.t(3.2, 8.55, "off-gas", size=6, role="ref"); sh.sym("instrument", 5.6, 8.62, tag="AT-C1-412", letters="AT", loop="412"); sh.line("PC", [(5.6, 8.81), (5.6, 8.9)], arrow=False); sh.t(5.85, 8.62, "flammability", size=6, va="center", role="ref")
sh.offsheet(2.0, 5.9, "D-300", "SOL-C1-02", direction="right", text="bran from GAL-C1")
sh.line("SOL", [(2.62, 5.9), (3.2, 5.9)], "SOL-C1-02", label_pos=(2.9, 5.93))
sh.sym("box", 3.75, 5.9, tag="MUSH-C1", tag_pos="below", w=1.1, h=0.45, label="mushroom room")
sh.line("SOL", [(3.75, 6.13), (3.75, 6.45), (3.2, 6.45), (3.2, 6.7)], "SOL-C1-04", label_pos=(3.48, 6.33)); sh.t(3.85, 6.3, "spent substrate", size=6, role="ref")
sh.line("SOL", [(3.15, 7.2), (4.55, 7.2)], "SOL-C1-05", label_pos=(4.32, 7.23)); sh.t(3.6, 7.05, "digestate", size=6, role="ref")
sh.sym("box", 5.55, 7.15, tag="EN-C1-01", tag_pos=None, w=2.0, h=1.5, allow_text_over=True); sh.t(4.62, 7.75, "EN-C1-01 sealed enclosure", size=6.5, weight="bold", role="tag", in_symbol=True)
sh.sym("heater", 5.15, 7.2, tag="TOX-C1", tag_pos=None, w=0.42); sh.t(5.22, 6.875, "TOX-C1", size=6, ha="left", va="top", role="tag", weight="bold")
sh.line("A", [(3.35, 7.42), (3.72, 7.42)], "A-C1-06", show_label=False, arrow=False); sh.sym("box", 3.9, 7.42, tag="FA-C1-02", tag_pos=None, w=0.36, h=0.2, label="FA"); sh.t(3.9, 7.56, "FA-C1-02", size=6, weight="bold", ha="center", role="tag")
sh.line("A", [(4.08, 7.42), (4.93, 7.42)], "A-C1-06", label_pos=(4.12, 7.45), ha="left")
sh.sym("instrument", 6.1, 7.05, tag="AT-C1-403", letters="AT", loop="403"); sh.t(6.1, 6.82, "CO", size=6, ha="center", va="top", role="ref", in_symbol=True)
sh.sym("instrument", 6.1, 7.6, tag="TT-C1-405", letters="TT", loop="405")
sh.line("SOL", [(5.15, 6.92), (5.15, 5.95), (4.8, 5.95)], "SOL-C1-06", label_pos=(5.4, 6.1), ha="left"); sh.t(5.22, 5.85, "ash", size=6, role="ref")
sh.sym("tank", 4.6, 5.9, tag="TK-RN-C1", tag_pos="below", w=0.36, h=0.42); sh.t(4.6, 6.18, "dissolve (see D-501)", size=6, ha="center", role="ref")
sh.line("NS", [(4.42, 5.9), (4.35, 5.9), (4.35, 5.35), (1.62, 5.35)], "NS-C1-01", label_pos=(2.6, 5.38)); sh.offsheet(1.62, 5.35, "D-300", "NS-C1-01", direction="left"); sh.t(1.31, 5.17, "recovered nutrient to the rooms;", size=6, ha="center", va="top", role="ref"); sh.t(1.31, 5.05, "to TK-WW-C1 until proven", size=6, ha="center", va="top", role="ref")
resolved_hold(sh, "Recovered nutrient return path and quality", "OI-99", "(E-194): press, nitrifier and filter on D-501; quality by test"); sh.hold(1.3, 4.8, "Recovered nutrient organic carbon and ammonium proven by test before return", "OI-99", ha="center")
sh.line("A", [(6.55, 7.6), (7.0, 7.6)], "A-C1-04", label_pos=(6.78, 7.63), arrow=False); sh.sym("fan", 7.2, 7.6, tag="FN-C1-02", tag_pos="below")
sh.line("A", [(7.37, 7.6), (8.45, 7.6)], "A-C1-04", show_label=False, arrow=False)
for _x, _lp, _g in ((7.75, "422", "CO"), (8.2, "423", "sulfur dioxide")):
    sh.sym("instrument", _x, 7.3, tag=f"AT-C1-{_lp}", letters="AT", loop=_lp); sh.line("PC", [(_x, 7.49), (_x, 7.6)], arrow=False); sh.t(_x, 7.07, _g, size=6, ha="center", va="top", role="ref")
sh.line("A", [(8.45, 7.6), (8.45, 8.06)], "A-C1-01", label_pos=(8.38, 7.68), ha="right", arrow=False); sh.sym("valve", 8.45, 7.88, tag="XV-C1-33", tag_pos=None, direction="down"); sh.t(8.33, 7.93, "XV-C1-33 FC", size=6, weight="bold", ha="right", va="center", role="tag"); sh.sym("smoke_damper", 8.45, 8.18, tag="DMP-C1-01", tag_pos=None); sh.t(8.3, 8.25, "DMP-C1-01 FC", size=6, weight="bold", ha="right", va="center", role="tag")
sh.line("A", [(8.45, 8.3), (8.45, 8.35), (8.49, 8.35)], "A-C1-01", show_label=False, arrow=False); sh.sym("box", 8.68, 8.35, tag="CAT-C1", tag_pos=None, w=0.38, h=0.16, label="CAT-C1"); sh.line("A", [(8.87, 8.35), (8.9, 8.35)], "A-C1-01", show_label=False);
sh.line("A", [(8.45, 7.6), (8.64, 7.6)], "A-C1-07", show_label=False, arrow=False); sh.sym("control_valve", 8.75, 7.6, tag="XV-C1-424", tag_pos=None); sh.t(8.75, 7.45, "XV-C1-424 FC", size=6, weight="bold", ha="center", va="top", role="tag")
sh.line("A", [(8.86, 7.6), (9.02, 7.6)], "A-C1-07", show_label=False, arrow=False); sh.sym("orifice", 9.1, 7.6, tag="RO-C1-01", tag_pos=None); sh.t(8.92, 7.75, "RO-C1-01", size=6, weight="bold", role="tag")
sh.line("A", [(9.18, 7.6), (9.29, 7.6)], "A-C1-07", show_label=False, arrow=False); sh.sym("check_valve", 9.4, 7.6, tag="CV-C1-02", tag_pos=None); sh.t(9.42, 7.45, "CV-C1-02", size=6, weight="bold", ha="center", va="top", role="tag")
sh.line("A", [(9.51, 7.6), (9.62, 7.6)], "A-C1-07", label_pos=(9.62, 7.75), ha="left"); sh.t(9.3, 7.95, "outside vent", size=6, role="ref")
sh.offsheet(8.9, 8.35, "D-100", "A-C1-01", direction="right", text="A-SP-03 to ECLSS-HAB")
sh.t(5.95, 6.6, "held below room", size=6, ha="center", role="ref"); sh.t(5.95, 6.47, "pressure by FN-C1-02", size=6, ha="center", role="ref")
sh.sym("instrument", 7.4, 6.4, tag="AT-C1-404", letters="AT", loop="404"); sh.t(7.4, 6.17, "CO, room", size=6, ha="center", va="top", role="ref")
sh.sym("instrument", 6.85, 6.15, tag="PDT-C1-408", letters="PDT", loop="408"); sh.line("PC", [(6.66, 6.15), (6.3, 6.15), (6.3, 6.4)], arrow=False); sh.t(6.85, 5.92, "dp, enclosure to room", size=6, ha="center", va="top", role="ref")
sh.line("SIG", [(7.04, 6.15), (7.15, 6.15), (7.15, 5.5), (8.5, 5.5)], arrow=False)
# mill
sh.sym("box", 5.51, 4.5, tag="EN-C1-02", tag_pos=None, w=2.58, h=1.2, allow_text_over=True); sh.t(4.95, 4.98, "EN-C1-02 mill enclosure", size=6.5, weight="bold", role="tag", in_symbol=True)
sh.sym("box", 5.0, 4.4, tag="ML-C1", tag_pos=None, w=0.6, h=0.35, label="mill"); sh.t(5.08, 4.12, "ML-C1", size=6, weight="bold", ha="left", va="center", role="tag")
sh.offsheet(1.95, 4.62, "D-700", "CO2-C1-02", direction="right", text="CO2 for inerting")
sh.line("CO2", [(2.57, 4.62), (2.75, 4.62), (2.75, 4.78), (3.49, 4.78)], "CO2-C1-02", label_pos=(2.72, 4.92), ha="left", arrow=False); sh.sym("orifice", 3.05, 4.78, tag="RO-C1-04", tag_pos=None); sh.t(3.03, 4.64, "RO-C1-04", va="top", size=6, weight="bold", ha="center", role="tag"); sh.sym("control_valve", 3.6, 4.78, tag="XV-IN-C1", tag_pos=None); sh.t(3.62, 4.64, "XV-IN-C1 FC", va="top", size=6, weight="bold", ha="center", role="tag")
sh.line("CO2", [(3.71, 4.78), (4.65, 4.78)], "CO2-C1-02", show_label=False)
sh.sym("instrument", 5.62, 4.72, tag="AT-C1-418", letters="AT", loop="418"); sh.sym("instrument", 5.12, 4.76, tag="AT-C1-426", letters="AT", loop="426", scale=0.85); sh.t(4.93, 4.76, "CO2", size=6, ha="right", va="center", role="ref", in_symbol=True); sh.sym("box", 4.57, 4.98, tag="DL-C1-02", tag_pos=None, w=0.6, h=0.14, label="DL-C1-02"); sh.t(5.84, 4.72, "O2", size=6, va="center", role="ref", in_symbol=True)
sh.line("SOL", [(3.4, 4.4), (3.85, 4.4)], "SOL-C1-07", label_pos=(3.62, 4.43), arrow=False); sh.sym("box", 4.0, 4.4, tag="MS-C1", tag_pos=None, w=0.3, h=0.2, label="MS"); sh.line("SOL", [(4.15, 4.4), (4.27, 4.4)], "SOL-C1-07", show_label=False, arrow=False); sh.sym("box", 4.42, 4.4, tag="RV-C1-01", tag_pos=None, w=0.3, h=0.2, label="RV"); sh.line("SOL", [(4.57, 4.4), (4.7, 4.4)], "SOL-C1-07", show_label=False); sh.t(3.4, 4.2, "grain from stores", size=6, role="ref")
sh.line("SOL", [(5.0, 4.22), (5.0, 3.7), (4.55, 3.7)], "SOL-C1-08", label_pos=(4.78, 3.73), arrow=False); sh.sym("box", 4.4, 3.7, tag="RV-C1-02", tag_pos=None, w=0.3, h=0.2, label="RV"); sh.line("SOL", [(4.25, 3.7), (3.4, 3.7)], "SOL-C1-08", show_label=False); sh.t(3.4, 3.5, "flour to GAL-C1", size=6, role="ref")
sh.line("A", [(5.3, 4.4), (5.9, 4.4)], "A-C1-03", label_pos=(5.6, 4.43), arrow=False)
sh.sym("filter", 6.07, 4.4, tag="F-DX-C1", tag_pos="below"); sh.line("A", [(6.24, 4.4), (6.6, 4.4)], "A-C1-03", show_label=False, arrow=False)
sh.sym("fan", 6.78, 4.4, tag="FN-C1-03", tag_pos=None); sh.t(6.74, 4.65, "FN-C1-03", size=6, weight="bold", ha="right", va="center", role="tag", in_symbol=True)
# E-189: closed loop; tee after the fan, return through XV-C1-35, vent leg to A-C1-01
sh.line("A", [(6.95, 4.4), (7.69, 4.4)], "A-C1-03", show_label=False, arrow=False); sh.dot(7.42, 4.4, "A")   # E-487 (F2): the flow switch reads the common line, before the tee
sh.line("A", [(7.42, 4.4), (7.42, 4.35)], "A-C1-08", show_label=False, arrow=False); sh.sym("valve", 7.42, 4.24, tag="XV-C1-35", tag_pos=None, direction="down"); sh.t(7.55, 4.13, "XV-C1-35 FC", size=6, weight="bold", ha="left", va="center", role="tag")
sh.line("A", [(7.42, 4.13), (7.42, 4.08), (6.6, 4.08)], "A-C1-08", label_pos=(7.08, 4.12), ha="center")
sh.sym("valve", 7.8, 4.4, tag="EIV-C1-01", tag_pos=None); sh.t(7.8, 4.55, "EIV-C1-01 FC", size=6, weight="bold", ha="center", role="tag"); sh.line("A", [(7.91, 4.4), (8.2, 4.4)], "A-C1-03", show_label=False, arrow=False); sh.sym("orifice", 8.28, 4.4, tag="RO-C1-02", tag_pos=None); sh.t(8.3, 4.27, "RO-C1-02", size=6, weight="bold", ha="center", va="top", role="tag")
sh.line("A", [(8.36, 4.4), (8.45, 4.4)], "A-C1-03", show_label=False, arrow=False); sh.sym("check_valve", 8.56, 4.4, tag="CV-C1-03", tag_pos=None); sh.t(8.52, 4.55, "CV-C1-03", size=6, weight="bold", ha="center", role="tag")
sh.line("A", [(8.67, 4.4), (8.88, 4.4)], "A-C1-03", label_pos=(9.1, 4.55), ha="left"); sh.sym("instrument", 5.55, 3.72, tag="TSH-C1-411", letters="TSH", loop="411"); sh.t(5.8, 3.72, "mill bearing", size=6, va="center", role="ref"); sh.sym("box", 6.4, 4.82, tag="ESS-C1-01", tag_pos=None, w=0.62, h=0.18, ref=True, label="ESS-C1-01"); sh.t(8.93, 4.37, "to A-C1-01, ECLSS-HAB", size=6, role="ref")
sh.sym("instrument", 7.18, 4.95, tag="FS-C1-406", letters="FS", loop="406"); sh.line("PC", [(7.18, 4.76), (7.18, 4.4)], arrow=False)
sh.t(5.6, 3.98, "dust extraction", size=6, ha="center", role="ref") if False else None
# SIS
sh.sym("box", 9.0, 5.5, tag="SIS-01", tag_pos=None, w=1.0, h=0.4, ref=True, allow_text_over=True); sh.t(9.0, 5.5, "SIS-01 (D-600)", size=6, ha="center", va="center", weight="bold", role="tag", in_symbol=True)
sh.line("SIG", [(1.76, 8.3), (1.5, 8.3), (1.5, 9.25), (9.9, 9.25), (9.9, 5.5), (9.5, 5.5)], arrow=False); sh.line("SIG", [(1.76, 7.82), (1.5, 7.82), (1.5, 8.3)], arrow=False)
sh.sym("instrument", 8.0, 5.85, tag="AT-C1-407", letters="AT", loop="407"); sh.t(8.0, 5.62, "smoke, room", size=6, ha="center", va="top", role="ref"); sh.line("SIG", [(8.19, 5.85), (8.6, 5.85), (8.6, 5.7)], arrow=False)
sh.sym("instrument", 9.35, 7.13, tag="AT-C1-420", letters="AT", loop="420"); sh.t(9.12, 6.9, "CH4, room, x2", size=6, ha="center", va="top", role="ref")
sh.sym("instrument", 9.35, 5.95, tag="AT-C1-425", letters="AT", loop="425"); sh.t(9.35, 6.21, "CO2, room", size=6, ha="center", va="center", role="ref"); sh.line("SIG", [(9.54, 5.95), (9.72, 5.95)], arrow=False)
sh.sym("instrument", 9.35, 6.6, tag="AT-C1-421", letters="AT", loop="421"); sh.t(9.12, 6.37, "H2S, room, x2", size=6, ha="center", va="top", role="ref")
sh.line("SIG", [(9.54, 7.13), (9.72, 7.13), (9.72, 5.6), (9.5, 5.6)], arrow=False); sh.line("SIG", [(9.54, 6.6), (9.72, 6.6)], arrow=False)
sh.sym("box", 9.2, 4.1, tag="WM-C1-02", tag_pos=None, w=1.15, h=0.25, label="WM-C1-02 room mist")
sh.sym("box", 7.7, 3.7, tag="CTL-C1", tag_pos=None, w=1.0, h=0.3, allow_text_over=True); sh.t(7.7, 3.7, "CTL-C1 controller", size=6, ha="center", va="center", weight="bold", role="tag", in_symbol=True)
sh.line("SIG", [(6.1, 7.79), (6.1, 8.1), (10.1, 8.1), (10.1, 3.7), (8.2, 3.7)], arrow=False)
sh.line("SIG", [(6.29, 7.05), (6.75, 7.05), (6.75, 6.9), (9.0, 6.9), (9.0, 5.7)], arrow=False)
sh.line("SIG", [(7.59, 6.4), (8.7, 6.4), (8.7, 5.7)], arrow=False)
sh.line("SIG", [(7.37, 4.95), (9.0, 4.95), (9.0, 5.3)], arrow=False)
sh.t(0.75, 3.4, "CTL-C1 runs TOX-C1 temperature (TT-C1-405) and BR-C1 feed and agitation. SIS-01: BR-C1 pressure (PT-C1-401) or CH4/H2S (AT-C1-402) stops feed and agitation; CO in EN-C1-01 (AT-C1-403)", size=6, role="ref")
sh.t(0.75, 3.25, "trips TOX-C1 with FN-C1-02 kept running; enclosure not below room pressure (PDT-C1-408) trips TOX-C1; smoke in C1 (AT-C1-407) trips TOX-C1, stops ML-C1 and closes DMP-C1-01; FS-C1-406 blocks ML-C1. List on D-600.", size=6, role="ref")
resolved_hold(sh, "Thermal step type, temperature and off-gas treatment", "OI-105", "(E-194): dry and oxidize, see D-501"); sh.t(5.55, 8.3, "TOX-C1: D-501", size=6, ha="center", role="ref", src=["E-194"]); resolved_hold(sh, "Relief set pressure, back-pressure, off-gas flow and treatment (CH4, H2S) before ECLSS-HAB", "OI-99", "(E-194): see D-501"); sh.t(2.75, 9.12, "relief: D-501", size=6, ha="center", role="ref", src=["E-194"])
resolved_hold(sh, "Dust extraction flow and filter grade", "OI-100", "(E-189): closed loop, cyclone and HEPA, see D-500 notes"); sh.t(6.45, 3.72, "loop: E-189", size=6, role="ref", src=["E-189"])
_E49X = json.load(open("../E485/tables/E049.json"))["rules"]; _R186X = json.load(open("../E485/tables/E186.json"))   # E-373: bigger crop plan
resolved_new(sh, _H158, "(E-373): bigger crop plan, see D-500 and D-501")
rows = [("BR-C1 working volume (m3)", "2.75", "E-049"), ("Residue loop power (kW)", f2(_E49X["R3"]["zones"]["residue_loop"]["kW"]), "E-340"), ("Mushroom room power (kW)", f2(_E49X["R5"]["mushroom_nominal"]["kW"]), "E-340"),
        ("Residue, all modules (kg/d dry)", f2(_R186X["C1"]["total"]), "E-372"), ("Straw and bran to MUSH-C1 (kg/d dry)", f2(_E49X["R5"]["straw_bran_dry_kg_d"]), "E-340")]
y = sh.table(11.0, 10.0, ["Item", "Value", "Source"], rows, [2.8, 0.8, 0.8], src_rows=[["E-049"], ["E-340"], ["E-340"], ["E-372"], ["E-340"]], size=6.2, title="Commons process schedule, bigger crop plan (E-373)")
yn = notes(sh, 11.0, y - 0.35, [("The thermal step TOX-C1 stays in C1 inside a sealed enclosure EN-C1-01, held below room pressure by FN-C1-02 and proven by differential pressure transmitter PDT-C1-408 (TOX-C1 trips if the enclosure is not below room pressure, SF-28), with its own CO analyzer and trip. On CO the heater trips and the fan keeps running so the enclosure stays below room pressure; DMP-C1-01 closes on smoke, on CO or on sulfur dioxide (SF-07); CAT-C1 polishes the routine exhaust. Exhaust A-C1-01 goes to ECLSS-HAB, never to the room (OI-105). Built order: fan, branch to the outside, CAT-C1, sorbent SB-C1, then the damper and valve by the hatch (D-428).", ["E-057"]),
  ("OG-C1-02 is a closed line from BR-C1, run slightly above containment EN-C1-03 pressure under the CO2 blanket (Rev AC), so a leak goes out into the extracted containment and no cabin air is drawn in; through H2S scrubber SCR-C1 and then FA-C1-01, next to the burner, to oxidation in TOX-C1 (D-428, D-620); nothing flammable goes to the habitat. Sizing: " + (resolved_hold(sh, "Off-gas flow, H2S scrubber and oxidizer sizing", "OI-99", "(E-194): see D-501") or "D-501") + ".", ["E-074", "E-194"]),
  ("BR-C1 has separate top nozzles for off-gas (OG-C1-02) and relief (OG-C1-05 to PSV-C1-01). PSV-C1-01 vents outside on its own line OG-C1-09, so relief gas never goes to the habitat. BR-C1 gas (CO2, methane, hydrogen sulfide) leaves on OG-C1-02 through the scrubber, flammability analyzer AT-C1-412 (SF-39), check valve CV-OG-C1, XV-OG-C1 and flame arrestor FA-C1-01, kept apart from the enclosure exhaust and the mill air. Cleanout purges through PG-C1-01 (D-610).", ["E-073"]),
  ("The mill runs only inside EN-C1-02 with extraction proven. Milling: FN-C1-03 loops the gas through F-DX-C1 (cyclone, HEPA 99.95%) at 70 m3/h back in by XV-C1-35; to inert or purge, XV-C1-35 shuts and the gas goes by RO-C1-02 and CV-C1-03 to A-C1-01 and ECLSS-HAB, never to the room or outside; HEPA change about every 33 d (E-189). DL-C1-02 opens only after purge to air is proven (AT-C1-418, AT-C1-426). MS-C1, TSH-C1-411, ESS-C1-01 and EIV-C1-01 guard against a dust explosion (SF-38, D-620).", ["E-073", "E-189"]),
  ("Materials inside EN-C1-01 and EN-C1-02 are to be screened for flammability at the cabin O2 level (case A 34%).", ["REQ-011"]),
  ("Rev X: CO2 blanket to BR-C1 through XV-BL-C1 (FO); EN-C1-03 extracted through FA-C1-02 to TOX-C1 by FN-C1-02; mill inerted through XV-IN-C1, runs only at O2 at most 9% (AT-C1-418, SF-42); room CH4 and H2S AT-C1-420, AT-C1-421 (SF-43); mist WM-C1-02 (D-620).", ["E-076"]),
  ("Rev Y (E-077): CO (AT-C1-422) or sulfur dioxide (AT-C1-423) in the thermal step exhaust makes SIS-01 close DMP-C1-01 and open XV-C1-424 to the outside vent (Rev Z: fail closed, flow limited by RO-C1-01 below the C1 make-up, check valve CV-C1-02, shut on C1 pressure low at PT-C1-409), with FN-C1-02 kept running so EN-C1-01 stays below room pressure. Mill extraction: closed loop (E-189); room CO2 AT-C1-425.", ["E-077"]),
  ("CO2 (E-487): RO-C1-03 passes at most 0.98 m3/h, so a stuck blanket cannot take C1 over the crew limit. RO-C1-04 passes 1.2, so the mill box fills in 30 min; XV-IN-C1 opens only with C1 air at 360 m3/h or more.", ["E-080", "E-487"]),
  ("Rev AE: methane AT-C1-432 in EN-C1-01 trips TOX-C1, shuts XV-OG-C1; purge proven before light-off; relief EV-C1-01 outside. Rev AC: O2 in the gas (AT-C1-430, AT-C1-431) trips SF-19. No power: XV-OG-C1 shuts, PSV-C1-01 relieves outside, EN-C1-03 vents outside by check valve CV-C1-04. C1 cabin air A-C1-09 and A-C1-10 via the spine, valves XV-C1-31, XV-C1-32 (and XV-C1-33 on exhaust A-C1-01); ECLSS-HAB removes CO2 (IR-07); AT-C1-425 trips SF-45.", ["E-081"]),
  ("Rev AB: room CH4 and H2S detectors paired (AT-C1-420 with AT-C1-428, AT-C1-421 with AT-C1-429), either trips; AT-C1-427 feeds SF-44; hood exhaust through F-GR-C1; hob and oven qualified at 34% O2 (OH-01); pressure cooker on HOB-C1 with relief referenced to cabin, gasket qualified at 36% O2 (DR-26); cold store CS-C1, hand-wash HWS-C1 (D-611).", ["E-080"])], w=5.6, size=6.0)
# galley cooking line at 34% O2 (E-071)
bnd(sh, 0.6, 0.4, 10.6, 1.92); sh.t(0.7, 1.76, "Galley GAL-C1 cooking line (cabin O2 up to 34%): electric and enclosed only; no open flame, no open-pan frying, no exposed elements", size=6.5, weight="bold", role="ref")
sh.sym("box", 1.75, 1.32, tag="HD-C1", tag_pos=None, w=2.1, h=0.2, label="HD-C1 hood, grease filter")
sh.sym("box", 1.2, 0.95, tag="HOB-C1", tag_pos=None, w=1.0, h=0.36, allow_text_over=True); sh.t(1.2, 1.0, "HOB-C1", size=6, weight="bold", ha="center", role="tag", in_symbol=True); sh.t(1.2, 0.86, "induction hob", size=6, ha="center", role="ref", in_symbol=True)
sh.sym("box", 2.3, 0.95, tag="CO-C1", tag_pos=None, w=1.0, h=0.36, allow_text_over=True); sh.t(2.3, 1.0, "CO-C1", size=6, weight="bold", ha="center", role="tag", in_symbol=True); sh.t(2.3, 0.86, "combi oven (D-510)", size=6, ha="center", role="ref", in_symbol=True)
sh.line("A", [(2.8, 1.32), (3.38, 1.32)], "A-C1-05", label_pos=(3.05, 1.35), arrow=False); sh.sym("filter", 3.55, 1.32, tag="F-GR-C1", tag_pos=None); sh.t(3.55, 1.52, "F-GR-C1", size=6, weight="bold", ha="center", role="tag"); sh.line("A", [(3.72, 1.32), (3.89, 1.32)], "A-C1-05", show_label=False); sh.sym("smoke_damper", 4.0, 1.32, tag="DMP-C1-02", tag_pos="below"); sh.t(4.17, 1.38, "FC", size=6, weight="bold", role="ref")
sh.line("A", [(4.11, 1.32), (4.9, 1.32)], "A-C1-05", show_label=False); sh.t(4.95, 1.32, "to C1 return air", size=6, va="center", role="ref")
sh.sym("instrument", 3.25, 0.98, tag="TSH-C1-410", letters="TSH", loop="410"); sh.t(3.5, 0.98, "heat at hood", size=6, va="center", role="ref")
sh.sym("box", 6.55, 1.0, tag="WM-C1", tag_pos=None, w=1.15, h=0.3, label="WM-C1 water mist")
sh.sym("box", 7.85, 1.0, tag="K-GAL-C1", tag_pos=None, w=0.95, h=0.3, label="K-GAL-C1")
sh.sym("box", 9.2, 1.0, tag="PFE-C1-02", tag_pos=None, w=1.1, h=0.3, label="PFE-C1-02"); sh.sym("box", 10.2, 1.0, tag="CS-C1", tag_pos=None, w=0.6, h=0.3, label="CS-C1"); sh.sym("box", 5.45, 0.98, tag="HWS-C1", tag_pos=None, w=0.6, h=0.26, label="HWS-C1")
sh.sym("instrument", 8.9, 7.13, tag="AT-C1-428", letters="AT", loop="428"); sh.sym("instrument", 8.9, 6.6, tag="AT-C1-429", letters="AT", loop="429"); sh.sym("instrument", 8.4, 6.15, tag="AT-C1-427", letters="AT", loop="427"); sh.t(8.18, 6.2, "O2, room", size=6, ha="right", va="center", role="ref")
sh.t(0.7, 0.66, "Smoke in C1 (AT-C1-407) or heat at the hood (TSH-C1-410) makes SIS-01 open K-GAL-C1 (cooking power off), close DMP-C1-02 and release fixed fine water mist WM-C1 over the cooking line (SF-20).", size=6, role="ref"); sh.t(0.7, 0.52, "Hob and oven: only units qualified for 34% O2, with pan or cavity temperature limits and over-temperature cutouts. Flour dust kept below 0.2 mg/m3 (enclosed mill EN-C1-02).", size=6, role="ref")
save(sh, "D-500_Commons_process_PID", holdpos=(11.0, yn - 0.3), holdw=[0.6, 4.4, 0.7], keypos=(0.45, 2.75), keycols=3, keycolw=3.4)
exec(open("d501_section_gx.py").read())

# ---------------- D-600 ----------------
sh = S("D-600"); head(sh, "Safety functions: what each one senses, when it acts, what it does and how it fails. SIS-01 is a hardwired layer with its own sensors, independent of CTL-Gn software.")
SF = [("SF-01", "O2 high (fire risk)", "AT-Gn-108, AT-Gn-143, AT-Gn-144 voted", "O2 high-high (percent or ppO2)", "open K-LED-Gn and K-LED2-Gn", "SIS-01", "lights off"),
      ("SF-02", "CO2 high for crew", "AT-Gn-111, -153, -154 (2 of 3)", "CO2 high-high", "close XV-CO2-Gn", "SIS-01", "FC"),
      ("SF-03", "Overheating", "LS-Gn-305, LS-Gn-315, TT-Gn-110", "level low-low; temp. high-high", "open K-LED-Gn and K-SHD-Gn", "SIS-01", "lights off, shed"),
      ("SF-04", "Smoke spread (module)", "AT-Gn-109", "smoke in return duct", "dampers, duct valves shut; fans, lights, heaters off", "SIS-01", "FC"),
      ("SF-05", "Loss of coolant flow", "FS-Gn-307, FS-Gn-317", "half-loop flow low-low", "as SF-03 (lights off, shed)", "SIS-01", "lights off, shed"),
      ("SF-06", "Bioreactor pressure", "PT-C1-401", "pressure high", "stop BR-C1 feed and agitation", "SIS-01", "stops"),
      ("SF-07", "CO from thermal step", "AT-C1-403, AT-C1-422, AT-C1-423", "CO or sulfur dioxide high", "trip TOX-C1; close DMP-C1-01, open XV-C1-424", "SIS-01", "trips"),
      ("SF-08", "Mill dust", "FS-C1-406", "extraction not proven", "block or stop ML-C1", "SIS-01", "blocked"),
      ("SF-09", "Arc fault", "AFD at feeders and LED branches", "arc detected", "trip feeder or branch", "relay", "trips"),
      ("SF-10", "Insulation fault", "IMD-MDP-01, GFP-Gn", "insulation low; wet-zone fault", "alarm; GFP-Gn trips wet-zone circuit", "relay", "trips"),
      ("SF-11", "Failed analyzer", "paired O2 and CO2 analyzers", "pair disagrees", "alarm ANN-01", "CTL-Gn", "alarm"),
      ("SF-12", "Freezing", "TT-Gn-104", "room temp. low", "HTR-Gn on (both essential buses)", "CTL-Gn", "heater on A and B"),
      ("SF-13", "Water running out", "FT-Gn-206, PT-SP-209, LT-SP-207", "recovery or header low", "P-CD-Gn standby; LCV-Gn-205", "CTL-Gn", "alarm"),
      ("SF-14", "Decompression", "PT-Gn-114, PT-C1-409, spine PTs", "pressure falling", "alarm; close that volume's duct valves", "SIS-01", "close"),
      ("SF-15", "Low O2 for crew (spine)", "AT-SP-101", "O2 low in spine", "alarm ANN-01", "SIS-01", "alarm"),
      ("SF-16", "CO in commons", "AT-C1-404", "CO high in room", "alarm ANN-01; leave C1", "SIS-01", "alarm"),
      ("SF-17", "Solar storm", "storm alert (habitat)", "alert received", "no entry to G1 to G4; egress (D-700)", "procedure", "not applicable"),
      ("SF-18", "Low O2 in a module", "AT-Gn-108, -143, -144 (2 of 3)", "O2 low", "alarm ANN-01", "SIS-01", "alarm"),
      ("SF-19", "Bioreactor gas", "AT-C1-402, O2 AT-C1-430 and AT-C1-431", "CH4 or H2S high, or O2 in gas", "stop feed and agitation, close XV-OG-C1, CO2 purge; alarm", "SIS-01", "stops"),
      ("SF-20", "Fire in commons", "AT-C1-407, TSH-C1-410", "smoke in C1", "trip TOX-C1, K-GAL-C1, K-MC-C1, ML-C1; ducts shut; WM-C1", "SIS-01", "FC"),
      ("SF-21", "Fire in spine", "AT-SP-102, AT-SP-103, AT-SP-104", "smoke in a segment", "close dampers, duct valves; mist WM-SP", "SIS-01", "FC"),
      ("SF-22", "Dosing fault", "AT-Gn-208", "EC high-high", "stop P-DOS-Gn", "SIS-01", "stops"),
      ("SF-23", "O2 rising", "AT-Gn-101", "O2 above set point", "dim LED-Gn", "CTL-Gn", "last level"),
      ("SF-24", "Controller failure", "WDT-Gn", "CTL-Gn stops or out of limits", "DFR-Gn runs fans and pumps; lights off; alarm", "WDT relay", "fans, pumps on"),
      ("SF-25", "Smoke in shared return", "AT-SP-105, AT-SP-159", "smoke in A-SP-02", "one: DMP-SP-04, XV-SP-14, HT-SP-01; both: room dampers", "SIS-01", "FC"),
      ("SF-26", "Coolant sink lost", "TS-Gn-308 and TS-Gn-318", "both outlets high (one: SF-03)", "shed own module; own TCV-Gn-321 open; TCS-EM full", "SIS-01", "shed; TCV FO"),
      ("SF-27", "Emergency sink not ready", "FS-EM-501, LS-EM-504", "standby flow or level low", "alarm ANN-01", "SIS-01", "alarm"),
      ("SF-28", "Enclosure not below room", "PDT-C1-408", "dp across EN-C1-01 low", "trip TOX-C1; close XV-OG-C1; alarm", "SIS-01", "trips"),
      ("SF-29", "Overheating (diverse cut)", "TSH-Gn-134", "room temp. above SF-03 trip", "shunt-trip normal feeder (lights off)", "own switch", "lights off"),
      ("SF-30", "Line or tank freezing", "TSL-Gn-340", "line temp. low", "HTT-Gn on (both essential buses)", "own switch", "heat on A and B"),
      ("SF-31", "Freezing, no power at all", "FPV-NS-Gn, FPV-CD-Gn", "water near freezing", "drain lines to their tanks (VB-CD-Gn vents)", "self-acting", "no power used"),
      ("SF-32", "Crops chilled, no power", "TSL-Gn-350", "room below set point", "MVV-Gn-ME and MVV-Gn-OX open; BNR-Gn fires (D-340)", "self-acting", "no power used"),
      ("SF-33", "Heater gas fire or leak", "TE-Gn-351; EFV-OX-Gn, EFV-ME-Gn", "flame lost; line flow excess", "MVV-Gn-ME, MVV-Gn-OX close; EFVs shut the line", "self-acting", "gas off"),
      ("SF-34", "Heater gas in module", "AT-Gn-352", "CO or CH4 high", "alarm ANN-01; crew pull HS-Gn-353 (gas off)", "SIS-01", "alarm")]
SF.append(("SF-46", "O2 low for crew", "AT-Gn-108 set, SP-101, C1-427", "O2 low", "close XV-CO2-Gn, XV-CO2-SP, XV-IN-C1; alarm", "SIS-01", "close"))
SF.append(("SF-45", "C1 room CO2 high", "AT-C1-425", "CO2 above its trip (D-612)", "close XV-IN-C1 and CO2-C1-01; full C1 air exchange; alarm", "SIS-01", "close"))
SF.append(("SF-35", "Spine segment leak", "PT-SP-106 to PT-SP-108", "pressure falling fast", "close spine duct valves; alarm; HT-SP-01 after delay", "SIS-01", "close"))
_CALC = {"SF-01", "SF-02", "SF-03", "SF-45", "SF-46", "SF-05", "SF-06", "SF-07", "SF-12", "SF-16", "SF-19", "SF-26", "SF-27", "SF-28", "SF-34"}  # R-03 C2 rule (R03_C2_C7_evidence_labels.md): trip value computed by E-192 and drawn on D-612
SFE = [r + ("calculated" if r[0] in _CALC else "specified",) for r in SF]
y = sh.table(0.45, 9.85, ["Function", "Hazard", "Sensor or source", "Acts on", "Action", "Layer", "On failure", "Evidence"], SFE, [0.6, 1.4, 1.81, 1.45, 2.62, 0.65, 0.92, 0.62], size=6.2, rowh=0.163, title="Cause and effect matrix (Gn = each growth module G1 to G4)")
resolved_hold(sh, "Alarm and trip set points (O2, CO2, temperature, smoke)", "OI-103", "(E-192, DR-75): see D-612"); sh.t(0.45, y - 0.2, "Set points: D-612 (E-192, E-483); AT-Gn-108 set = AT-Gn-108, -143, -144, 2 of 3; SF-36 to SF-41 detail on D-610 and D-620; SF-47 to SF-55 on D-413; SF-56 and SF-57 on D-515; SF-58 on D-420.", size=6, role="ref", va="center", src=["E-192"]); sh.t(0.45, y - 0.34, "Evidence (R-03 C2): specified = drawn, no value derived; calculated = trip value derived on D-612 (E-192, E-483). None reviewed by a person, tested or qualified yet (DR-25); automated checks do not count.", size=6, role="ref", va="center", src=["E-192"])
# architecture
ya = y - 0.5; sh.t(0.45, ya, "Layers (independent)", size=8, weight="bold", role="ref")
sh.sym("box", 1.6, ya - 0.6, tag="CTL-Gn", tag_pos=None, w=1.6, h=0.5, ref=True, allow_text_over=True); sh.t(1.6, ya - 0.57, "CTL-Gn normal control", size=6.5, ha="center", weight="bold", role="tag", in_symbol=True); sh.t(1.6, ya - 0.73, "software; AT-101 to TCV-107", size=6, ha="center", role="ref", in_symbol=True)
sh.sym("box", 4.2, ya - 0.6, tag="SIS-01", tag_pos=None, w=1.8, h=0.5, allow_text_over=True); sh.t(4.2, ya - 0.57, "SIS-01 safety layer", size=6.5, ha="center", weight="bold", role="tag", in_symbol=True); sh.t(4.2, ya - 0.73, "hardwired; own sensors", size=6, ha="center", role="ref", in_symbol=True)
sh.sym("box", 6.9, ya - 0.6, tag="ANN-01", tag_pos=None, w=1.6, h=0.5, ref=True, allow_text_over=True); sh.t(6.9, ya - 0.57, "ANN-01 annunciator", size=6.5, ha="center", weight="bold", role="tag", in_symbol=True); sh.t(6.9, ya - 0.73, "alarm panel (D-700)", size=6, ha="center", role="ref", in_symbol=True)
sh.line("SIG", [(2.4, ya - 0.6), (3.3, ya - 0.6)], arrow=False); sh.line("SIG", [(5.1, ya - 0.6), (6.1, ya - 0.6)], arrow=False)
sh.t(2.85, ya - 0.53, "status only", size=6, ha="center", role="ref")
sh.hold(4.2, ya - 1.05, "SIS-01 board feeders and cable separation (two boards, D-210)", "OI-165", ha="center")
CV = [("Fire spreads", "AFD, SF-36 smoke trip, WM-Gn mist, HT-Gn-01", "AFD; SF-36 trip"), ("Arc fault", "AFD, AFD-Gn-BR, driver cutouts, GFP-Gn trip, IMD per panel", "AFD-Gn-BR; GFP-Gn"), ("O2 high", "AT-Gn-101 (dim), SF-01 voted lights off, SF-44 spine", "SF-01 two contactors; SF-44"),
      ("O2 low for crew", "SF-46 gas shutoff, RO-CO2-Gn cap; PBA-Gn, FER-Gn (emergency)", "SF-46; RO-CO2-Gn"), ("CO2 high", "FCV-Gn-106, XV-CO2-Gn (SF-02), RO-CO2-Gn cap", "RO-CO2-Gn; SF-02"), ("Water runs out", "FT-Gn-206, TK-W-RES", "TK-W-RES only (short)"),
      ("Overheating", "half loops, two fans, K-SHD-Gn, TSH-Gn-134, TCS-EM", "half loops; TCS-EM"), ("Decompression", "spine cover (OH-06), HT-Gn-01, duct valves (SF-14, SF-35)", "seated hatch; duct valves"), ("Solar storm", "unattended running, egress within limits (D-700)", "automation only (short)"),
      ("Bioreactor", "PSV-C1-01, O2 and gas analyzers (SF-19), AT-C1-412", "SF-19; PSV-C1-01"), ("Software fault", "SIS-01, hardwired relay path, WDT-Gn, DFR-Gn, paired analyzers", "relay path; WDT-Gn"), ("Crew trapped", "crossovers, refuges, FER-Gn, PBA-Gn; HT-SP-04 (OH-04)", "crossovers; HT-SP-04 (OH-04)"),
      ("CO", "EN-C1-01 below room pressure, AT-C1-403 trip, AT-C1-404", "EN-C1-01; AT-C1-403"), ("Dust", "inert AT-C1-418 (SF-42), EN-C1-02, MS-C1, ESS-C1-01, EIV-C1-01", "SF-42; ESS-C1-01"), ("Smoke spread", "segment hatches, dampers, duct valves (SF-04, SF-25)", "hatches; SF-25"),
      ("Heater gas fire", "CMB-Gn outside shell, MVV-Gn-ME/OX, EFV-OX-Gn, EFV-ME-Gn", "MVVs; EFVs")]
yc = sh.table(11.0, 9.85, ["Catastrophic hazard", "Controls drawn (food system scope)", "Engineered legs"], CV, [1.25, 2.95, 1.35], size=6.0, rowh=0.175, title="Catastrophic hazards (E-057) and their drawn controls")
yn = notes(sh, 11.0, yc - 0.35, [("Rev AC (E-081): SIS-01 common cause. Each catastrophic hazard function also has a hardwired relay path from its voted sensor contacts to its final element that bypasses SIS-01 logic; boards are radiation-tolerant with watchdogs.", ["E-081"]),
  ("SIS-01 uses its own sensors and logic, separate from CTL-Gn. Where both act on one device (dampers DMP-Gn-01 and DMP-Gn-02, fans FN-Gn-A and FN-Gn-B, pump P-DOS-Gn) SIS-01 trips by removing actuator power through its own relay, which CTL-Gn cannot override, so one software or sensor fault cannot both cause a hazard and defeat its protection (E-057, software fault hazard).", ["E-057"]),
  ("Rev AE: last column counts engineered legs only, as D-610 defines them. Water running out and solar storm have one leg each; both are on the human review list.", ["E-083"]),
  ("Final elements fail to the safe state: XV-CO2-Gn, DMP-Gn-01, DMP-Gn-02, DMP-C1-01 and DMP-SP-01 to DMP-SP-07 fail closed (FC); K-LED-Gn and K-SHD-Gn open (lights off, load shed); TCV-Gn-107 and TCV-Gn-117 fail open (FO, full cooling); the emergency radiator bypass TCV-EM-506 fails closed (FC, all flow through HX-EM-01, D-330).", []),
  ("SF-03: each module has two coolant half loops, each sized for half the module peak heat. On loss of one, lights off and load shed leave " + _R600[0] + " kW against " + _R600[1] + " kW of remaining capacity (D-320, E-485). Lights off alone would leave " + _R600[2] + " kW, about equal to one half loop, with no margin, so load shed is part of the action (E-062). If the habitat loop itself is lost, SF-26 puts the survival heat on the food system's own emergency loop TCS-EM (D-330, E-064).", ["E-062", "E-064"]),
  ("SIS-01 is one logical system with a separate logic channel per module; common-cause failure between channels is held: " + sh.hold_label("SIS-01 channel separation and common-cause failure", "OI-103") + ". No function needs cross-module logic: SF-26 trips each module on its own sensors; any channel may start the TCS-EM pumps (a false start is safe). Smoke path of note 1: D-622.", ["E-543"]),
  ("SF-14 senses decompression in each module (PT-Gn-114), the commons (PT-C1-409) and each spine segment (PT-SP-106 to PT-SP-108). Crew close module hatches; SIS-01 closes the duct isolation valves of that volume at once; spine segment hatches are normally closed and self-closing, and HT-SP-01 closes after the crew-clear delay (D-610).", []),
  ("Passive controls also count: pressure vessel shells SHL-Gn (D-400), normally closed self-closing hatches HT-Gn-01, enclosures EN-C1-01 and EN-C1-02, relief valve PSV-C1-01, trace contaminant filters F-TC-Gn and UV-CD-Gn.", []),
  ("Material flammability screening at the cabin O2 level applies to everything in the modules.", ["REQ-011"])], w=5.6)
sh.t(11.0, yn - 0.05, "Portable mist extinguishers PFE at every exit; fixed mist in every module, spine segment and the galley (D-620).", size=6.0, role="ref", va="center")
save(sh, "D-600_Safety_functions", holdpos=(4.3, 1.75), holdw=[0.6, 4.4, 0.7], keypos=(0.45, 2.0), keycols=1)


# ---------------- D-610 ----------------
_E73N = json.load(open("../E378/new/E073/e073_escape_gas_out.json"))["options"]["36% O2 60 min"]["cases"]; _E71N = json.load(open("../E378/new/sb/E071/e071_safety_out.json"))["escape"]   # E-378: route 23.7 min (current room)
sh = S("D-610"); head(sh, "Safety requirements that the P&IDs rely on: escape breathing gas, safety-layer integrity, planning set points, habitat interface requirements, batteries and maintenance safety (E-073).")
_E217 = json.load(open("../E217/results_E217.json"))   # E-365 (OI-495): oxygen balance, bigger crop plan
_o2rows = [("Crop O2 produced", f2(TOTP["o2_kg_d"]), "kg/d"), ("Crew O2 use", "13.4", "kg/d"), ("Habitat make-up, nominal (IR-10)", f"{_E217['P10']['full']['o2_makeup_kg_d']:.1f}", "kg/d"),
           ("Habitat make-up, worst room lost", f"{_E217['worst_E199_basis_P10']:.1f}", "kg/d"), ("Habitat supply limit", "10", "kg/d"),
           ("Peak O2 to remove, net of crew and residue (IR-01; limit 0.1)", f"{_E217['P10']['full']['peak_removal_kg_h']:.3f}", "kg/h"), ("Peak habitat O2 supply (IR-10)", f"{_E217['P10']['full']['peak_supply_kg_h']:.2f}", "kg/h")]
sh.table(11.0, 4.3, ["Oxygen, bigger crop plan", "Value", "Unit"], _o2rows, [3.3, 0.7, 0.55], src_rows=[["E-340"], ["C-120"], ["E-217"], ["E-217", "E-199"], ["DR-78"], ["E-217"], ["E-217"]], size=6.2, title="Oxygen balance (whole base, bigger crop plan; E-217)")
EG = json.load(open("../E378/new/E073/e073_escape_gas_out.json")); _o = EG["options"]
_r = []
for _n, _lab in (("air 30 min", "Air 30 min set (rejected: low oxygen)"), ("air 60 min", "Air 60 min set (rejected: low oxygen)"), ("36% O2 60 min", "EAN36 60 min set (adopted, PBA-Gn, CYL-SP)"), ("40% O2 60 min", "40% O2 60 min set (meets; more fire risk)")):
    _c = _o[_n]["cases"]; _r.append((_lab, f1(_c["A"]["pio2"]), f1(_c["B"]["pio2"]), f1(_c["A"]["duration_min"]), f1(_c["B"]["duration_min"]), f2(_c["A"]["margin"]), f2(_c["B"]["margin"])))
y = sh.table(0.45, 9.85, ["Escape set (supplied gas)", "PIO2 A (mmHg)", "PIO2 B (mmHg)", "Time A (min)", "Time B (min)", "Margin A", "Margin B"], _r, [3.0, 1.05, 1.05, 0.95, 0.95, 0.7, 0.7], src_rows=[["E-073", "E-378"]] * 4, size=6.2, rowh=0.175, title="Escape breathing gas at cabin pressure (need: PIO2 at least 128 mmHg and margin at least 1.5 on the 23.7 min route, D-700)")
sh.t(0.45, y - 0.12, "Margin = duration at 80 L/min escape breathing and cabin pressure / longest fire-case route. Filtering escape respirators FER-Gn (90 min) breathe cabin air and need no gas.", size=6, role="ref")
_i = [("Catastrophic: SF-01, SF-02, SF-04, SF-07, SF-14, SF-19 to SF-21, SF-25, SF-26, SF-28, SF-35, SF-36, SF-38 to SF-42, SF-44 to SF-46", "integrity level 2 equivalent", "0.001 to 0.01", "6 months"),
      ("Catastrophic, by relay outside SIS-01: SF-09 (arc fault), SF-10 (ground fault), SF-24 (controller watchdog)", "integrity level 2 equivalent", "0.001 to 0.01", "6 months"),
      ("Critical hazard functions: all other SIS-01 rows", "integrity level 1 equivalent", "0.01 to 0.1", "12 months"),
      ("Self-acting functions: SF-31 to SF-33, SF-37", "type test plus function test", "not applicable", "12 months")]
y = sh.table(0.45, y - 0.45, ["Safety functions", "Target", "Failure on demand (average)", "Proof test"], _i, [5.75, 1.6, 1.6, 0.85], src_rows=[["E-073", "E-476"]] * 2 + [["E-073"]] * 2, size=6.2, rowh=0.175, title="Safety-layer integrity targets (IEC 61511 bands; proof tests sit inside the maintenance hours)")
resolved_hold(sh, "Alarm and trip set points (O2, CO2, temperature, smoke)", "OI-103", "(E-192, DR-75): see D-612"); sh.t(0.45, y - 0.3, "Set points: on D-612 (E-192, DR-75), replacing the E-073 planning values.", size=7, weight="bold", role="ref", src=["E-192"]); y = y - 0.3
_f = [("IR-01", "Habitat O2 removal at least 0.1 kg/h, the hourly surplus with the DR-82 light schedule plus margin (E-204); the habitat sends an O2-high signal to SIS-01 (new input) that cuts crop lights in every module", "SA-056"),
      ("IR-02", "Second connector enters a habitat volume separate from the main connector and leads to the storm shelter; until built, a segment 1 fire credits only the module refuges (KIT-CO2) for every module", "SA-027"),
      ("IR-03", "Two independent habitat backup sources for ESB-01 and ESB-02", "OI-165"), ("IR-04", "No bioreactor off-gas to the habitat: H2S scrubbed and methane oxidized in C1 (E-074)", "SA-049"), ("IR-05", "Habitat safe haven for 15 crew with 7 d of CO2 removal; module refuges (24 h kits) are interim", "SA-027"), ("IR-07", "Habitat ECLSS removes CO2 and trace contaminants from C1 cabin air returned in A-SP-02 (D-500)", "E-081"), ("IR-06", "Habitat thermal loop fluid non-toxic, and run below the food-system module loop pressure at every plate exchanger (D-320)", "E-080"), ("IR-08", "Habitat ECLSS returns all CO2 it removes to SK-CO2-HAB; store at least 370 kg usable (14 d for crops and mill, E-487), delivering 3.7 kg/h; surplus about 5 kg/d vented or used by the habitat", "DR-74"), ("IR-09", "Habitat thermal loop takes the commons fan coil FCU-C1 on CW-C1-03 / CW-C1-04, about 17 kW at the cooking peak and 5 kW on average (E-490); habitat air supplies 300 m3/h to C1, 670 during meals (DR-94)", "E-191"), ("IR-10", "Habitat supplies O2 makeup up to 10 kg/d: about 4.7 kg/d every day (hourly peak about 0.50 kg/h), up to about 9.4 kg/d with one growth room lost (E-217); it still removes the light-period surplus (IR-01)", "E-217"), ("IR-11", "Habitat protects its own water in each module exchanger HX-CW-Gn from freezing with no power (drain or freeze-tolerant fluid)", "E-196"), ("IR-12", "Habitat takes up to about 66 kg/d more water vapour in the commons exhaust A-C1-01, for up to 30 d while the digester BR-C1 is down (DR-81)", "E-203"), ("IR-13", "Habitat supplies W-SP-01, 231 to 284 kg/d (up to 485, E-488), 100 to 300 kPa above cabin; takes back up to 149 L/d galley water (201 until HOLD 146 clears), 83 kg/d C1 condensate; states biocide and top level", "E-206"), ("IR-14", "Cargo (by others): about 378 to 757 kg of nutrient salts and nitric acid per crew rotation, about 1.1 to 2.2 t over 500 d (E-217)", "E-217"), ("IR-P1", "Phase 1 (DR-84: G1, G2 and C1, 4 to 6 crew): O2 makeup 0.3 to 2.1 kg/d, up to 4.0 kg/d with one room lost; O2 removal about 0.05 kg/h, within IR-01", "E-211"), ("IR-P2", "Phase 1: water 53 to 68 kg/d (up to 113 kg/d), wastewater 26 to 40 L/d; vapour 24 kg/d (IR-12); CO2 store 114 kg; nutrients 143 to 287 kg per rotation; safe haven 4 to 6 crew (residue water, C1 CO2: OI-593)", "E-211")]
y = sh.table(0.45, y - 0.45, ["Interface", "Requirement on the habitat (by others)", "Action"], _f, [0.6, 9.0, 0.8], src_rows=[["E-073", "E-204"]] + [["E-073"]] * 4 + [["E-081"], ["E-080"], ["E-190", "DR-74", "E-217"], ["E-191"], ["E-217", "E-199"], ["E-196"], ["E-203", "E-217"], ["E-206", "E-217"], ["E-217"], ["E-211", "DR-84", "E-217"], ["E-211", "DR-84", "E-217"]], size=6.0, rowh=0.155, title="Interface requirements to the habitat")
_m = [("Ride-through units RT-ESB-01, RT-ESB-02", "lithium iron phosphate cells, cell fusing, each in a vented fire-rated enclosure EN-RT-01, EN-RT-02 venting outside,"), ("", "cell temperature to SIS-01 (SF-41); in separate bays EB-01 and EB-02 (D-620)"),
      ("Electrical work", "lockable isolator ISO-Gn-LED per rack section opens the LED feed (normal section, D-200); K-LED-Gn cannot reclose while a lock is on;"), ("", "essential-bus loads lock off at both sources and at the RT-ESB-01 and RT-ESB-02 battery isolators; test for dead"),
      ("Bioreactor cleanout", "permit: stop feed, purge BR-C1 with nitrogen (never cabin air) through PG-C1-01 to OG-C1-09, gas test (O2, CO2, CH4, H2S), work gas set, second person outside;"), ("", "room ventilated, never sealed; personal H2S and O2 monitor; no one enters the vessel (tools from outside)"),
      ("Meals in C1", "two sittings of at most 8 crew (full-crew gatherings in the habitat); 15 FER and 15 PBA at the C1 exits; no mill, thermal step or bioreactor work during meals"), ("Escape gas equipment", "EAN36 sets, cylinders, regulators and the fill station are oxygen-service cleaned with oxygen-compatible materials (over 23.5% O2)")]
y = sh.table(0.45, y - 0.45, ["Item", "Requirement"], _m, [2.2, 8.2], src_rows=[["E-073"]] * 8, size=6.2, rowh=0.175, title="Batteries, maintenance and occupancy")
_oh = [("OH-01", "Fire behaviour of materials, wiring and batteries at 56.5 kPa and 34 to 36% O2", "TP-01, TP-02, TP-04, TP-06, TP-08 pass (D-611)"), ("OH-02", "Flame spread in dry ripe wheat and straw at 34% O2", "TP-01 biomass test and the harvest and storage rule it sets"),
       ("OH-03", "Habitat removes the crop O2 surplus", "interface IR-01 agreed with the habitat"), ("OH-04", "Second connector built into a separate habitat volume", "interface IR-02 built and tested"), ("OH-05", "Flour dust ignition and explosion at 34% O2; first milling", "TP-03 passes"), ("OH-06", "Spine design hole no larger than 10 mm under its cover", "TP-09 passes")]
y = sh.table(0.45, y - 0.45, ["Hold", "No crew occupancy until cleared", "Cleared by"], _oh, [0.7, 5.2, 4.5], src_rows=[["E-077"]] * 4 + [["E-080"], ["E-081"]], size=6.2, rowh=0.175, title="Occupancy hold points (DR-22)")
yn = notes(sh, 11.0, 9.85, [("Failure tolerance (NASA human rating): every catastrophic hazard is at least single failure tolerant, two where the hazard analysis finds it credible; emergency systems (mist, masks, refuge) are layers of protection, not legs of failure tolerance.", ["E-074"]),
  ("Supplied air is unusable at these cabins: at 56.5 kPa air gives an inspired O2 of 79.1 mmHg, about the 4,600 m altitude level. Escape sets and caches are filled with EAN36 (36% O2), which meets the cabin baseline at both cases and stays within the 40% O2 limit of common breathing-gas practice.", ["E-073"]),
  ("Gas is used at cabin pressure, so a 60 min set (rated at 40 L/min near sea level) lasts about " + f"{_E73N['A']['duration_min']:.1f}" + " min (case A) and " + f"{_E73N['B']['duration_min']:.1f}" + " min (case B) at 80 L/min: " + f"{_E73N['A']['margin']:.2f}" + " and " + f"{_E73N['B']['margin']:.2f}" + " times the longest route with no cylinder swap. The spine caches CYL-SP are extra margin.", ["E-073", "E-378"]),
  ("E-071 computed set duration at sea-level pressure; at cabin pressure every set lasts longer, but the 25 min floor still gave less than one route (22.4 min, case A).", ["E-073"]),
  ("Integrity bands follow the IEC process-industry safety standard (level 2 means average failure on demand between one in a hundred and one in a thousand). Targets follow hazard severity: every function D-600 credits as an engineered leg against a catastrophic hazard is level 2 (Rev FS, E-476). These are targets; verification by failure-rate analysis is held with the set points.", ["E-073", "E-476"]),
  ("Set points on D-612 are derived from normal running, sensor error and limits (E-192); case B values, smoke sensitivity and test data are still held there.", ["E-192"])], w=5.6)
save(sh, "D-610_Safety_requirements", holdpos=(11.0, yn - 0.3), holdw=[0.6, 4.4, 0.7], keypos=(0.45, 1.2), keycols=1)

# ---------------- D-611 ----------------
sh = S("D-611"); head(sh, "Design basis from the E-074 research: materials and fire at 36% O2, pressure shell and hatches, depressurization, process safety, and the enriched-oxygen test plan. Values marked planning are estimates.")
_a = [("Nonmetallic materials", "NASA-STD-6001 Test 1 maximum oxygen concentration at least 36% at 56.5 kPa, tested at 37% (screen to 40% near O2 sources), or metal-enclosed and vented (NASA configuration analysis)"),
      ("Crop hardware", "LED fixtures in metal housings, drivers in closed aluminum boxes; metal trays; mineral grow media; dry residue and straw in closed metal bins"),
      ("Wire insulation", "NASA-STD-6001 Test 4 at 36% O2; insulation and tapes replaced where they fail (NASA list)"),
      ("Fire detection", "own power, independent of other caution and warning; annunciates its own failure; manual alarm at each hatch"),
      ("Suppression", "fine water mist (mean droplet about 0.03 mm, the size proven at 34% O2); no CO2 or inert-gas discharge where crew wear filtering masks")]
y = sh.table(0.45, 9.85, ["Item", "Requirement (fire and materials)"], _a, [2.0, 8.4], src_rows=[["E-074"]] * 5, size=6.2, rowh=0.175, title="Materials and fire at the 36% O2 design point (NASA found 70% of subsystems need material changes at 34% O2)")
_b = [("Micrometeoroids, ejecta", "regolith cover at least 0.5 m or a Whipple shield on every shell; no penetration at least 0.99 for the mission; landing pads at least 1 km away (planning)"), ("Pressure shells", "yield 1.65, ultimate 2.0, proof 1.5 times the maximum design pressure; negative 1.5 (2.0 by analysis); fracture critical, damage tolerant, leak before burst; every shell proof tested"),
      ("Maximum design pressure", "75.0 kPa planning: case B 66.2 kPa plus regulator band plus two credible failures; ultimate 150.0 kPa, proof 112.5 kPa; relief lifts below it (73.0 kPa)"),
      ("Relief", "two independent relief valves per vessel, each on its own car-sealed-open isolation valve with position on ANN-01; outlets heated and screened"), ("", "negative pressure relief between volumes that can be pumped down"),
      ("Hatches", "plug door seated by spine pressure; MPEV-Gn-01 sized to equalize against the 100 mm hole; pressure display both sides, window, seal-break assist; closes within 1 min"),
      ("Depressurization", "reserve time from the pressure rate on corridor and C1 panels; manual gauge and printed reserve-time card at each hatch;"), ("", "at the 0.5 kPa pressure-fall alarm: put on EAN36 sets, leave, and shut the hatch behind you (DR-93); do not wait for the reserve time to run down"),
      ("Escape gas", "EAN36 sets are for smoke, CO2, low O2 and leaving a leaking room (DR-93). They are not pressure suits: they buy time to leave, never time to stay or search"), ("Second connector", "food-system scope: spine-size vessel, same shell basis, hatch HT-SP-04 at the spine and a hatch into a habitat volume separate from the main connector (IR-02)"), ("Re-entry", "panel HP-Gn-01 shows module pressure, O2, CO2, CO, hydrogen cyanide, HCl and ethylene; enter without breathing sets only below the"), ("", "7-day limits of JSC-20584 (CO 55 ppm, hydrogen cyanide 1 ppm, HCl 1 ppm); until then the module cleans its own air with dampers shut, never into spine or habitat"), ("Lookout window", "WIN-C1-01 in the far head of C1 (DR-27): space station cupola pattern, each pane stack debris, two pressure, scratch; window heaters;"), ("", "outside shutters closed in dust storms, impact warnings and solar storms; crew time at the window 1 h per sol on average")]
y = sh.table(0.45, y - 0.45, ["Item", "Requirement (structure, hatches, depressurization)"], _b, [2.0, 8.4], src_rows=[["E-080"]] + [["E-074"]] * 6 + [["DR-93", "E-475"]] * 2 + [["E-074"]] + [["E-074", "E-076"]] * 2 + [["E-084"]] * 2, size=6.2, rowh=0.175, title="Pressure shell, hatches and depressurization (NASA-STD-5001B, NASA-STD-5019A, NASA-STD-3001)")
_V = E475  # E-476: every time below is read from the E-475 result file
_tr = [(lab, T475[f"{d}mm_growth_room"], T475[f"{d}mm_commons"], T475[f"{d}mm_system"], T475[f"{d}mm_segment"] + tail) for lab, d, tail in (("10 mm hole (spine design, OH-06)", 10, ": sets on at the alarm"), ("25 mm hole", 25, ": leave at once"), ("100 mm hole (beyond design)", 100, ": leave at once"))]
_tr.append(("Rule (DR-93)", "at the 0.5 kPa fall alarm,", "put on EAN36 sets, leave,", "and shut the hatch behind you;", "no set: out before 100 mmHg"))
y = sh.table(0.45, y - 0.45, ["Hole", "Growth room, 520 to 743 m3", "Commons C1, 488 to 697 m3", "Whole base, hatches open, 2,732 to 3,903 m3", "Spine segment, 78 m3"], _tr, [2.05, 1.85, 1.85, 2.6, 2.05], src_rows=[["E-475"]] * 3 + [["DR-93"]], size=6.2, rowh=0.175, title="Minutes to the 100 mmHg escape floor (inspired O2, 34% O2; range over hole shape, heat transfer and air volume; Rev FS)")
_c = [("Mill", "inerted with CO2 to at most 9% O2 (wheat flour limit about 11%, minus 2 points); O2 monitor AT-C1-418 and hardwired trip;"), ("", "unoccupied and door interlocked while running; first milling only after TP-03 (OH-05); window rated for the explosion pressure"), ("Mill casing", "pressure-shock-resistant casing and ducts with fast isolation; no explosion venting inside the habitat"),
      ("Dust control", "bond and ground all metal, conductive floor and footwear, no plastic chutes, dust layers below 0.8 mm, metal-bodied high-efficiency vacuum"),
      ("Bioreactor", "vessel slightly above its containment EN-C1-03 under a CO2 blanket (XV-BL-C1), so air cannot get in; EN-C1-03 held below room pressure"), ("", "and drawn through flame arrestor FA-C1-02 to the TOX-C1 burner, so leaks cannot reach the room; off-gas scrubbed (SCR-C1) and oxidized in TOX-C1 (D-500)"), ("C1 room gas", "methane alarm and trip at 10% and 20% of the lower flammable limit; H2S at 1 ppm and 5 ppm (SF-43)"),
      ("Mushroom room", "own activated carbon and HEPA return for spores and odour; CO2 monitoring"),
      ("Nutrient loops", "one loop per module with disinfection and dump-and-sterilize; no shared nutrient tanks between modules"),
      ("Produce", "sanitizing station in C1; microbial sampling against the NASA yeast and mold limit; limit repeated cut-and-come-again harvests"),
      ("Food hazard plan", "hazard analysis for every dish; cold store CS-C1 with temperature alarm; hand-wash HWS-C1; nutrient pathogen tests; ill crew do not handle food"), ("Crop food safety", "potatoes stored dark and cool, green tubers discarded; dry beans soaked and pressure-cooked (water boils near 84 degC"), ("", "at cabin pressure, too cool to destroy lectins); peanut and wheat labelled as allergens"), ("", "potato lots at most 15 mg/kg glycoalkaloids as eaten; lettuce at most 2400 mg/kg nitrate (E-084)"), ("Crop fire load", "LED bars at least 0.3 m above the canopy; dry ripe wheat harvested before full-power light runs; straw in closed metal bins"), ("Gas balance", "close the O2 and CO2 mass balance per module (slow drifts are the incidents seen in Biosphere 2 and the NASA chamber)"),
      ("Inert-gas spaces", "fixed O2 monitor, door interlock and lockout on the inert supply; alarm on O2 partial pressure, not percent"), ("Heater gas banks", "each bank split into groups A and B; oxygen in RVT-Gn-OX and methane in RVT-Gn-ME, open-topped regolith revetments beyond the vessel end"), ("", "(D-340, D-400); 1.5 m walls, at least 10 m from any shell, axes end-on (planning); gauges read and logged once a sol (DR-150), pressure-decay check monthly")]
y = sh.table(0.45, y - 0.45, ["Item", "Requirement (process, biology, maintenance)"], _c, [2.0, 8.4], src_rows=[["E-074"]] * 19, size=6.2, rowh=0.175, title="Process, biology and maintenance safety")
_t = [("TP-01", "Material flammability at 56.5 kPa and 37% O2 (NASA test point): biomass, straw, binder, LED lenses, wiring"), ("TP-02", "Water mist and smoke eater at 56.5 kPa above 34% O2, including partial gravity"),
      ("TP-03", "Flour dust ignition energy, explosion severity and limiting O2 at 36% O2 and 0.56 bar"), ("TP-04", "Battery single-cell thermal runaway propagation at 56.5 kPa and 36% O2"),
      ("TP-05", "Escape mask offgassing: how many masks each volume can hold"), ("TP-06", "Methane flammable range at 34% O2 and 56.5 kPa"), ("TP-07", "Produce microbiology on recycled water in this atmosphere"), ("TP-08", "dc arc detection at 160 V dc, 56.5 kPa, 34% O2; touch-safe arc-resistant connectors"), ("TP-09", "Impact test of the spine cover: largest penetration of the shell at the design threat"),
      ("TP-10", "Harvest motors, drives and cables run to fault (stall, overload, short) at 56.5 kPa and 37% O2"), ("TP-11", "Exposed nonmetals of moving machines: flammability near Moon gravity, or NASA lunar flight data")]
yt = sh.table(11.0, 9.85, ["Test", "Enriched-oxygen test (no public data; needed before design release)"], _t, [0.55, 5.0], src_rows=[["E-074", "E-142"]] + [["E-074"]] * 6 + [["E-080"], ["E-081"], ["E-142"], ["E-142"]], size=6.2, rowh=0.175, title="Enriched-oxygen test plan")
yn = notes(sh, 11.0, yt - 0.35, [("Sources are listed in the E-074 report: the NASA engineering and safety center study of the exploration atmosphere, NASA structural, fracture control and human-system standards and the fire technical brief, NASA gas exposure limits and battery safety requirements, fire codes for combustible dust, and results from NASA and analog plant facilities.", ["E-074"]),
  ("Planning estimates (not sourced requirements): maximum design pressure, depressurization times, mill inert limit margin. They hold until the tests and the structural design close them.", ["E-074"]),
  ("Escape times (E-475): the larger air volume is the vessel as drawn on D-400, the smaller takes off 30% for equipment, a planning rule nobody has measured. Air under the floor and above the ceiling only counts if it can reach the room ("  + sh.hold_label("Openings through floor and ceiling for air in a leak, 0.045 m2 or more per vessel (E-475)", "OI-574") + ").", ["E-475"]),
  ("A 100 mm hole can empty a room before crew reach the sets at the exit. What to do then is not decided (" + sh.hold_label("What crew do in a leak too fast to reach a breathing set: mask or hatch first (E-475)", "OI-573") + "). No escape has been drilled (DV-162).", ["E-475"]),
  ("Tests run at 37% O2 so NASA elevated-oxygen results can be reused. Some materials burn more easily near Moon gravity than on Earth, so an Earth pass is not enough for exposed parts of moving machines on the Moon (TP-11).", ["E-142"])], w=5.6)
save(sh, "D-611_Design_basis_test_plan", holdpos=(11.0, yn - 0.3), holdw=[0.6, 4.4, 0.7], keypos=(0.45, 1.2), keycols=1)
exec(open("d612_section_gn.py").read())

# ---------------- D-620 ----------------
sh = S("D-620"); head(sh, "Fire, pressure and explosion protection added in E-073: room smoke detection, fixed water mist, de-energize on fire, heater interlock, vessel relief, mill explosion protection, bioreactor relief to outside.")
bnd(sh, 0.6, 4.25, 5.7, 9.7); sh.t(0.7, 9.48, "Growth module GR-Gn (typical)", size=7, weight="bold", role="ref")
for _k, (_x, _lab) in enumerate(((1.3, "ceiling"), (2.5, "under racks"), (3.7, "LED drivers, D-426"))):
    sh.sym("instrument", _x, 8.9, tag=f"AT-Gn-36{_k + 1}", letters="AT", loop=f"36{_k + 1}"); sh.t(_x, 8.66, _lab, size=6, ha="center", va="top", role="ref")
sh.t(0.75, 8.35, "Area smoke detectors (work with fans stopped); two of three start SF-36", size=6, role="ref"); sh.sym("instrument", 4.9, 8.9, tag="AT-Gn-364", letters="AT", loop="364"); sh.t(4.9, 8.66, "CO rise", size=6, ha="center", va="top", role="ref")
sh.sym("box", 1.45, 4.75, tag="F-TC-Gn", tag_pos=None, w=1.45, h=0.28, label="F-TC-Gn ethylene filter", ref=True); sh.sym("instrument", 2.85, 4.75, tag="AT-Gn-139", letters="AT", loop="139"); sh.t(3.1, 4.75, "ethylene", size=6, va="center", role="ref")
sh.sym("box", 1.15, 7.35, tag="FL-WM-Gn", tag_pos="below", w=0.46, h=0.3, label="limiter"); sh.t(0.75, 7.80, "from TK-WM-1 and TK-WM-2 (D-621), two check valves", size=6, ha="left", role="ref", src=["E-541"])
sh.line("W", [(1.38, 7.35), (2.29, 7.35)], "W-Gn-21", label_pos=(1.84, 7.38), arrow=False); sh.sym("control_valve", 2.4, 7.35, tag="XV-WM-Gn", tag_pos=None); sh.t(2.4, 7.15, "XV-WM-Gn FO", size=6, weight="bold", ha="center", va="top", role="tag")
sh.line("W", [(2.51, 7.35), (3.4, 7.35)], "W-Gn-21", show_label=False); sh.sym("box", 4.2, 7.35, tag="WM-Gn", tag_pos=None, w=1.6, h=0.3, label="WM-Gn heat-released nozzles")
sh.t(0.75, 6.8, "Wet pipe: each nozzle opens on its own when heated (no power); XV-WM-Gn stays open, closed only for maintenance.", size=6, role="ref")
sh.sym("box", 1.4, 6.3, tag="HTR-Gn", tag_pos=None, w=0.8, h=0.3, ref=True, label="HTR-Gn"); sh.sym("instrument", 2.45, 6.3, tag="FS-Gn-135", letters="FS", loop="135"); sh.sym("instrument", 3.15, 6.3, tag="TSH-Gn-136", letters="TSH", loop="136")
sh.t(3.45, 6.38, "no airflow or element hot:", size=6, role="ref"); sh.t(3.45, 6.24, "K-HTR-Gn opens (SF-37)", size=6, role="ref"); sh.sym("box", 5.15, 5.97, tag="K-HTR-Gn", tag_pos=None, w=0.95, h=0.25, label="K-HTR-Gn")
sh.sym("psv", 1.0, 5.55, tag="PSV-Gn-02", tag_pos="right"); sh.sym("psv", 2.0, 5.55, tag="PSV-Gn-03", tag_pos="right"); [(sh.line("PC", [(_x, 5.44), (_x, 5.31)], arrow=False), sh.sym("valve", _x, 5.2, tag=f"HV-PSV-Gn-0{_n}", tag_pos=None, direction="down"), sh.t(_x + 0.14, 5.2, f"HV-PSV-Gn-0{_n}", size=6, weight="bold", va="center", role="tag")) for _x, _n in ((1.0, 2), (2.0, 3))]; sh.t(2.75, 5.55, "two reliefs (SF-40)", size=6, va="center", role="ref")
sh.sym("box", 4.6, 5.55, tag="ISO-Gn-LED", tag_pos=None, w=1.4, h=0.3, label="ISO-Gn-LED lock-off")
bnd(sh, 6.0, 7.6, 10.5, 9.7); sh.t(6.1, 9.48, "Spine SP (segments 1 to 3)", size=7, weight="bold", role="ref")
sh.sym("tank", 6.5, 8.6, tag="TK-WM-1", tag_pos="below", w=0.36, h=0.6); sh.t(6.28, 8.98, "and TK-WM-2, D-621", size=6, ha="left", va="bottom", role="ref", src=["E-541"])
sh.line("W", [(6.68, 8.6), (7.15, 8.6), (7.15, 9.05), (9.5, 9.05)], "W-SP-21", label_pos=(6.94, 8.63), arrow=False)
for _k, _x in enumerate((7.7, 8.6, 9.5)): sh.sym("box", _x, 8.6, tag=f"WM-SP-{_k + 1}", tag_pos=None, w=0.75, h=0.28, label=f"WM-SP-{_k + 1}"); sh.line("W", [(_x, 9.05), (_x, 8.74)], "W-SP-21", show_label=False, arrow=False); sh.sym("psv", _x - 0.25, 8.12, tag=f"PSV-SP-0{_k + 1}", tag_pos="right")
sh.sym("box", 6.7, 7.8, tag="EB-01", tag_pos=None, w=1.2, h=0.3, allow_text_over=True); sh.t(6.15, 7.8, "EB-01", size=6, weight="bold", va="center", role="tag", in_symbol=True); sh.sym("box", 6.92, 7.8, tag="EN-RT-01", tag_pos=None, w=0.7, h=0.2, label="EN-RT-01"); sh.sym("instrument", 7.58, 7.77, tag="AT-EB-141", letters="AT", loop="141", scale=0.85); sh.sym("box", 8.15, 7.8, tag="PNL-SYS-B", tag_pos=None, w=0.6, h=0.2, label="PNL-SYS-B"); sh.sym("box", 9.12, 7.8, tag="EB-02", tag_pos=None, w=1.2, h=0.3, allow_text_over=True); sh.t(8.57, 7.8, "EB-02", size=6, weight="bold", va="center", role="tag", in_symbol=True); sh.sym("box", 9.34, 7.8, tag="EN-RT-02", tag_pos=None, w=0.7, h=0.2, label="EN-RT-02"); sh.sym("instrument", 10.25, 7.8, tag="AT-EB-152", letters="AT", loop="152", scale=0.85); sh.sym("box", 10.05, 8.85, tag="HP-Gn-01", tag_pos=None, w=0.7, h=0.2, label="HP-Gn-01"); sh.sym("valve", 7.95, 9.35, tag="MPEV-Gn-01", tag_pos=None); sh.t(8.08, 9.35, "MPEV-Gn-01", size=6, weight="bold", va="center", role="tag"); sh.sym("instrument", 9.6, 9.35, tag="PDT-Gn-138", letters="PDT", loop="138"); sh.sym("instrument", 10.2, 8.35, tag="AT-SP-140", letters="AT", loop="140")
bnd(sh, 6.0, 4.25, 10.5, 7.4); sh.t(6.1, 7.18, "Commons C1", size=7, weight="bold", role="ref")
sh.sym("instrument", 6.6, 6.6, tag="AT-C1-415", letters="AT", loop="415"); sh.sym("instrument", 7.3, 6.6, tag="AT-C1-416", letters="AT", loop="416"); sh.sym("instrument", 8.0, 6.6, tag="AT-C1-417", letters="AT", loop="417"); sh.t(8.3, 6.6, "room smoke (SF-36)", size=6, va="center", role="ref")
sh.sym("psv", 9.9, 6.7, tag="PSV-C1-02", tag_pos="below")
sh.sym("box", 7.0, 5.95, tag="KIT-CO2-C1", tag_pos=None, w=1.2, h=0.28, label="KIT-CO2-C1"); sh.t(7.75, 5.95, "refuge CO2 kit for 15", size=6, va="center", role="ref"); sh.sym("box", 9.75, 5.95, tag="WM-C1-02", tag_pos=None, w=0.85, h=0.28, label="WM-C1-02"); sh.sym("box", 9.2, 7.05, tag="SE-01", tag_pos=None, w=0.6, h=0.2, label="SE-01"); sh.sym("box", 8.25, 7.05, tag="PNL-SYS-A", tag_pos=None, w=0.85, h=0.2, label="PNL-SYS-A"); sh.sym("control_valve", 7.15, 7.0, tag="XV-BL-C1", tag_pos=None); sh.t(7.32, 6.95, "XV-BL-C1", size=6, weight="bold", va="center", role="tag")
sh.sym("instrument", 6.35, 4.7, tag="AT-C1-420", letters="AT", loop="420"); sh.sym("instrument", 6.95, 4.7, tag="AT-C1-421", letters="AT", loop="421"); sh.t(7.25, 4.7, "room CH4, H2S", size=6, va="center", role="ref"); sh.sym("box", 9.1, 4.7, tag="SCR-C1", tag_pos=None, w=1.5, h=0.28, label="SCR-C1 H2S scrubber")
sh.sym("box", 6.85, 5.35, tag="ESS-C1-01", tag_pos=None, w=1.0, h=0.28, label="ESS-C1-01"); sh.sym("box", 8.1, 5.35, tag="EIV-C1-01", tag_pos=None, w=1.0, h=0.28, ref=True, label="EIV-C1-01"); sh.sym("instrument", 9.15, 5.35, tag="AT-C1-418", letters="AT", loop="418"); sh.sym("control_valve", 9.85, 5.35, tag="XV-IN-C1", tag_pos=None); sh.t(9.85, 5.15, "XV-IN-C1", size=6, weight="bold", ha="center", va="top", role="tag")
SF2 = [("SF-36", "Fire in a room", "AT-Gn-361 to AT-Gn-363; AT-C1-415 to AT-C1-417", "two of three", "lights, K-HTR-Gn, CO2 off; dampers shut; nozzles by heat", "SIS-01", "FC; mist FO"),
       ("SF-37", "Heater with no airflow", "FS-Gn-135, TSH-Gn-136", "no flow or element hot", "K-HTR-Gn opens; flow: auto reset; hot: manual", "own switch", "heater off"),
       ("SF-38", "Mill dust ignition", "TSH-C1-411, FS-C1-406", "bearing hot or extraction lost", "stop ML-C1; EIV-C1-01 shut; ESS-C1-01 fires on pressure rise", "SIS-01", "stops"),
       ("SF-39", "Flammable off-gas", "AT-C1-412", "off-gas near flammable", "close XV-OG-C1; stop BR-C1 feed; alarm", "SIS-01", "FC"),
       ("SF-42", "Mill not inert", "AT-C1-418", "O2 above the inert limit", "stop ML-C1; hold door locked; purge with CO2 (XV-IN-C1)", "SIS-01", "stops"),
       ("SF-43", "Gas in C1 room", "AT-C1-420, AT-C1-421", "CH4 or H2S high (D-611)", "alarm; upper level: stop BR-C1, shut XV-OG-C1", "SIS-01", "stops"),
       ("SF-40", "Over-pressure", "PT-Gn-114, PT-C1-409, PT-SP-106 to PT-SP-108", "pressure high", "close XV-CO2-Gn and supply dampers; PSV relieves", "SIS-01", "FC"),
       ("SF-41", "Battery thermal runaway", "cell temperature, EN-RT-01 and EN-RT-02", "cell temperature high", "isolate RT-ESB-01 or RT-ESB-02; alarm", "SIS-01", "isolated"), ("SF-44", "O2 high in habitat or spine", "IR-01 signal, spine O2 two of four, AT-C1-427", "O2 above alarm", "lights off in all modules; exchange dampers shut", "SIS-01", "lights off")]
y = sh.table(0.45, 3.95, ["Function", "Hazard", "Sensor or source", "Acts on", "Action", "Layer", "On failure"], SF2, [0.55, 1.3, 2.65, 1.65, 3.2, 0.65, 0.9], size=6.2, rowh=0.175, title="Added safety functions (cause and effect, continues D-600)")
yn = notes(sh, 11.0, 9.85, [("Fixed fine water mist covers every growth module (WM-Gn), each spine segment (WM-SP-1 to WM-SP-3, parallel branches), the galley (WM-C1, D-500), the commons (WM-C1-02) and its cellar (WM-C1-03, D-513; smoke detectors AT-C1-433 to 435, SF-36). Two shared sets of bottles, water driven by pressed air, feed them (D-621). Heat-released nozzles: it works with no power and no logic; occupants can stay in mist while they leave.", ["E-073"]),
  ("SF-04 and SF-36 de-energize every ignition source in the room: crop lights (K-LED-Gn), shed loads (K-SHD-Gn), and the heater and trace heat through K-HTR-Gn, a contactor after their two-bus supply; XV-CO2-Gn closes. While the electric heat is off the power-free heater (D-340) holds the crops above freezing.", ["E-073"]),
  ("Arc-fault detection extends from feeders to each LED branch, and each LED driver has its own over-temperature cutout. Drivers stand in PNL-Gn; an arc behind one is for its own watch to see (D-426, HOLD 206; OI-164).", ["E-073", "E-563"]),
  ("Every vessel and spine segment has relief venting outside: PSV-Gn-02 and PSV-Gn-03 (each on its own car-sealed-open isolation valve HV-PSV-Gn-02, HV-PSV-Gn-03, position on ANN-01), PSV-C1-02, PSV-SP-01 to PSV-SP-03, PSV-SL-01 of the surface lock (D-419) and PSV-DL-01 of the lock at the habitat door (D-422) (lift 73.0 kPa, trip SF-40 at 70.0 kPa, above case B). Every new penetration (relief vents, OG-C1-09, battery enclosure vents, purge) passes the shell through a double-seal fitting with an inside isolation valve and is leak-tested with the shell. Margin and proof test stay " + sh.hold_label("Vessel design pressure margin, proof test pressure and overpressure relief", "OI-102") + ".", ["E-073"]),
  ("Bioreactor off-gas is scrubbed in SCR-C1 and oxidized in TOX-C1; nothing flammable goes to the habitat. PSV-C1-01 vents outside on its own line; the off-gas line has a flammability analyzer, check valve and shutoff XV-OG-C1; room methane and H2S detection AT-C1-420, AT-C1-421 (SF-43).", ["E-074"]),
  ("Mill: inerted with CO2 through XV-IN-C1 (O2 at most 9% on AT-C1-418, SF-42), unoccupied while running, pressure-shock-resistant casing, magnetic separator MS-C1, rotary valves RV-C1-01 and RV-C1-02, bearing trip, isolation valve EIV-C1-01; suppression ESS-C1-01 is a backup (D-611).", ["E-074"]),
  ("Batteries RT-ESB-01 and RT-ESB-02 sit in metal enclosures EN-RT-01 and EN-RT-02 with cell spacing and radiant barriers, vented outside, in two separate vented bays outside the pressure shell, EB-01 at the habitat end and EB-02 at the far end of the spine, each with its own vent outside and hydrogen fluoride and CO detection (AT-EB-141, AT-EB-152), so one runaway cannot reach the other battery or the egress spine; PNL-SYS-B stays in the spine bay (E-077). Each hatch has MPEV-Gn-01 and differential pressure display PDT-Gn-138 on both sides. AT-SP-140 reads CO, hydrogen cyanide, HCl and hydrogen fluoride after a fire; SE-01 is the smoke eater. F-TC-Gn (D-311) takes out ethylene (AT-Gn-139). There is no dump-to-outside valve: depressurizing a module that may hold crew is not accepted (E-075).", ["E-074"]),
  ("Heater gas banks: oxygen and methane in separate open-topped regolith revetments with 1.5 m walls, apart, at least 10 m from any shell, cylinder axes end-on away from the shells (planning; to be confirmed by burst-energy and fragment analysis) (D-340, D-400).", ["E-073", "E-079"])], w=5.6)
save(sh, "D-620_Fire_pressure_explosion_protection", holdpos=(11.0, yn - 0.3), holdw=[0.6, 4.4, 0.7], keypos=(0.45, 1.75), keycols=3, keycolw=3.4)
# ---------------- D-700 ----------------
sh = S("D-700"); head(sh, "Spine air lines and spine safety devices (detectors, dampers, hatches), egress routes to the habitat storm shelter, alarm classes. Arrangement per D-400 (not to scale).")
sh.sym("source", 1.3, 6.2, tag="HAB", tag_pos=None, w=1.4, h=1.6, allow_text_over=True); sh.t(1.3, 6.4, "HAB habitat", size=7, ha="center", weight="bold", role="tag", in_symbol=True); sh.t(1.3, 6.2, "storm shelter", size=6, ha="center", role="ref", in_symbol=True); sh.t(1.3, 6.05, "(by others)", size=6, ha="center", role="ref", in_symbol=True)
sh.sym("block", 5.8, 6.2, tag="SP", tag_pos=None, w=5.2, h=1.0, allow_text_over=True); sh.t(3.25, 6.59, "SP spine", size=6.5, ha="left", va="center", weight="bold", role="tag", in_symbol=True)
sh.t(2.35, 5.62, "connector", size=6, ha="center", role="ref")
sh.sym("hatch", 2.65, 6.2, tag="HT-SP-01", tag_pos=None, scale=1.4); sh.t(2.73, 6.78, "HT-SP-01", size=6, weight="bold", ha="left", role="tag")
sh.t(1.3, 9.27, "spine return A-SP-02 to ECLSS-HAB:", size=6, role="ref", va="center")
sh.line("A", [(8.3, 9.25), (3.2, 9.25)], "A-SP-02", label_pos=(7.8, 9.28))
sh.sym("smoke_damper", 3.6, 9.25, tag="DMP-SP-04", tag_pos="below"); sh.t(3.77, 9.32, "FC", size=6, weight="bold", role="ref")
sh.sym("instrument", 4.5, 9.45, tag="AT-SP-105", letters="AT", loop="105"); sh.line("PC", [(4.5, 9.26), (4.5, 9.25)], arrow=False); sh.t(4.75, 9.45, "smoke", size=6, va="center", role="ref")
PLX = {"C1": (4.25, True), "G2": (5.85, True), "G4": (7.45, True), "G1": (4.25, False), "G3": (5.85, False)}
for mname, (cx, up) in PLX.items():
    cy = 7.75 if up else 4.65
    sh.sym("block", cx, cy, tag=mname, tag_pos=None, w=1.3, h=2.0, allow_text_over=True); sh.t(cx - 0.33, cy + 0.3 if up else cy - 0.15, mname, size=9, ha="center", weight="bold", role="tag", in_symbol=True)
    hy = 6.7 if up else 5.7
    sh.sym("hatch", cx, hy, tag=f"HT-{mname}-01", tag_pos=None, scale=0.45, ref=True); sh.t(cx + 0.12, hy + (0.12 if up else -0.16), f"HT-{mname}-01", size=6, weight="bold", role="tag")
    sh.sym("box", cx - 0.38, cy - 0.45 if up else cy + 0.45, tag=f"PBA-{mname}", tag_pos=None, w=0.4, h=0.2, label="PBA")
    sh.sym("box", cx - 0.38, cy - 0.7 if up else cy + 0.7, tag=f"FER-{mname}", tag_pos=None, w=0.4, h=0.2, label="FER")
    sh.sym("box", cx + 0.3, cy - 0.7 if up else cy + 0.7, tag=f"PFE-{mname}", tag_pos=None, w=0.4, h=0.2, label="PFE")
    sh.sym("box", cx + 0.3, cy - 0.45 if up else cy + 0.45, tag=f"KIT-CO2-{mname}", tag_pos=None, w=0.4, h=0.2, label="KIT")
    ey0 = cy + 0.6 if up else cy - 0.6
    sh.line("EG", [(cx, ey0), (cx, 6.45 if up else 5.95), (2.03, 6.45 if up else 5.95)], unlabeled_ok=True)
sh.sym("box", 7.45, 4.65, tag=None, tag_pos=None, w=1.3, h=2.0, allow_text_over=True); sh.t(7.45, 4.65, "open bay", size=6, ha="center", role="ref", in_symbol=True)
sh.sym("box", 6.9, 5.75, tag="ANN-01", tag_pos=None, w=0.62, h=0.22, label="ANN-01") if False else None
sh.sym("box", 8.03, 6.2, tag="ANN-01", tag_pos="below", w=0.45, h=0.24, label="ANN")
sh.sym("hatch", 8.4, 6.2, tag="HT-SP-04", tag_pos=None, scale=1.4); sh.t(8.48, 6.78, "HT-SP-04", size=6, weight="bold", ha="left", role="tag")
sh.line("EG", [(8.55, 6.2), (9.6, 6.2)], unlabeled_ok=True); sh.t(9.05, 6.02, "second connector", size=6, ha="center", va="top", role="ref"); sh.t(9.05, 5.88, "about 48 m (" + sh.hold_label("Second connector route, length and structure", "OI-102") + ")", size=6, ha="center", va="top", role="ref")   # E-338 (OI-435): DR-15 gives no length; the length is HOLD 64's
sh.sym("source", 10.15, 6.2, tag="HAB", tag_pos=None, w=1.05, h=0.9, ref=True, allow_text_over=True); sh.t(10.15, 6.35, "HAB habitat", size=6.5, ha="center", weight="bold", role="tag", in_symbol=True); sh.t(10.15, 6.18, "second entry", size=6, ha="center", role="ref", in_symbol=True); sh.t(10.15, 6.03, "(by others)", size=6, ha="center", role="ref", in_symbol=True)
for _xo, _xa, _xb, _yy, _c0, _c1 in (("01", 4.82, 5.28, 7.55, 4.25, 5.85), ("02", 6.42, 6.88, 7.55, 5.85, 7.45), ("03", 4.82, 5.28, 4.0, 4.25, 5.85)):
    sh.sym("hatch", _xa, _yy, tag=f"HT-XO-{_xo}A", tag_pos=None, scale=0.3); sh.sym("hatch", _xb, _yy, tag=f"HT-XO-{_xo}B", tag_pos=None, scale=0.3)
    sh.line("EG", [(_c0, _yy), (_xa - 0.06, _yy)], unlabeled_ok=True, arrow=False); sh.line("EG", [(_xa + 0.06, _yy), (_xb - 0.06, _yy)], unlabeled_ok=True, arrow=False); sh.line("EG", [(_xb + 0.06, _yy), (_c1, _yy)], unlabeled_ok=True, arrow=False)
    sh.t((_xa + _xb) / 2, _yy + (0.72 if _yy > 6 else 0.85), f"XO-{_xo}  HT-XO-{_xo}A, -{_xo}B", size=6, ha="center", va="center", rotation=90, weight="bold", role="tag")
sh.sym("instrument", 6.22, 6.2, tag="AT-SP-101", letters="AT", loop="101")
for kseg, xs in ((1, 4.6), (2, 5.38), (3, 7.0)): sh.sym("instrument", xs, 6.2, tag=f"AT-SP-10{kseg + 1}", letters="AT", loop=f"10{kseg + 1}")
for kseg, xs in ((1, 3.72), (2, 5.8), (3, 7.42)): sh.sym("instrument", xs, 6.2, tag=f"PT-SP-10{kseg + 5}", letters="PT", loop=f"10{kseg + 5}")
sh.sym("instrument", 4.65, 7.85, tag="PT-C1-409", letters="PT", loop="409")
for kseg, xb in ((2, 5.05), (3, 6.65)):
    sh.sym("hatch", xb, 6.2, tag=f"HT-SP-0{kseg}", tag_pos=None, scale=1.4); sh.t(xb - 0.12 if kseg == 2 else xb + 0.12, 6.6, f"HT-SP-0{kseg}", size=6, weight="bold", ha="right" if kseg == 2 else "left", va="bottom", role="tag")
for _k, _x in ((1, 3.9), (2, 5.45), (3, 7.25)): sh.sym("box", _x, 5.8, tag=f"CYL-SP-{_k}", tag_pos=None, w=0.36, h=0.15, label="CYL")
sh.t(3.95, 6.55, "segment 1", size=6, ha="center", role="ref"); sh.t(5.45, 6.55, "segment 2", size=6, ha="center", role="ref"); sh.t(7.75, 6.55, "segment 3", size=6, ha="center", role="ref")
# Rev Y (E-077): spine CO2 line isolation and spine CO2 detection
sh.offsheet(0.62, 8.86, "D-100", "CO2-SP-01", direction="right", text="from SK-CO2-HAB")
sh.line("CO2", [(1.24, 8.86), (1.99, 8.86)], "CO2-SP-01", show_label=False, arrow=False); sh.sym("control_valve", 2.1, 8.86, tag="XV-CO2-SP", tag_pos=None); sh.t(2.1, 8.71, "XV-CO2-SP FC", size=6, weight="bold", ha="center", va="top", role="tag")
sh.line("CO2", [(2.21, 8.86), (2.69, 8.86)], "CO2-SP-01", show_label=False, arrow=False); sh.sym("efv", 2.8, 8.86, tag="EFV-CO2-SP", tag_pos=None); sh.t(2.8, 8.71, "EFV-CO2-SP", size=6, weight="bold", ha="center", va="top", role="tag")
sh.line("CO2", [(2.91, 8.86), (8.3, 8.86)], "CO2-SP-01", label_pos=(7.9, 8.89)); sh.t(8.35, 8.86, "to D-310, G1 to G4", size=6, va="center", role="ref")
for _x, _k, _lx in ((4.12, "01", 4.17), (4.42, "02", 4.66)): sh.dot(_x, 8.86, "CO2"); sh.line("CO2", [(_x, 8.86), (_x, 8.62)], f"CO2-C1-{_k}", label_pos=(_lx, 8.93))   # E-487 (F7): the commons branch
sh.t(4.27, 8.5, "to D-500", size=6, ha="center", role="ref", in_symbol=True)
sh.t(0.7, 8.4, "SIS-01 closes XV-CO2-SP on spine CO2", size=6, role="ref"); sh.t(0.7, 8.27, "(AT-SP-149 to AT-SP-151, one per segment)", size=6, role="ref")
for _k, _x in ((150, 6.3), (151, 7.68)): sh.sym("instrument", _x, 5.85, tag=f"AT-SP-{_k}", letters="AT", loop=str(_k), scale=0.75)
sh.sym("instrument", 3.36, 6.2, tag="AT-SP-149", letters="AT", loop="149", scale=0.75)  # E-114: off the egress line
# Rev X (E-076): connector pressure, hatch equalization on spine and crossover hatches, module hatch panel
sh.sym("instrument", 9.2, 6.55, tag="PT-SC-142", letters="PT", loop="142"); sh.line("PC", [(9.2, 6.36), (9.2, 6.2)], arrow=False)
sh.sym("box", 1.95, 4.2, tag="DT-HT-SP", tag_pos=None, w=2.6, h=0.9, allow_text_over=True, ref=True); sh.t(0.75, 4.53, "Hatch fittings, typical (D-620)", size=6, weight="bold", role="ref", in_symbol=True)
sh.ax.plot([1.6, 1.6], [3.8, 4.3], color="k", lw=3.0, zorder=6); sh.t(1.55, 3.96, "spine or", size=6, ha="right", role="ref", in_symbol=True); sh.t(1.55, 3.85, "crossover hatch", size=6, ha="right", role="ref", in_symbol=True)
sh.line("A", [(0.8, 4.12), (1.19, 4.12)], "A-SP-09", show_label=False, arrow=False); sh.sym("valve", 1.3, 4.12, tag="MPEV-SP-01", tag_pos=None); sh.t(1.26, 4.27, "MPEV-SP-01", size=6, weight="bold", ha="center", role="tag", in_symbol=True)
sh.line("A", [(1.41, 4.12), (2.0, 4.12)], "A-SP-09", label_pos=(1.85, 4.15), arrow=False)
sh.sym("box", 2.75, 4.15, tag="HP-Gn-01", tag_pos=None, w=0.7, h=0.2, label="HP-Gn-01"); sh.sym("box", 2.75, 4.46, tag="QDM-SP", tag_pos=None, w=0.7, h=0.14, label="QDM-SP"); sh.sym("instrument", 4.12, 6.2, tag="AT-SP-155", letters="AT", loop="155", scale=0.75); sh.t(2.75, 3.98, "module hatch panel", size=6, ha="center", va="top", role="ref", in_symbol=True)
sh.t(1.3, 3.07, "spine supply A-SP-01:", size=6, role="ref", va="center")
sh.line("A", [(3.2, 3.05), (8.3, 3.05)], "A-SP-01", label_pos=(8.05, 3.13))
for kx, xv in ((11, 3.55), (12, 5.05), (13, 6.65)): sh.sym("valve", xv, 3.05, tag=f"XV-SP-{kx}", tag_pos=None); sh.t(xv, 2.88, f"XV-SP-{kx} FC", size=6, weight="bold", ha="center", va="top", role="tag")
for kx, xv in ((14, 5.55), (15, 6.4), (16, 7.25)): sh.sym("valve", xv, 9.25, tag=f"XV-SP-{kx}", tag_pos=None); sh.t(xv, 9.42, f"XV-SP-{kx} FC", size=6, weight="bold", ha="center", role="tag")
sh.sym("instrument", 7.75, 9.62, tag="AT-SP-158", letters="AT", loop="158", scale=0.75); sh.line("PC", [(7.75, 9.47), (7.75, 9.26)], arrow=False); sh.t(7.93, 9.62, "O2", size=6, va="center", role="ref")
sh.sym("instrument", 6.38, 6.58, tag="AT-SP-156", letters="AT", loop="156", scale=0.75); sh.sym("instrument", 8.2, 5.72, tag="AT-SP-157", letters="AT", loop="157", scale=0.75)
for kseg, xd in ((1, 4.25), (2, 5.85), (3, 7.45)): sh.sym("smoke_damper", xd, 3.05, tag=f"DMP-SP-0{kseg}", tag_pos="below"); sh.t(xd + 0.17, 3.12, "FC", size=6, weight="bold", role="ref")
sh.ref_c1 = sh.sym("instrument", 4.7, 8.4, tag="AT-C1-404", letters="AT", loop="404", ref=True); sh.t(4.7, 8.17, "CO", size=6, ha="center", va="top", role="ref", in_symbol=True)
sh.t(0.7, 3.565, "At each module exit: FER filtering escape respirators, one per crew member (90 min); PBA 60 min sets filled with EAN36 (36% O2) for oxygen-poor or high-CO2 air; PFE extinguisher;", size=6, role="ref"); sh.t(0.7, 3.445, "KIT refuge CO2 kit (lithium hydroxide, own fan). CYL-SP spare EAN36 cylinders in each segment. AT-SP-102 to AT-SP-104 smoke and PT-SP-106 to PT-SP-108 pressure, one per segment; AT-SP-105 smoke in the shared return; AT-SP-101 O2.", size=6, role="ref"); sh.t(0.7, 1.62, "Lights that lead out with no power, signs, breathing sets in the cellar and in the lock: D-418.", size=6, role="ref", src=["E-547"]); sh.t(0.7, 1.49, "Behind HT-SP-04 stands the surface lock (D-419). Until the second connector is built,", size=6, role="ref", src=["E-548"]); sh.t(0.7, 1.36, "that way leads only outside, in a suit; the routes that use it are not there yet.", size=6, role="ref", src=["E-548"])
sh.hold(1.3, 4.95, "Shelter location, capacity and stay time (by others)", "OI-103", ha="center"); sh.hold(7.85, 5.4, "Annunciator design and alarm tones", "OI-103", ha="center")
EG = SZ["egress"]; rows = []
for mname in ("C1", "G1", "G2", "G3", "G4"):
    e = EG[mname]; t = e["times_min"]; rows.append((mname, f1(e["path_m"]), f1(t["moon|nominal"]), f1(t["moon|conservative"]), f1(t["mars|nominal"]), f1(t["mars|conservative"]), "yes" if e["passes"] else "no"))
y = sh.table(11.0, 10.0, ["From", "Path (m)", "Moon nom. (min)", "Moon cons. (min)", "Mars nom. (min)", "Mars cons. (min)", "Within limits"], rows, [0.45, 0.6, 0.92, 0.92, 0.92, 0.92, 0.77], src_rows=[["E-113"]] * 5, size=6.2, title="Egress time to the habitat (limits 16 min nominal, 30 min conservative)")
AC = [("Fire or smoke", "smoke detectors, AFD", "leave area, close hatches; spine: shelter behind hatch"), ("Depressurization", "PT-Gn-114, PT-C1-409, PT-SP-106 to PT-SP-108", "EAN36 on, leave; spine: leave segment now (DR-93)"),
      ("Toxic atmosphere", "AT-C1-404, AT-Gn-111", "breathing apparatus, leave area"), ("Low O2 (crew)", "AT-SP-101, AT-Gn-108, AT-C1-427", "EAN36 on, go to habitat (DR-95)"),
      ("High O2 (fire risk)", "module, spine and C1 O2 analyzers", "no hot work, check trips"), ("Solar storm", "habitat alert", "go to shelter; no entry to G1 to G4"), ("Equipment", "FT, LT, IMD", "investigate when safe")]
EGF = json.load(open("../E376/G/E068/e068_egress_out.json")); _F68 = json.load(open("../E376/G/E068/e068_freeze_out.json"))["sites"]; _S71 = json.load(open("../E376/G/E071/e071_safety_out.json")); _S61 = json.load(open("../E376/G/E061/e061_out.json")); O4 = EGF["cells"]; rr = []
for mname in ("C1", "G1", "G2", "G3", "G4"):
    rr.append((mname,) + tuple(f"{O4[f'{mname}|seg{k}']['n_routes']} route{'s' if O4[f'{mname}|seg{k}']['n_routes'] > 1 else ''}; {f0(O4[f'{mname}|seg{k}']['best_path_m'])} m; {f1(O4[f'{mname}|seg{k}']['best_times']['moon|nominal'])} / {f1(O4[f'{mname}|seg{k}']['best_times']['moon|conservative'])} min" for k in (1, 2, 3)))
y = sh.table(11.0, y - 0.36, ["From", "Segment 1 on fire", "Segment 2 on fire", "Segment 3 on fire"], rr, [0.4, 1.7, 1.7, 1.7], src_rows=[["E-068", "E-061", "E-376"]] * 5, size=6.0, title="Fire case: number of clear routes; shortest clear path; its time, nominal / conservative")
sh.t(11.0, y - 0.15, "Times at the slower site (Moon). Each cell: how many clear routes exist, then the length and time of the shortest one. Every clear", size=6, role="ref"); sh.t(11.0, y - 0.29, "route in every case is within 16 min nominal and 30 min conservative (E-068). Routes depend on the second connector (D-400 hold).", size=6, role="ref"); y -= 0.14
y = sh.table(11.0, y - 0.5, ["Alarm class", "Raised by", "Crew action"], AC, [1.1, 2.05, 2.35], src_rows=[["E-073"], ["DR-93", "E-071"], ["E-072"], ["DR-95", "E-071"], ["E-073"], ["E-023"], ["E-155"]], size=6.0, title="Alarm classes on ANN-01 (highest first)")  # E-305: row sources (D10)
yn = notes(sh, 11.0, y - 0.17, [("Egress times: E-049 method on the D-400 geometry; path = (bays x pitch + 1.0 + cylinder + head) x 1.3 + 20 m, plus latency, safing and three hatch passages.", ["E-113"]),
  ("In a solar storm the crew shelters in the habitat; growth modules run unattended up to 14 d (C-172).", ["C-172"]),
  ("The spine is split into three segments by HT-SP-02 and HT-SP-03, normally closed and self-closing (crew open them to pass); SIS-01 on smoke also closes that segment's supply damper. Crew leave by a clear segment: HT-SP-01 to the habitat, HT-SP-04 to the second connector, or a crossover. With any one segment on fire every module keeps a clear route (fire-case table); the longest is " + f"{EGF['longest_conservative_min_of_shortest']:.1f}" + " min conservative (E-376), at most 24.0 with the crossovers moved (E-481). Supplied-air sets are rated at 40 L/min but escaping crew breathe about 80, so each has a 90 min filtering escape respirator for smoke (" + f"{_E71N['Filtering escape respirator 90 min']['margin']:.2f}" + " times the longest route); for oxygen-poor air, 60 min EAN36 sets last about " + f"{_E73N['A']['duration_min']:.1f}" + " min at cabin pressure (" + f"{_E73N['A']['margin']:.2f}" + " times) with no swap (E-073). Refuge: a closed growth module holds 4 crew under the CO2 limit about " + f"{_S61['refuge_h']['A|4crew']:.1f}" + " h by air volume alone (E-061), " + f"{_S71['worst_dark_warm_h']:.1f}" + " h worst case with crop lights off (need 4 h); KIT-CO2-Gn, about " + f"{_S71['lioh_kg_max']:.1f}" + " kg lithium hydroxide, extends it to 24 h (E-071, E-376).", ["E-061", "DR-15", "E-068", "E-071", "E-378"]),
  ("Smoke in the shared return A-SP-02: one detector (AT-SP-105 or AT-SP-159) closes DMP-SP-04 and HT-SP-01; both also close every module's exchange dampers DMP-Gn-01 and DMP-Gn-02 (E-543), so smoke cannot circulate through habitat air to other modules; HT-SP-01 also closes on smoke in any spine segment. Spine hatches have no hold-open devices. Fixed mist: D-620. Other runs: D-100, D-417.", ["E-544", "E-545"]),
  ("Second connector and crossovers (DR-15): about 6.4 t ESM (E-061). Hatches and crossover places: D-404.", ["E-061", "DR-15", "E-481"]),
  ("O2 AT-SP-155 to AT-SP-158, two of four (SF-44).", ["E-076", "E-080", "E-081"]),
  ("XV-SP-11 to -17 (tight, each with a damper, D-417) close the spine ducts at each bulkhead on a leak (SF-14, SF-35), on smoke (SF-21, SF-25) or by hand switch HS-SP-361 to 363 (D-622). No hatch is driven; HT-SP-01 shuts after 1 min.", ["E-081", "E-300", "E-540"])], w=5.6, size=6.0)
save(sh, "D-700_Alarms_egress_storm_path", holdpos=(4.3, 2.5), holdw=[0.6, 4.4, 0.7], keypos=(0.45, 2.75), keycols=1)

# ---------------- D-003 ----------------
assert PIN[_LK_ITEM] == _LK_N, (PIN.get(_LK_ITEM), _LK_N); HOLDS[_LK_ITEM] = (_LK_N, "OI-187", ["D-400"])   # E-338: pinned, not counted
# ---------------- Moon sheets (Rev AJ, E-090; DR-28, DR-29, DR-30, E-088, E-089) ----------------
E136 = json.load(open("../E136/results_E136.json")); T136 = E136["R4"]["tiers_harvest_paused"]; L156 = json.load(open("../E156/results_E156.json"))["R4"]["with_losses"]
E89 = json.load(open("../E089/E089_results.json")); E88 = json.load(open("../E088/E088_results.json")); E91 = json.load(open("../E091/E091_results.json")); T91 = E91["R4_R5_4units"]
# D-201 Moon power one-line
sh = S("D-201"); head(sh, "Moon plan only. Four fission units feed the food system through high-voltage ac cables and a converter station (D-204); downstream of MDP-01 the one-lines D-200 and D-210 apply unchanged.")
for k, x in enumerate((1.55, 3.6, 5.65, 7.7)):
    tg = f"FSP-M-0{k + 1}"
    sh.sym("source", x, 9.0, tag=tg, tag_pos=None, w=1.7, h=0.75, allow_text_over=True)
    sh.t(x, 9.07, tg, size=7, ha="center", weight="bold", role="tag", in_symbol=True); sh.t(x, 8.9, "fission unit", size=6, ha="center", role="ref", in_symbol=True); sh.t(x, 8.76, "shadow shield toward base", size=6, ha="center", role="ref", in_symbol=True)
    sh.line("E", [(x, 8.62), (x, 8.18)], arrow=False, unlabeled_ok=True); sh.sym("breaker", x, 8.1, tag=f"CB-FSP-0{k + 1}", tag_pos="right")
    sh.line("E", [(x, 8.02), (x, 6.62)], f"E-FSP-0{k + 1}", label_pos=(x + 0.06, 7.6), ha="left")
    sh.t(x + 0.06, 7.35, "cable run to the base", size=6, role="ref")
sh.ax.plot([0.6, 8.6], [7.0, 7.0], color="#7f8c8d", lw=0.8, ls=(0, (4, 3)), zorder=2); sh.t(8.7, 7.0, "stand-off: see table (not to scale)", size=6, va="center", role="ref")
sh.sym("box", 4.6, 6.2, tag="PCS-M-01", tag_pos=None, w=7.0, h=0.8, allow_text_over=True)
sh.t(1.25, 6.42, "PCS-M-01", size=7, weight="bold", role="tag", in_symbol=True); sh.t(1.25, 6.25, "converter station at the base: 3 kV ac in, 160 V dc out (D-204)", size=6, role="ref", in_symbol=True)
sh.line("E", [(4.6, 5.8), (4.6, 5.3)], "E-PCS-01", label_pos=(4.68, 5.55), ha="left")
sh.offsheet(4.9, 5.0, "D-200", "MDP-01", direction="right", text=None); sh.t(4.6, 4.8, "to MDP-01 main bus on D-200 (replaces PWR-HAB on the Moon)", size=6, ha="center", va="top", role="ref")
sh.hold(7.75, 6.42, "Moon converter station rating, location and protection", "OI-195", ha="center")
sh.hold(1.55, 9.6, "Moon load-shed set points, timing and restore order (plan v1)", "OI-196", ha="center")
rows = [("Units (count)", "4", "DR-31"), ("Rating per unit (kW)", "100", "DR-30"), ("Installed (kW)", "400", "DR-31"), ("Net with one unit out (kW)", f"{E136['R4']['net_one_out_kW']}", "E-136"),
        ("Rooms and galley panel, design (kW)", r1(P10["connected_kW"]), "E-339"), ("Survival load, lights off (kW)", "35 to 43", "E-386"), ("Transmission, 3-phase ac at 1 kHz (V, line to line)", "3,000", "E-136"),
        ("Conductor per phase, aluminium (mm2)", f"{E136['R1']['ac']['mm2_per_phase']}", "E-136"), ("Cable mass per unit (kg)", f"{E136['R1']['ac']['kg_per_unit']:,.0f}", "E-136"), ("Cable mass, four units (kg)", f"{E136['R1']['ac']['kg_four']:,.0f}", "E-136"),
        ("Stand-off, base to each unit (km)", f"{E91['R1']['standoff_km_4x100']}", "E-091"), ("All loads, average (kW)", _rg(_A39["moon"], 0), "E-561"), ("Crop light, one unit out (%)", _rg(_w39("moon")), "E-561"), ("Crop light, two units out (%)", _rg(_pz("moon", 2)), "E-561"), ("Crop light, one unit left (%)", _rg(_pz("moon", 3)), "E-561")]
sh.table(11.0, 10.0, ["Item", "Value", "Source"], rows, [3.1, 0.9, 0.7], src_rows=[[r[2]] for r in rows], size=6.2, title="Moon power basis")
resolved_new(sh, "Module table, peaks and panel loads re-sized for the bigger crop plan (E-049, E-058, E-062)", "(E-340): see D-100, D-200, D-310")   # E-338 (OI-434); E-339: connected load now on P10, panel loads still HOLD 151
notes(sh, 11.0, 6.7, [("Each unit is a NASA-class fission surface power system whose shield keeps dose low in its shadow toward the base; the stand-off is set so the four units together add little dose per crew shift (E-091).", ["E-091"]),
  ("Once every conversion loss is counted, including the panel converters and cables inside the base, one unit out keeps the harvest cells running (DR-78) and, with the bigger crop plan, crop lights dim to about 77 to 82% (E-561); with more out the robots stop and the lights dim in the steps of the table. The survival loads on the essential buses are never shed (E-136, E-156, E-561, load-shed plan v10).", ["E-136", "E-156", "E-539"]),
  ("Cables lie on the surface, routed clear of the landing pad ejecta path: buried in lunar soil they could not shed their heat (E-136).", ["E-136"]),
  ("Mars uses the same arrangement with its own four units: see D-203 and D-403 (E-135).", ["E-135"])], w=5.6)
save(sh, "D-201_Moon_power_one_line", holdpos=(0.6, 3.6), holdw=[0.6, 4.4, 0.7], keypos=(0.6, 4.3), keycols=1)

# D-401 Moon site plan
sh = S("D-401"); sh.scale = "Not to scale"; head(sh, "Moon plan only: site arrangement at the lunar south pole. The base is the D-400 arrangement unchanged; this sheet places what changes on the Moon. Not to scale.")
bx, by = 5.2, 6.4
sh.sym("box", bx, by, tag="BASE-M", tag_pos=None, w=2.6, h=1.9, allow_text_over=True); sh.t(bx - 0.55, by + 0.78, "BASE-M", size=7, weight="bold", role="tag", in_symbol=True)
sh.t(bx - 0.55, by + 0.62, "vessels and spine as D-400", size=6, role="ref", in_symbol=True); sh.t(bx - 0.55, by + 0.48, "under 0.5 m of soil on a deck (D-802)", size=6, role="ref", in_symbol=True)
for i, _m in enumerate(("C1", "G2", "G4")): sh.sym("box", bx - 0.75 + i * 0.6, by + 0.21, tag=_m, tag_pos=None, w=0.4, h=0.38, ref=True, allow_text_over=True); sh.t(bx - 0.75 + i * 0.6, by + 0.21, _m, size=6.5, weight="bold", ha="center", va="center", role="tag", in_symbol=True)
for i, _m in enumerate(("G1", "G3")): sh.sym("box", bx - 0.75 + i * 0.6, by - 0.43, tag=_m, tag_pos=None, w=0.4, h=0.38, ref=True, allow_text_over=True); sh.t(bx - 0.75 + i * 0.6, by - 0.43, _m, size=6.5, weight="bold", ha="center", va="center", role="tag", in_symbol=True)
sh.ax.add_patch(Rectangle((bx - 1.05, by - 0.12), 1.95, 0.1, fc="#d6eaf8", ec="k", lw=0.7, zorder=5))
sh.sym("box", bx - 0.75, by + 0.47, tag="WIN-C1-01", tag_pos=None, w=0.05, h=0.05); sh.ax.add_patch(_Poly([(bx - 0.75 + 0.06 * math.cos(math.pi * i / 3), by + 0.47 + 0.06 * math.sin(math.pi * i / 3)) for i in range(6)], closed=True, fc="#d6eaf8", ec="k", lw=0.8, zorder=6))
sh.ax.annotate("", xy=(bx - 0.75, by + 2.1), xytext=(bx - 0.75, by + 0.55), arrowprops=dict(arrowstyle="-|>", color="#1f4e79", lw=1.4), zorder=7)
sh.t(bx - 0.68, by + 1.95, "WIN-C1-01 sight line, level, toward Earth (lunar near side)", size=6, role="ref", color="#1f4e79")
sh.t(bx - 0.68, by + 1.8, "Lookout room LK-C1-01 behind hatch HT-LK-01 (DR-38)", size=6, role="ref", color="#1f4e79")
sh.hold(bx - 0.75, by + 2.3, "Moon Lookout: cover cut toward Earth, shutter and sight line", "OI-187", ha="center")
for k, (x, y) in enumerate(((1.4, 9.3), (1.4, 8.3), (1.4, 7.3), (1.4, 6.3))):
    tg = f"FSP-M-0{k + 1}"; sh.sym("box", x, y, tag=tg, tag_pos=None, w=1.1, h=0.5, allow_text_over=True, ref=True); sh.t(x, y + 0.05, tg, size=6.5, weight="bold", ha="center", role="tag", in_symbol=True)
    sh.t(x, y - 0.13, "fission unit", size=6, ha="center", role="ref", in_symbol=True)
    _vx = bx - 1.95 + 0.12 * (3 - k); _ey = by + 0.45 - 0.25 * k
    sh.line("E", [(x + 0.55, y), (_vx, y), (_vx, _ey), (bx - 1.3, _ey)], f"E-FSP-0{k + 1}", label_pos=(2.1, y + 0.05), ha="left", arrow=False)
sh.t(0.75, 5.75, "units placed at the stand-off on D-201 table, shields toward the base", size=6, role="ref")
sh.hold(1.4, 5.5, "Moon reactor siting: terrain shadow, berm option and route", "OI-195", ha="center")
sh.sym("box", 8.9, 6.4, tag="RAD-EM-01", tag_pos=None, w=1.3, h=0.6, allow_text_over=True); sh.t(8.9, 6.47, "RAD-EM-01", size=6.5, weight="bold", ha="center", role="tag", in_symbol=True); sh.t(8.9, 6.29, "emergency radiator", size=6, ha="center", role="ref", in_symbol=True)
sh.line("HFE", [(bx + 1.3, 6.4), (8.25, 6.4)], "HFE-EM-02", label_pos=(7.0, 6.45))
sh.t(8.9, 5.95, "flat, facing up: the polar Sun only grazes it (E-174)", size=6, ha="center", role="ref", src=["E-174"])
sh.sym("box", 8.9, 4.9, tag="LP-M-01", tag_pos=None, w=1.3, h=0.6, allow_text_over=True); sh.t(8.9, 4.97, "LP-M-01", size=6.5, weight="bold", ha="center", role="tag", in_symbol=True); sh.t(8.9, 4.79, "landing pad", size=6, ha="center", role="ref", in_symbol=True)
sh.t(8.9, 4.45, "at the pad stand-off in the table", size=6, ha="center", role="ref"); sh.hold(8.9, 4.2, "Moon landing pad berm, approach paths and stand-off", "OI-195", ha="center")
sh.sym("box", bx + 0.55, by - 1.45, tag="TK-CO2-C1", tag_pos=None, w=1.2, h=0.4, allow_text_over=True); sh.t(bx + 0.55, by - 1.42, "TK-CO2-C1", size=6.5, weight="bold", ha="center", role="tag", in_symbol=True)
sh.t(bx + 0.55, by - 1.8, "CO2 buffer, liquid, inside C1 stores", size=6, ha="center", role="ref"); sh.hold(bx + 0.55, by - 2.05, "Moon CO2 buffer tank, relief and location", "OI-195", ha="center")
sh.t(0.75, 4.35, "Sun circles the horizon at a grazing angle; the base keeps a 24 h Earth clock.", size=6, role="ref")
rows = [("Reactor stand-off, four units (km)", f"{E91['R1']['standoff_km_4x100']}", "E-091"), ("Landing pad stand-off without berm (m)", "2,000", "E-089"),
        ("Emergency radiator, flat, one face (m2)", "140 to 144", "E-174"), ("Survival heat rejected (kW)", "50.4", "E-173"),
        ("CO2 buffer mass (kg)", f"{E89['R3']['kg']:.0f}", "E-089"), ("CO2 buffer liquid volume (m3)", f"{E89['R3']['liquid_m3']}", "E-089"),
        ("Crop residue oxidized for CO2 (%)", f"{E88['R1']['fraction_of_residue_to_oxidize'] * 100:.0f}", "E-088"), ("Regolith cover (g/cm2)", f"{E88['R5']['areal_density_g_cm2']:.0f}", "E-088"),
        ("Lookout vertical field, low edge (deg)", f"{E89['R7']['vertical_field_deg'][0]}", "E-089"), ("Lookout vertical field, high edge (deg)", f"{E89['R7']['vertical_field_deg'][1]}", "E-089"),
        ("Shift length (d)", "171.2", "DR-29"), ("Handover overlap food from stores (kg)", f"{E89['R6']['earth_food_kg']:.0f}", "E-089")]
sh.table(11.0, 10.0, ["Item", "Value", "Source"], rows, [3.1, 0.9, 0.7], src_rows=[[r[2]] for r in rows], size=6.2, title="Moon site basis")
notes(sh, 11.0, 7.05, [("Everything inside the base, from crops and racks to the safety functions, is the D-300 to D-700 design unchanged; this sheet adds only what differs at the lunar south pole (E-088).", ["E-088"]),
  ("The residue loop on D-500 runs in carbon-balance mode every day: its thermal step oxidizes crop waste to supply crop CO2, since the Moon has no atmosphere (E-088).", ["E-088"]),
  ("The Lookout faces Earth, which stays near the horizon at the pole; the cupola window looks level, not up (E-088).", ["E-088"]),
  ("Lander plume ejecta can travel kilometres at high speed in vacuum, so the pad sits far from the base unless a berm is designed (E-089).", ["E-089"]),
  ("Lunar dust, vacuum, cold and crew handover hazards are listed in the hazard register (Moon rows) and remain for human review.", [])], w=5.6)
save(sh, "D-401_Moon_site_plan", holdpos=(0.6, 3.6), holdw=[0.6, 4.4, 0.7], keypos=(6.7, 3.7), keycols=1)


# ---------------- Earth sheets (Rev AL, E-095; DR-33, DR-34, E-094) ----------------
E94 = json.load(open("../E118/run_A1_D/e094/E094_results.json"))  # E-118 candidate D, 7.638 m inside (Rev AV)
# D-202 Earth twin power one-line
sh = S("D-202"); head(sh, "Earth ground twin only (Fresno area). Utility power, optional solar, standby generator for survival loads; D-200 and D-210 apply below MDP-01.")
sh.sym("source", 2.0, 9.0, tag="UTIL-E-01", tag_pos=None, w=1.9, h=0.75, allow_text_over=True)
sh.t(2.0, 9.07, "UTIL-E-01", size=7, ha="center", weight="bold", role="tag", in_symbol=True); sh.t(2.0, 8.9, "utility service", size=6, ha="center", role="ref", in_symbol=True)
sh.line("E", [(2.0, 8.62), (2.0, 8.18)], arrow=False, unlabeled_ok=True); sh.sym("breaker", 2.0, 8.1, tag="CB-UTIL-01", tag_pos="right")
sh.line("E", [(2.0, 8.02), (2.0, 7.32)], "E-UTIL-01", label_pos=(2.06, 7.62), ha="left")
sh.sym("source", 5.0, 9.0, tag="PV-E-01", tag_pos=None, w=1.9, h=0.75, allow_text_over=True)
sh.t(5.0, 9.07, "PV-E-01", size=7, ha="center", weight="bold", role="tag", in_symbol=True); sh.t(5.0, 8.9, "solar field (option)", size=6, ha="center", role="ref", in_symbol=True)
sh.line("E", [(5.0, 8.62), (5.0, 8.18)], arrow=False, unlabeled_ok=True); sh.sym("breaker", 5.0, 8.1, tag="CB-PV-01", tag_pos="right")
sh.line("E", [(5.0, 8.02), (5.0, 7.32)], "E-PV-01", label_pos=(5.06, 7.62), ha="left")
sh.hold(5.0, 9.6, "Earth solar field size and interconnection (option)", "OI-200", ha="center")
sh.sym("box", 3.5, 6.9, tag="SWB-E-01", tag_pos=None, w=4.6, h=0.8, allow_text_over=True)
sh.t(1.35, 7.12, "SWB-E-01", size=7, weight="bold", role="tag", in_symbol=True); sh.t(1.35, 6.95, "service switchboard (ac): utility and solar in", size=6, role="ref", in_symbol=True)
sh.line("E", [(3.0, 6.5), (3.0, 6.07)], "E-SWB-01", label_pos=(3.08, 6.3), ha="left")
sh.sym("box", 3.0, 5.8, tag="PCS-E-01", tag_pos=None, w=2.7, h=0.52, allow_text_over=True)
sh.t(1.75, 5.9, "PCS-E-01", size=7, weight="bold", role="tag", in_symbol=True); sh.t(1.75, 5.72, "rectifiers, 5 x 100 kW to 160 V dc", size=6, role="ref", in_symbol=True)
sh.line("E", [(3.0, 5.54), (3.0, 5.12)], "E-PCSE-01", label_pos=(3.08, 5.32), ha="left")
sh.offsheet(3.3, 5.0, "D-200", "MDP-01", direction="right", text=None); sh.t(3.0, 4.8, "to MDP-01 main bus on D-200 (replaces PWR-HAB on Earth)", size=6, ha="center", va="top", role="ref")
sh.line("E", [(5.2, 6.5), (5.2, 5.12)], "E-SWB-03", label_pos=(5.28, 5.9), ha="left")
sh.offsheet(5.5, 5.0, "D-409", "CH-E", direction="right", text=None); sh.t(5.9, 4.8, "chillers (ac)", size=6, ha="center", va="top", role="ref")
sh.line("E", [(5.8, 7.05), (7.95, 7.05)], "E-SWB-02", label_pos=(6.2, 7.12), ha="left")
sh.sym("source", 8.2, 9.0, tag="GEN-E-01", tag_pos=None, w=1.9, h=0.75, allow_text_over=True)
sh.t(8.2, 9.07, "GEN-E-01", size=7, ha="center", weight="bold", role="tag", in_symbol=True); sh.t(8.2, 8.9, "standby, 100 kW diesel", size=6, ha="center", role="ref", in_symbol=True)
sh.line("E", [(8.2, 8.62), (8.2, 7.2)], "E-GEN-01", label_pos=(8.26, 7.9), ha="left")
sh.sym("ats", 8.2, 6.9, tag="ATS-E-01", tag_pos="right")
sh.line("E", [(8.2, 6.65), (8.2, 6.36)], "E-SB-01", label_pos=(8.28, 6.5), ha="left")
sh.sym("box", 8.5, 6.15, tag="PNL-E-SB", tag_pos=None, w=2.8, h=0.42, allow_text_over=True)
sh.t(7.2, 6.22, "PNL-E-SB", size=7, weight="bold", role="tag", in_symbol=True); sh.t(7.2, 6.05, "standby ac panel", size=6, role="ref", in_symbol=True)
sh.line("E", [(7.6, 5.94), (7.6, 5.71)], "E-PNLSB-01", label_pos=(7.68, 5.82), ha="left")
sh.sym("box", 7.6, 5.5, tag="REC-E-SB", tag_pos=None, w=1.5, h=0.42, allow_text_over=True)
sh.t(6.9, 5.57, "REC-E-SB", size=7, weight="bold", role="tag", in_symbol=True); sh.t(6.9, 5.41, "2 x 60 kW, 160 V dc", size=6, role="ref", in_symbol=True)
sh.line("E", [(7.6, 5.29), (7.6, 5.12)], "E-RECSB-01", label_pos=(8.0, 4.96), ha="left")
sh.offsheet(7.3, 5.0, "D-210", "ESB-01", direction="right", text=None); sh.t(7.6, 4.8, "to ESB-01 and ESB-02 on D-210 (backup inputs)", size=6, ha="center", va="top", role="ref")
sh.line("E", [(9.6, 5.94), (9.6, 5.12)], "E-PNLSB-02", label_pos=(9.68, 5.55), ha="left")
sh.offsheet(9.3, 5.0, "D-409", "CH-E-01", direction="right", text=None); sh.t(9.6, 4.8, "standby chiller", size=6, ha="center", va="top", role="ref"); sh.t(9.6, 4.68, "CH-E-01, soft start", size=6, ha="center", va="top", role="ref")
resolved_hold(sh, "Earth standby generator rating, fuel and run time", "OI-200", "(DR-128, E-392): diesel, soft-start chiller, two days of fuel; see D-202"); sh.t(8.2, 9.6, "DR-128", size=6, role="ref", ha="center", va="center", src=["DR-128"])
rows = [("Food system connected design load (kW)", r1(P10["connected_kW"]), "E-339"), ("Steady load, design (kW)", r1(P10["growth"]["design_kW"]), "E-339"), ("Steady load, target (kW)", r1(P10["growth"]["target_kW"]), "E-339"),
        ("Survival load, lights off (kW)", "36 to 63", "E-389"), ("Standby generator, diesel (kW)", "100", "DR-128"), ("Fuel store for 48 h at worst survival load (L)", "935", "E-392"), ("Standby chiller compressors", "soft start", "DR-128"), ("Energy per year, design (MWh)", f"{P10N['MWh_yr_design']:,.0f}", "E-339"), ("Energy per year, target (MWh)", f"{P10N['MWh_yr_target']:,.0f}", "E-339"),
        ("Solar to match design energy (kWp)", f"{P10N['pv_kWp_design'][0]:,.0f} to {P10N['pv_kWp_design'][1]:,.0f}", "E-339"),
        ("Solar to match target energy (kWp)", f"{P10N['pv_kWp_target'][0]:,.0f} to {P10N['pv_kWp_target'][1]:,.0f}", "E-339"), ("Chillers, design day (kW)", r1(P10E["chiller_kW"]), "E-539"), ("Site load, design day (kW)", r1(P10E["design_day_kW"]), "E-539")]
sh.table(11.0, 10.0, ["Item", "Value", "Source"], rows, [3.1, 0.9, 0.7], src_rows=[[r[2]] for r in rows], size=6.2, title="Earth twin power basis")
# Rev EI (E-333): values stay on E-138's pre-DR-87 basis with HOLD 164 beside them until re-sized (OI-433)
resolved_new(sh, "Earth twin loads and cooling re-sized for the bigger crop plan (DR-87)", "(E-339); re-sized for the bigger crop plan, see D-202 and D-409")   # E-339
notes(sh, 11.0, 7.08, [("Earth ground twin in the Fresno area (DR-33). The twin is grid-powered; the solar field is an option sized to match annual energy, not to run the twin at night.", ["DR-33", "E-094"]),
  ("The standby generator carries only the survival loads on the essential buses (rooms insulated like Mars), plus one chiller so survival heat can leave on hot days (DR-126, E-389).", ["DR-126", "E-389"]),
  ("Heat rejection is by air-cooled chillers, with a dry cooler bank to pre-cool (D-409, E-138); on a 40 degC day, with the bigger crop plan (DR-87), the chillers add about " + f"{P10E['chiller_kW']:.0f}" + " kW, so the utility service is sized for about " + f"{P10E['design_day_kW']:.0f}" + " kW (E-539). Both count every load once, the harvest cells at the top of their range (7.7 kW). The energy and solar rows count the crop rooms only.", ["E-138", "E-339", "E-539"])], w=5.6)
save(sh, "D-202_Earth_power_one_line", holdpos=(0.6, 3.6), holdw=[0.6, 4.4, 0.7], keypos=(0.6, 4.3), keycols=1)

# D-402 Earth twin site plan
sh = S("D-402"); sh.scale = "Not to scale"; head(sh, "Earth ground twin only (Fresno area, DR-33): normal-air twin in a building, one true-pressure room in a vacuum chamber. Not to scale.")
bx, by = 4.4, 7.4
sh.sym("box", bx, by, tag="BLD-E-01", tag_pos=None, w=4.2, h=2.2, allow_text_over=True); sh.t(bx - 2.0, by + 0.9, "BLD-E-01", size=7, weight="bold", role="tag", in_symbol=True)
sh.t(bx - 2.0, by + 0.74, "normal-air twin: commons and three growth rooms as D-400", size=6, role="ref", in_symbol=True)
for i in range(3): sh.ax.add_patch(Rectangle((bx - 1.7 + i * 0.75, by - 0.35), 0.5, 0.6, fc="#eceff1", ec="k", lw=0.7, zorder=5))
sh.ax.add_patch(Rectangle((bx - 1.85, by - 0.62), 3.0, 0.12, fc="#d6eaf8", ec="k", lw=0.7, zorder=5))
sh.sym("box", 8.6, 7.4, tag="VC-E-01", tag_pos=None, w=2.0, h=1.2, allow_text_over=True); sh.t(8.6, 7.75, "VC-E-01", size=7, weight="bold", ha="center", role="tag", in_symbol=True)
sh.t(8.6, 7.57, "true-pressure growth room", size=6, ha="center", role="ref", in_symbol=True); sh.t(8.6, 7.42, "vacuum-rated steel chamber", size=6, ha="center", role="ref", in_symbol=True)
sh.t(8.6, 7.25, "metabolic simulator inside", size=6, ha="center", role="ref", in_symbol=True)
sh.sym("box", 7.05, 7.4, tag="AL-E-01", tag_pos=None, w=0.7, h=0.5, allow_text_over=True); sh.t(7.05, 7.43, "AL-E-01", size=6, weight="bold", ha="center", role="tag", in_symbol=True); sh.t(7.05, 7.3, "crew lock", size=6, ha="center", role="ref", in_symbol=True)
sh.hold(7.05, 6.4, "Earth true-room crew lock: decompression procedure and prebreathe", "OI-203", ha="center")
sh.hold(8.6, 8.35, "Earth true-room chamber: frames, openings, code check, seismic", "OI-203", ha="center")
sh.sym("box", 8.6, 5.6, tag="VP-E-01", tag_pos=None, w=1.5, h=0.5, allow_text_over=True); sh.t(8.6, 5.63, "VP-E-01", size=6.5, weight="bold", ha="center", role="tag", in_symbol=True); sh.t(8.6, 5.5, "vacuum pumps", size=6, ha="center", role="ref", in_symbol=True)
sh.sym("box", 2.0, 4.9, tag="DCB-E-01", tag_pos=None, w=2.2, h=0.6, allow_text_over=True); sh.t(2.0, 4.97, "DCB-E-01", size=6.5, weight="bold", ha="center", role="tag", in_symbol=True); sh.t(2.0, 4.79, "dry cooler bank", size=6, ha="center", role="ref", in_symbol=True)
sh.line("CW", [(2.0, 5.2), (2.0, 6.3)], "CW-DC-01", label_pos=(2.08, 5.7), ha="left")
sh.sym("box", 5.2, 4.9, tag="GEN-E-01", tag_pos=None, w=1.6, h=0.6, allow_text_over=True, ref=True); sh.t(5.2, 4.97, "GEN-E-01", size=6.5, weight="bold", ha="center", role="tag", in_symbol=True); sh.t(5.2, 4.79, "standby generator", size=6, ha="center", role="ref", in_symbol=True)
sh.sym("box", 2.0, 9.6, tag="PV-E-01", tag_pos=None, w=2.4, h=0.5, allow_text_over=True, ref=True); sh.t(2.0, 9.63, "PV-E-01", size=6.5, weight="bold", ha="center", role="tag", in_symbol=True); sh.t(2.0, 9.5, "solar field (option), see D-202", size=6, ha="center", role="ref", in_symbol=True)
sh.hold(5.2, 4.3, "Earth twin site within the Fresno area, layout and setbacks", "OI-200", ha="center")
rows = [("Design day dry bulb, 0.4% (F)", "104", "E-094"), ("Design day dry bulb, 0.4% (C)", "40", "E-094"), ("Outside air pressure at site (kPa)", f"{E94['R1']['p_out_kPa']}", "E-094"),
        ("True room pressure (kPa)", "56.5", "REQ-011"), ("Net crushing load, operating (kPa)", f"{E94['R1']['dp_operating_kPa']}", "E-094"), ("Net crushing load, full vacuum (kPa)", f"{E94['R1']['dp_full_vacuum_kPa']}", "E-094"),
        ("Chamber steel shell, full vacuum (mm)", f"{E94['R1']['shells']['steel_full_vacuum']['t_mm']}", "E-118"), ("Chamber inside diameter (m)", "7.64", "E-118"), ("Chamber cylinder length (m)", f"{json.load(open('../E331/results_E331.json'))['R1']['length_m']}", "E-331"), ("True room crop area, earlier plan; 86.7 to 90.6 lit now (m2)", "80.6", "C-225"),
        ("Metabolic simulator O2 uptake (kg/d)", f"{E94['R4']['crew_o2_kg_d']}", "E-094"), ("Metabolic simulator CO2 output (kg/d)", f"{E94['R4']['crew_co2_kg_d']}", "E-094"),
        ("Heat to reject, every load (kW)", r1(P10E["heat_kW"]), "E-561"), ("Water an evaporative cooler would use (t/d)", r1(P10E["heat_kW"] * 86400 / 2.43e6), "E-561")]
sh.table(11.0, 10.0, ["Item", "Value", "Source"], rows, [3.1, 0.9, 0.7], src_rows=[[r[2]] for r in rows], size=6.2, title="Earth twin site basis")
notes(sh, 11.0, 6.95, [("On Earth the outside air pushes in on the true-pressure room, so it is built as a ring-stiffened vacuum chamber, not as the flight shell; it tests the inside of the base (E-094).", ["E-094"]),
  ("The commons and the other three growth rooms run at normal air with the same crops, racks and loops (DR-33).", ["DR-33"]),
  ("Air-cooled chillers with a dry cooler bank, not a cooling tower, so no water is drawn in the Central Valley (DR-34, D-409).", ["DR-34", "E-138"]),
  ("VC-E-01 is 7.64 m inside, the flight gas circle, with the flight liner on 0.10 m frames inside it, so the room matches a flight growth room (7.40 m room circle, 6.94 m floor, same gas per metre); the T rings are outside (E-118).", ["E-118"]),
  ("Crew enter the true room only through the lock; the step from normal air to 56.5 kPa needs a decompression procedure (held).", ["REQ-011"])], w=5.6)
save(sh, "D-402_Earth_twin_site_plan", holdpos=(0.6, 3.6), holdw=[0.6, 4.4, 0.7], keypos=(0.6, 2.4), keycols=2, keycolw=2.6)

# ---------------- D-410 (E-132): robotic harvest work cell, typical growth room ----------------
E132 = json.load(open("../E485/tables/E132.json")); E132A = json.load(open("../E369/sb_P10/E132/results_E132_A1.json"))
from matplotlib.patches import Rectangle as _R4, Circle as _C4
sh = S("D-410"); sh.scale = "As noted"
head(sh, "Plants come to the machine: trays are brought to a fixed cell in the work area instead of a robot searching crowded rows. Typical for G1 to G4 (plan of variant L, the baseline).")
s132 = ["E-132"]; KP = 1 / 0.9; WA = SZ["tier"]["work_area_m"]; FW = SZ["growth"]["floor_width"]
PX, PY = 4.6, 7.0  # plan centre (room axis, work-area centre)
P = lambda x, y: (PX + x * KP, PY + y * KP)
def box(x0, y0, x1, y1, fc="#f4f6f7", ec="k", lw=1.0, ls="-", z=4):
    a = P(x0, y0); b = P(x1, y1); sh.ax.add_patch(_R4(a, b[0] - a[0], b[1] - a[1], fc=fc, ec=ec, lw=lw, ls=ls, zorder=z))
hy = WA / 2; RUN = 0.8  # length of rack run shown beyond the work area each side
# rack rows (ends of both half-runs) and corridors
for x0, x1 in _RKE:
    for sgn in (-1, 1):
        y0, y1 = (hy, hy + RUN) if sgn > 0 else (-hy - RUN, -hy)
        box(x0, y0, x1, y1, fc="#e9f7ef", ec="#1e8449", lw=0.8)
# floor edges and work-area limits
for sx in (-1, 1):
    sh.ax.plot([P(sx * FW / 2, -hy - RUN)[0]] * 2, [P(0, -hy - RUN)[1], P(0, hy + RUN)[1]], color="k", lw=1.4, zorder=5)[0].set_gid("section")
for sy in (-1, 1):
    sh.ax.plot([P(-FW / 2, 0)[0], P(FW / 2, 0)[0]], [P(0, sy * hy)[1]] * 2, color="#7f8c8d", lw=0.6, ls="--", zorder=3)[0].set_gid("section")
# crew lanes (kept clear)
for xc in (-2.21, 0.0, 2.21):
    box(xc - 0.5, -hy, xc + 0.5, hy, fc="#fdfefe", ec="#b03a2e", lw=0.6, ls=":", z=2)
# stations (variant L): x0, y0, x1, y1, tag
ST = [(-1.455, -0.712, -0.755, -0.012, "WSH-Gn"), (-1.455, 0.012, -0.755, 0.712, "RSD-Gn"), (0.505, -0.712, 1.705, 0.088, "TSD-Gn"), (0.805, 0.112, 1.405, 0.712, "PCK-Gn"),
      (-3.34, -1.30, -2.74, -0.30, "CUT-Gn"), (-3.34, 0.0, -2.74, 0.65, "BIN-Gn"), (2.74, -1.30, 3.34, -0.15, "BNC-Gn"), (2.79, 0.05, 3.29, 0.60, "BIN-R-Gn")]   # E-519
for x0, y0, x1, y1, tg in ST:
    box(x0, y0, x1, y1); cx, cy = P((x0 + x1) / 2, (y0 + y1) / 2)
    sh.t(cx, cy, tg, size=6, weight="bold", ha="center", va="center", role="tag", rotation=90 if (x1 - x0) < 0.65 else 0)
# drum circle inside TSD
_c = P(0.705, -0.612); sh.ax.add_patch(_R4(_c, 0.8 * KP, 0.6 * KP, fill=False, ec="#5d6d7e", lw=0.7, zorder=5))
# tray elevators at the tier row ends (rows 2 to 5), both halves
for xc in (-1.4225, -0.7875, 0.7875, 1.4225):
    for sgn in (-1, 1): box(xc - 0.275, sgn * 1.0515 - 0.305, xc + 0.275, sgn * 1.0515 + 0.305, fc="#d5f5e3", ec="#1e8449", lw=0.9, z=5)
for xc in (-1.105, 1.105):   # one mast between each two lifts
    for sgn in (-1, 1): box(xc - 0.02, sgn * 1.0515 - 0.06, xc + 0.02, sgn * 1.0515 + 0.06, fc="#1e8449", ec="#1e8449", lw=0.6, z=6)
# handoff shelves, one each side, far end of the outer rows
for xc in (-2.985, 2.985): box(xc - 0.275, 0.7465, xc + 0.275, 1.3565, fc="#fef9e7", ec="#9a7d0a", lw=0.9, z=5)
# gantry rails and bridge (overhead, dash-dot)
for xr in (-3.346, 3.346):
    sh.ax.plot([P(xr, 0)[0]] * 2, [P(0, -hy)[1], P(0, hy)[1]], color="#1f618d", lw=1.6, ls="-.", zorder=7)[0].set_gid("section")
sh.ax.plot([P(-3.346, 0)[0], P(3.346, 0)[0]], [P(0, -0.09)[1]] * 2, color="#1f618d", lw=1.2, ls="-.", zorder=7)[0].set_gid("section")
# plan labels (outside the drawn shapes)
sh.t(P(0, hy + RUN)[0], P(0, hy + RUN)[1] + 0.12, "toward the far head (half-run beyond)", size=6, ha="center", role="ref")
sh.t(P(0, -hy - RUN)[0], P(0, -hy - RUN)[1] - 0.2, "toward the hatch head (half-run beyond)", size=6, ha="center", role="ref")
def dimp(x0, y0, x1, y1, txt, off=(0, 0.07), rot=0, ha="center", src=s132):
    sh.ax.annotate("", xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle="<|-|>,head_length=0.35,head_width=0.12", color="#333333", lw=0.7), zorder=8)
    sh.t((x0 + x1) / 2 + off[0], (y0 + y1) / 2 + off[1], txt, size=6, src=list(src), role="label", ha=ha, rotation=rot, va="bottom" if not rot else "center")
_xl = P(FW / 2, 0)[0] + 0.25
dimp(_xl, P(0, -hy)[1], _xl, P(0, hy)[1], f"work area {f2(WA)} m", off=(0.07, 0), rot=90, ha="left", src=("DR-46",))
sh.hold(_xl + 0.25, P(0, hy)[1] - 0.1, "Harvest cell hardware: gantry, drum, stations; mass and reliability", "OI-232", ha="left")
_yb = P(0, -hy - RUN)[1] - 0.45
dimp(P(-FW / 2, 0)[0], _yb, P(FW / 2, 0)[0], _yb, f"floor {f2(FW)} m", off=(0, -0.17), src=("E-113",))
sh.t(_xl + 0.25, P(0, -0.09)[1], "GHR-Gn", size=6.5, weight="bold", ha="left", va="center", role="tag")
sh.t(_xl + 0.25, P(0, -0.09)[1] - 0.14, "gantry overhead", size=6, ha="left", va="center", role="ref")
# key for the plan
yk = 3.78
for i, (fc, ec, ls, txt) in enumerate((("#e9f7ef", "#1e8449", "-", "rack rows RK-Gn (ends shown)"), ("#d5f5e3", "#1e8449", "-", "tray elevator TEL-Gn (8)"),
                                       ("#fef9e7", "#9a7d0a", "-", "handoff shelf HS-Gn (2)"), ("#fdfefe", "#b03a2e", ":", "crew lane, kept clear (3)"))):
    xk = 0.55 + i * 1.9; sh.ax.add_patch(_R4((xk, yk - 0.05), 0.25, 0.14, fc=fc, ec=ec, ls=ls, lw=0.8, zorder=4)); sh.t(xk + 0.32, yk - 0.03, txt, size=6, role="ref")
sh.ax.plot([0.55 + 4 * 1.9, 0.8 + 4 * 1.9], [yk + 0.02] * 2, color="#1f618d", lw=1.4, ls="-.", zorder=4)[0].set_gid("key"); sh.t(0.87 + 4 * 1.9, yk - 0.03, "gantry rails, overhead", size=6, role="ref")
sh.t(0.45, 10.0, "Plan of the work area, variant L (1 in = 0.9 m)", size=8, weight="bold", role="ref")
# ---- section across the work area (looking toward the far head)
KS4 = 1 / 1.5; SXc, SYc = 12.55, 7.15
Q = lambda x, y: (SXc + x * KS4, SYc + y * KS4)  # y measured from the vessel axis
RL = SZ["growth"]["room_circle_D"] / 2
sh.ax.add_patch(_C4(Q(0, 0), RL * KS4, fill=False, ec="#7f8c8d", lw=0.8, ls="--", zorder=3))
fyl = -1.275; hwf = FW / 2
sh.ax.plot([Q(-hwf, 0)[0], Q(hwf, 0)[0]], [Q(0, fyl)[1]] * 2, color="k", lw=1.5, zorder=5)[0].set_gid("section")
def rq(x0, y0, x1, y1, fc, ec, lw=0.8, ls="-", z=4):
    a = Q(x0, y0); b = Q(x1, y1); sh.ax.add_patch(_R4(a, b[0] - a[0], b[1] - a[1], fc=fc, ec=ec, lw=lw, ls=ls, zorder=z))
# racks beyond (lower) and tier beyond, dashed
for x0, x1 in _RKE:
    rq(x0, fyl, x1, fyl + 2.25, "none", "#1e8449", ls="--", z=3)
for x0, x1 in _RKE[1:5]:
    rq(x0, fyl + SZ["tier"]["base_m"], x1, fyl + SZ["tier"]["top_m"], "none", "#1e8449", ls="--", z=3)
# gantry: rails at 2.50 m, bridge 0.30 m deep, carriage and vertical axis
RAIL = 2.50
for xr in (-3.346, 3.346): rq(xr - 0.08, fyl + RAIL, xr + 0.08, fyl + RAIL + 0.12, "#1f618d", "#1f618d", z=6)
rq(-3.346, fyl + RAIL - 0.30 + 0.12, 3.346, fyl + RAIL + 0.12, "#d6eaf8", "#1f618d", lw=1.0, z=6)
rq(0.95, fyl + 0.95, 1.2, fyl + RAIL - 0.18, "#d6eaf8", "#1f618d", lw=0.9, z=6)
rq(0.505, fyl, 1.705, fyl + 0.9, "#f4f6f7", "k", z=5)
# crew figure envelope in the middle lane
rq(-0.25, fyl, 0.25, fyl + 1.9, "none", "#b03a2e", lw=0.7, ls=":", z=5)
# dimensions
dq = lambda x, y0, y1, txt, side=1, src=s132, ty=None: (sh.ax.annotate("", xy=Q(x, y1), xytext=Q(x, y0), arrowprops=dict(arrowstyle="<|-|>,head_length=0.35,head_width=0.12", color="#333333", lw=0.7), zorder=8),
                                                sh.t(Q(x, 0)[0] + 0.06 * side, ((Q(0, y0)[1] + Q(0, y1)[1]) / 2) if ty is None else Q(0, ty)[1], txt, size=6, src=list(src), role="label", ha="left" if side > 0 else "right", va="center", rotation=90))
dq(-2.21, fyl, fyl + RAIL - 0.18, f"{f2(RAIL - 0.18)} m under the bridge", side=1)
dq(2.21, fyl, fyl + 1.9, f"{f2(1.9)} m crew", side=1)
dq(0.0, fyl, fyl + SZ["growth"]["crown_above_floor"], f"crown {f2(SZ['growth']['crown_above_floor'])} m", side=-1, src=("E-113",), ty=fyl + 3.75)
sh.t(SXc, SYc + RL * KS4 + 0.12, "Section across the work area (1 in = 1.5 m)", size=8, weight="bold", ha="center", role="ref")
sh.t(Q(3.9, 0)[0], Q(0, fyl + RAIL)[1] + 0.05, "GHR-Gn rail", size=6, weight="bold", role="tag", ha="left", va="center")
sh.t(Q(3.9, 0)[0], Q(0, fyl + 3.6)[1], "tier beyond", size=6, role="ref", ha="left", va="center")
resolved_hold(sh, "Tier block schedule and elevator duty", "OI-234", "(E-141); block table on D-410"); resolved_new(sh, _H156, "(E-369, E-370, DR-117): bigger crop plan, see D-410 to D-414")
sh.t(Q(3.9, 0)[0], Q(0, fyl + 3.3)[1], "blocks: see table", size=6, src=["E-141"], role="label", ha="left", va="center")
sh.t(Q(3.9, 0)[0], Q(0, fyl + 0.45)[1], "TSD-Gn drum", size=6, weight="bold", role="tag", ha="left", va="center")
sh.hold(Q(3.9, 0)[0], Q(0, fyl + 0.15)[1], "Drum design for low gravity", "OI-233", ha="left")
# ---- tables
R = E132["rooms"]
y = sh.table(0.45, 3.4, ["Room", "Trays harvested per day", "Gantry busy (%)", "Gantry busy, slow case (%)", "Fresh harvest (kg per day)", "Crew time left (h per day)"],
             [(n, f2(R[n]["nominal"]["harvests_per_day"]), f1(100 * R[n]["nominal"]["gantry_util"]), f1(100 * R[n]["high"]["gantry_util"]), f1(R[n]["nominal"]["fresh_kg_per_day"]), f2(R[n]["nominal"]["crew_resid_h"])) for n in ("G1", "G2", "G3", "G4")],
             [0.5, 1.4, 0.95, 1.5, 1.45, 1.4], src_rows=[["E-132", "E-485"]] * 4, size=6.2, rowh=0.17, title="Workload per room (E-132; trays on the racks, E-485)")
G9 = E132["R9"]; E141 = json.load(open("../E523/E141.json")); K41 = E141["K1_K3"]; T41 = E141["T2_T5"]
_CN = dict(white_potato="potato", sweet_potato="sweet potato", dry_bean="bean", peanut="peanut", wheat="wheat")
sh.table(7.78, 3.35, ["Room", "Upper tier: blocks of 8 trays", "Block every (d)", "Lift busy (%)"],
    [(n, ", ".join(f"{b} {_CN[c]}" for c, b in T41[n]["blocks"].items() if b), ", ".join(f"{T41[n]['plant_every_d'][c]:g}" for c in T41[n]["plant_every_d"]), f2(100 * T41[n]["elevator_duty"])) for n in ("G1", "G2", "G3", "G4")],
    [0.4, 1.55, 0.75, 0.66], src_rows=[["E-141", "E-523"]] * 4, size=6, rowh=0.15, title="Upper tier blocks and tray elevators (E-141, E-523)")
y = sh.table(0.45, y - 0.42, ["Tuber and pod drum", "Earth", "Mars", "Moon"],
             [("Critical speed (rpm)", f1(G9["earth"]["n_crit_rpm"]), f1(G9["mars"]["n_crit_rpm"]), f1(G9["moon"]["n_crit_rpm"])),
              ("Running speed, 40% of critical (rpm)", f1(G9["earth"]["n_run_rpm"]), f1(G9["mars"]["n_run_rpm"]), f1(G9["moon"]["n_run_rpm"])),
              ("Time per tray (s)", f0(G9["earth"]["drum_s_nominal"]), f0(G9["mars"]["drum_s_nominal"]), f0(G9["moon"]["drum_s_nominal"])),
              ("Fall time over 0.30 m (s)", f2(G9["earth"]["drop_0p3m_s"]), f2(G9["mars"]["drop_0p3m_s"]), f2(G9["moon"]["drop_0p3m_s"])),
              ("Impact, as an Earth drop height (cm)", f1(K41["earth"]["equiv_earth_drop_cm"]), f1(K41["mars"]["equiv_earth_drop_cm"]), f1(K41["moon"]["equiv_earth_drop_cm"])),
              ("Sticking against gravity (x Earth)", f2(K41["earth"]["bond_ratio"]), f2(K41["mars"]["bond_ratio"]), f2(K41["moon"]["bond_ratio"]))],
             [2.4, 0.8, 0.8, 0.8], src_rows=[s132] * 4 + [["E-141"]] * 2, size=6.2, rowh=0.17, title="Low gravity: the drum turns slower and takes longer")
V = json.load(open("../E485/tables/E143v.json"))
yv = sh.table(11.2, 4.45, ["Variant (four rooms)", "Hardware (kg)", "Per crop area (kg/m2)", "Crew (h per day)"],
              [("Base: shuttles in corridors", f"{f0(V['base']['kg'][0])} to {f0(V['base']['kg'][1])}", f"{f1(V['base']['kg_per_m2'][0])} to {f1(V['base']['kg_per_m2'][1])}", f2(V["base"]["crew_h_per_day_4_rooms"])),
               ("L: crew fetch trays (baseline)", f"{f0(V['L']['kg'][0])} to {f0(V['L']['kg'][1])}", f"{f1(V['L']['kg_per_m2'][0])} to {f1(V['L']['kg_per_m2'][1])}", f2(V["L"]["crew_h_per_day_4_rooms"])),
               ("S: one shared cell in C1", f"{f0(V['S']['kg'][0])} to {f0(V['S']['kg'][1])}", f"{f1(V['S']['kg_per_m2'][0])} to {f1(V['S']['kg_per_m2'][1])}", f2(V["S"]["crew_h_per_day_4_rooms"])),
               ("Hand harvest and care (BVAD)", "none", "none", f1(sum(R[n]["nominal"]["crew_bvad_h"] for n in R)))],
              [1.75, 1.2, 1.3, 1.05], src_rows=[["E-143", "E-485"]] * 3 + [["E-132", "E-485"]], size=6.2, rowh=0.17, title="Variants against hand work (catalog masses, E-143; per lit crop area, E-485)")
yn = notes(sh, 5.5, 2.2, [
    ("Cycle: trays come down (elevator or crew) to a shelf; the gantry carries each tray to its station, to the wash, to reseeding and back.", s132),
    ("Gantry drops into a floor zone only when no crew are in it; crew lanes stay clear at all times (D-700 egress).", s132),
    ("Tier half-rows are one block: 8 trays hooked together, drawn out one at a time by the lift (D-414). In the 3D model all 1,023 trays come out.", ["E-132", "E-523"]),
    ("Every station also works by hand at BNC-Gn: a robot fault never strands a crop.", s132),
    ("Every crop, seed to store: table on D-413. Grain is dried and threshed before the mill (D-500).", ["D-500", "E-523"]),
    ("DR-140, E-408: tray cutter for wheat straw; room cameras, one walk a week (HOLD on D-302).", ["E-408"]),
    ("The upper tier carries only crops that store and need no hand work: potato, bean, peanut, wheat. Sweet potatoes (vines trimmed), salad crops and peppers stay low.", ["E-141", "E-523"]),
    ("Drum: low gravity makes impacts gentler but makes wet media cling harder; an Earth bench test proves the first, not the second.", ["E-141"])], title="Notes", w=5.5, size=6.0)
resolved_new(sh, "Per-room light, air, water and feeder tables after wheat moves to G4 (E-482)", "(E-485, DR-199): refitted plan on 15 sheets"); sh.t(11.75, 10.47, "per-room figures: refitted crop plan (E-482, E-485)", size=6, role="ref", va="center", src=["E-485"])
save(sh, "D-410_Robotic_harvest_work_cell", holdpos=(11.2, yv - 0.4), holdw=[0.6, 4.2, 0.7], keypos=(0.45, 0.5))

# ---------------- D-800 (E-131): adoption variants and partner interfaces ----------------
E131 = json.load(open("../E131/results_E131.json")); V131 = {r["vehicle"]: r for r in E131["R2"]}
from matplotlib.patches import Circle as _C8, Rectangle as _R8
sh = S("D-800"); sh.scale = "Sections 1 in = 2.5 m"; head(sh, "How the food system fits each partner's vehicles, power, cabin air, racks, software and communication links. Planning screen E-131, not a partner qualification.")
K8 = 1 / 2.5; s131 = ["E-131"]
def sect(cx, cy, env_D, D_out, R_in, label, sub, tier):
    sh.ax.add_patch(_C8((cx, cy), env_D * K8 / 2, fill=False, ec="#2e86c1", lw=0.9, ls="--", zorder=3))
    sh.ax.add_patch(_C8((cx, cy), D_out * K8 / 2, fc="#f4f6f7", ec="k", lw=1.4, zorder=4))
    fy = cy - 1.275 * K8; hw = math.sqrt(R_in ** 2 - 1.275 ** 2) * K8
    sh.ax.plot([cx - hw, cx + hw], [fy, fy], color="k", lw=1.0, zorder=5)[0].set_gid("section")
    if tier:
        for sx in (-1, 1):
            sh.ax.add_patch(_R8((cx + sx * 1.6 * K8 - (0.6 * K8 if sx > 0 else 0), fy + 2.70 * K8), 0.6 * K8, (4.47 - 2.70) * K8, fc="#d5f5e3", ec="#1e8449", lw=0.8, zorder=6))
    sh.t(cx, cy + env_D * K8 / 2 + 0.16, label, size=7, weight="bold", ha="center", role="ref")
    sh.t(cx, cy + env_D * K8 / 2 + 0.04, sub, size=6, ha="center", role="ref")
    return fy, hw
E140 = json.load(open("../E140/results_E140.json")); R3 = dict(E131["R3"]); E139 = json.load(open("../E139/results_E139.json")); _rz = E139["R1"]["resized"]
R3.update(D_out_m=_rz["D_out_m"], R_in_m=_rz["R_in_m"], floor_width_m=_rz["floor_width_m"], crown_above_floor_m=_rz["crown_m"], area_per_vessel_m2=_rz["area_per_vessel_m2"], vessels_needed=_rz["vessels_needed"], growth_shell_change_pct=_rz["shell_change_pct"])
cy8 = 7.75
fyA, hwA = sect(2.15, cy8, 8.0, SZ["growth"]["D"], SZ["growth"]["R_in"], "Section A: native vessel in an 8.0 m usable bay", "SpaceX Starship (NASA lander cargo envelope is smaller, see Section C)", True)
fyB, hwB = sect(5.55, cy8, 6.23, R3["D_out_m"], R3["R_in_m"], "Section B: slim variant in a 6.23 m usable envelope", "Blue Origin New Glenn 7 m fairing, narrowest published station (E-139)", False)
def dim8(x0, x1, y, txt, src=s131):
    sh.ax.annotate("", xy=(x1, y), xytext=(x0, y), arrowprops=dict(arrowstyle="<|-|>,head_length=0.35,head_width=0.12", color="#333333", lw=0.7), zorder=7)
    sh.t((x0 + x1) / 2, y - 0.14, txt, size=6, src=list(src), role="label", ha="center")
dim8(2.15 - SZ["growth"]["D"] * K8 / 2, 2.15 + SZ["growth"]["D"] * K8 / 2, cy8 - 1.80, f"vessel {f2(SZ['growth']['D'])} m outside", ("E-113",))
dim8(2.15 - hwA, 2.15 + hwA, cy8 - 2.15, f"floor {f2(SZ['growth']['floor_width'])} m wide", ("E-113",))
dim8(5.55 - R3["D_out_m"] * K8 / 2, 5.55 + R3["D_out_m"] * K8 / 2, cy8 - 1.80, f"vessel {f2(R3['D_out_m'])} m outside", ("E-139",))
dim8(5.55 - hwB, 5.55 + hwB, cy8 - 2.15, f"floor {f2(R3['floor_width_m'])} m wide", ("E-139",))
sh.t(2.15, cy8 - 2.48, f"upper tier kept (crown {f2(SZ['growth']['crown_above_floor'])} m above floor)", size=6, src=["E-113", "DR-46"], role="label", ha="center")
sh.t(5.55, cy8 - 2.48, f"no upper tier (crown {f2(R3['crown_above_floor_m'])} m; tier needs {f2(4.57)} m)", size=6, src=["E-139"], role="label", ha="center")
sh.t(0.45, cy8 - 2.85, "Dashed circle: usable launch envelope. Solid circle: pressure vessel. Green: upper rack tier.", size=6, role="ref")
yS = cy8 - 3.15
sh.table(0.45, yS, ["Slim variant (Section B)", "Value"], [
    ("Growth vessels for the same growing area", f"{R3['vessels_needed']} (now 4)"),
    ("Growing area per vessel, plan of E-139 (m2)", f"{f1(R3['area_per_vessel_m2'])} (base {f1(R3['baseline_area_per_vessel_m2'])})"),
    ("Growth shell metal, less than now (%)", f"{f1(-R3['growth_shell_change_pct'][0])}"),
    ("Each loaded vessel at 6.0 m, E-131 (t)", f"{f1(R3['each_vessel_t'][0])} to {f1(R3['each_vessel_t'][1])}"),
    ("Keep the upper tier: floor lowered to " + f2(E140["R2"]["floor_below_axis_m"]) + " m below the axis", f"floor {f2(E140['R2']['floor_width_m'])} m, {E140['R2']['check_full_length_tier']['vessels']} vessels; tanks leave the underfloor"),
    ("On a NASA cargo lander", "too long; see Section C")], [3.2, 2.6], src_rows=[["E-139"], ["E-139"], ["E-139"], s131, ["E-140"], ["E-140"]], size=6.2, rowh=0.17, title=None)
resolved_hold(sh, "Slim route: commons, lander deck mount, upper tier", "OI-228", "(E-140); answered on D-800 Section C")
# Section C (E-140): short slim vessel upright in NASA's lander cargo envelope, 1 in = 3.5 m
K9 = 1 / 4.0; cx9, y09 = 7.45, 0.42; EW, EH = 6.35 * K9, 8.8 * K9; Dv9 = 5.9 * K9; Lv9 = E140["R1"]["L_max_m"] * K9; hd9 = 5.9 / 4 * K9; ad9 = 0.30 * K9
sh.ax.add_patch(_R8((cx9 - EW / 2, y09), EW, EH, fill=False, ec="#2e86c1", lw=0.9, ls="--", zorder=3))
sh.ax.add_patch(_R8((cx9 - 0.45 * Dv9, y09), 0.9 * Dv9, ad9, fc="#d6dbdf", ec="k", lw=0.6, zorder=4))
_th = [math.pi * i / 40 for i in range(41)]
_pts = [(cx9 + Dv9 / 2 * math.cos(t), y09 + ad9 + hd9 - hd9 * math.sin(t)) for t in _th[::-1]][::-1]
_bot = [(cx9 + Dv9 / 2 * math.cos(t), y09 + ad9 + hd9 - hd9 * math.sin(t)) for t in _th]
_top = [(cx9 - Dv9 / 2 * math.cos(t), y09 + ad9 + Lv9 - hd9 + hd9 * math.sin(t)) for t in _th]
_poly = _bot + [(cx9 - Dv9 / 2, y09 + ad9 + Lv9 - hd9)] + _top[::-1][::-1]
from matplotlib.patches import Polygon as _P9
sh.ax.add_patch(_P9(_bot + _top, closed=True, fc="#f4f6f7", ec="k", lw=1.4, zorder=4))
_ycg = y09 + 4.5 * K9
sh.ax.plot([cx9 - EW / 2 - 0.05, cx9 + EW / 2 + 0.05], [_ycg, _ycg], color="#c0392b", lw=0.8, ls="-.", zorder=6)[0].set_gid("section")
sh.ax.plot([cx9 - EW / 2 - 0.05, cx9 + EW / 2 + 0.05], [y09, y09], color="k", lw=1.0, zorder=6)[0].set_gid("section")
sh.t(cx9 - EW / 2, y09 + EH + 0.16, "Section C: short slim vessel, NASA cargo lander", size=7, weight="bold", ha="left", role="ref")
sh.t(cx9 - EW / 2, y09 + EH + 0.04, "NASA HLS-IRD-010 Rev C envelope, 1 in = 4 m (E-140)", size=6, ha="left", role="ref")
sh.t(cx9 + EW / 2 + 0.08, _ycg, "centre of mass limit 4.5 m", size=6, src=["E-140"], role="label", ha="left", va="center")
sh.t(cx9 + EW / 2 + 0.08, y09 + EH - 0.05, "envelope 6.35 x 8.8 m", size=6, src=["E-140"], role="label", ha="left", va="center")
sh.t(cx9 + EW / 2 + 0.08, y09 + 0.06, "lander interface; adapter 0.30 m", size=6, src=["E-140"], role="label", ha="left", va="center")
sh.t(cx9, y09 + ad9 + Lv9 * 0.62, f"vessel 5.90 x {f2(E140['R1']['L_max_m'])} m", size=6, src=["E-140"], role="label", ha="center", va="center")
# right column tables
XR = 7.35
y = sh.table(XR, 9.85, ["Vehicle (cargo landed)", "Cargo (t)", "Usable envelope (m)", "Our vessels fly", "Flights", "Source"], [
    (n, (f"{V131[k]['cargo_t']:g}" if k != "NASA HLS cargo landing" else "15"), ((("6.35 wide, 8.8 high") if (abs(V131[k]['usable_D_m'] - 6.3) < 1e-6 or k == "NASA HLS cargo landing") else f1(V131[k]['usable_D_m'])) if V131[k]['usable_D_m'] else "not published"), ("as halves" if k == "Starship cargo (SpaceX)" else ("yes" if (V131[k]["native_vessels_fly"] and k != "NASA HLS cargo landing") else "no")), fl, srcl)
    for n, k, fl, srcl in [
        ("Starship cargo", "Starship cargo (SpaceX)", "about 12 (vessels)", "SpaceX"),
        ("NASA lander, cargo version", "NASA HLS cargo landing", f"short slim, {E140['R6']['landings_with_tier']}; or kits, 2 to 3", "NASA IRD"),
        ("Blue Moon Mark 2, reusable", "Blue Moon MK2 cargo, reusable", f"short slim, {E140['R6']['landings_with_tier']}; or kits, 1 to 2", "Blue Origin"),
        ("Blue Moon Mark 2, one way", "Blue Moon MK2 cargo, one way", f"short slim, {E140['R6']['landings_with_tier']}; or kits, 1 to 2", "Blue Origin"),
        ("Blue Moon Mark 1", "Blue Moon MK1", "kits, 6 to 11", "Blue Origin"),
        ("Argonaut (Europe)", "ESA Argonaut", "kits, 11 to 21", "Europe"),
        ("CLPS, Moon Base phase 1", "CLPS lander, Moon Base Phase 1", "kits, 9 to 16", "NASA"),
        ("CLPS, phase 2", "CLPS lander, Phase 2", "kits, 4 to 7", "NASA"),
        ("CLPS, phase 3", "CLPS lander, Phase 3", "kits, 3 to 4", "NASA")]],
    [1.75, 0.6, 1.15, 0.95, 1.9, 0.85], src_rows=[s131, ["E-140"], ["E-140"], ["E-140"]] + [s131] * 5, size=6.2, rowh=0.17, title="Delivery: what each vehicle carries (food-system scope)")
resolved_hold(sh, "New Glenn usable envelope diameter (assumed value)", "OI-227", "(E-139); published envelope used, see D-800")
sh.t(XR, y - 0.13, "Kits carry the fit-out only (racks, lights, pumps), 20% margin; the partner lands the vessel. Mark 2 rows use the NASA lander cargo envelope (planning choice).", size=6, role="ref")
y = sh.table(XR, y - 0.45, ["Cabin air case", "Pressure (kPa)", "Oxygen (%)", "PIO2 (mmHg)", "Meets 128 mmHg", "Shell thickness ratio"], [
    ("NASA exploration (our case A)", "56.5", "34", f1(E131["R4"][0]["PIO2_mmHg"]), "yes", "1.00"),
    ("Our case B", "66.2", "28.5", f1(E131["R4"][1]["PIO2_mmHg"]), "yes", "1.00"),
    ("10.2 psia", "70.3", "26.5", f1(E131["R4"][2]["PIO2_mmHg"]), "no: needs 26.7", f2(E131["R4"][2]["shell_thickness_ratio"])),
    ("Sea level (space stations)", "101.3", "21", f1(E131["R4"][3]["PIO2_mmHg"]), "yes", f2(E131["R4"][3]["shell_thickness_ratio"]))],
    [1.75, 0.95, 0.75, 0.85, 1.05, 1.3], src_rows=[s131] * 4, size=6.2, rowh=0.17, title="Cabin air: partner atmospheres against our oxygen rule")
R5, R6, R7 = E131["R5"], E131["R6"], E131["R7"]
y = sh.table(XR, y - 0.45, ["Interface", "Partner standard", "Our side", "Fit"], [
    ("Power at the loads", "ISPSIS, 120 V dc", "120 V dc (DR-14)", "native"),
    ("Partner 120 V dc feed", "ISPSIS converter", f"{f0(R5['I_at_120V_A'])} A growth only; 2,787 A peak; feeder x {f2(R5['feeder_mass_ratio_120_vs_160'])}", "variant"),
    ("Docking hatch HT-SP-01", "IDSS 800 mm; study 1.02 x 1.52", "all pass the study door, D-421", "HOLD"),
    ("Flight software", "NASA cFS, open source", "CTL-Gn and CTL-SP as cFS apps", "variant"),
    ("Communications", "LunaNet specification", "through the host habitat link", "variant"),
    ("Station rack", "ISPR, 3 to 12 kW, 700 kg", f"{f2(R7['area_m2'])} m2, {f0(R7['outfit_kg'][1])} kg, {f1(R7['power_kW'])} kW", "variant"),
    ("Moon Base phase 1 seed", "5 kW power target", f"{f1(R6['area_m2'])} m2 on 2.5 kW, {f0(R6['mass_kg'][1])} kg", "variant")],
    [1.55, 1.6, 2.75, 0.6], src_rows=[s131] * 7, size=6.2, rowh=0.17, title="Interfaces and small variants")
sh.hold(XR + 6.6, y + 4 * 0.17 + 0.085, "Habitat hatch HT-SP-01 size: IDSS passage or larger", "OI-226", ha="left")
resolved_hold(sh, "Station rack power limit for the rack variant", "OI-229", "(E-139); rack variant fits the smallest rack location")
y = notes(sh, XR, y - 0.3, [
    ("Native fit: a whole 17.52 m vessel is too long for Starship's standard volume, which narrows above 8 m (E-104, E-197), so each vessel flies as two bolted halves (DR-39, DR-77; " + (resolved_new(sh, "Growth vessel length for the Starship payload volume", "(E-198, DR-77): bolted halves (DR-39) fit") or "HOLD 148 resolved") + "); about twelve vessel flights: eight growth halves, two commons halves, two carrying the three spine pieces (E-198, E-484).", s131 + ["E-197", "E-198", "E-484"]),
    ("Slim variant: seven 5.9 m growth vessels carry the growing area of four 7.7 m vessels, with no upper tier; 5.9 m, not 6.0 m, because the published New Glenn envelope is 6.23 m at its narrowest (E-139).", ["E-139"]),
    ("Lander route: NASA's cargo rule (6.35 m wide, 8.8 m high, 15 t, centre of mass at most 4.5 m up) cuts slim vessels to 8.4 m long, so the slim route needs many short vessels (Section C); the native design needs Starship.", ["E-140"]),
    ("Fit-out kits: small landers carry racks, lights and pumps into a pressure vessel landed by a partner.", s131),
    ("Safety layer SIS-01 stays hardwired and outside any partner software (D-600).", ["D-600"]),
    ("Engagement: published openly; tailored help only to Artemis Accords partners not under United States sanctions.", s131),
    ("Residue loop: hand-off to a partner loop of the MELiSSA type is not designed yet.", s131)], title="Notes", w=9.3, size=6.2)
sh.hold(XR + 7.0, y + 0.173 * 2 + 0.03, "Engagement rule reviewed by a lawyer (not legal advice)", "OI-231", ha="left")
sh.hold(XR + 7.0, y + 0.173 + 0.03, "Residue hand-off to a partner loop (MELiSSA type)", "OI-230", ha="left")
_sc = E140["R3"]; _n = E140["R6"]
y9 = sh.table(9.75, 2.9, ["Short slim route (Section C)", "Value"], [
    ("Growth vessels, tier kept or not", f"{_sc['with_tier']['vessels']} or {_sc['no_tier']['vessels']}"),
    ("Commons vessels, spine segments", f"{_sc['commons_vessels']}, {_sc['spine_segments']}"),
    ("Landings in all (Starship: about 12)", f"{_n['landings_with_tier']} to {_n['landings_no_tier']}"),
    ("Each growth vessel (t; limit 15)", f"{f1(_sc['no_tier']['mass_t'])} to {f1(_sc['with_tier']['mass_t'])}"),
    ("Tanks and pumps under the floor", "do not fit")], [1.75, 0.6], src_rows=[["E-140"]] * 5, size=6, rowh=0.15, title=None)
sh.hold(9.75 + 2.35 + 0.1, 2.9 - 0.075, "Short slim route: shared water plant (tanks and pumps)", "OI-244", ha="left")
save(sh, "D-800_Adoption_variants_interfaces", holdpos=(0.45, 2.85), holdw=[0.6, 4.6, 0.7], keypos=(0.45, 2.95))
exec(open("d801_section_go.py").read())
exec(open("d802_section_go.py").read())
exec(open("d803_section_ha.py").read())
exec(open("d804_section_gp.py").read())
exec(open("d805_section_gq.py").read())
exec(open("d807_section_gv.py").read())

# ---------------- D-411 to D-414 (E-133): robotic harvest drawing records, built from harvest_model.json ----------------
HM = json.load(open("../E523/harvest_model_v6.json"))
for _d in HM["devices"]:   # E-482 (review F3) [CL]: stations behind their own hardwired contactor
    if _d["tag"] in ("PCK-Gn", "WSH-Gn", "RSD-Gn"): _d["safety"] = (["SF-48"] if _d["tag"] == "PCK-Gn" else []) + ["SF-49", "SF-53", "SF-54", "SF-55"]
    if _d["tag"] == "SR-HV-Gn": _d["safety"] = _d["safety"] + ["SF-55"]
_k = [i for i, d in enumerate(HM["devices"]) if d["tag"] == "K-STO-HV-Gn"][0]; _n2 = json.loads(json.dumps(HM["devices"][_k])); _n2.update(tag="K-STO2-HV-Gn", safety=["SF-49", "SF-53", "SF-55"], circuit="E-HVGn-05"); _n2["o2"]["contacts"] = "hermetically sealed dc contactor"; HM["devices"].insert(_k + 1, _n2)
for _c in HM["circuits"]:
    if _c["id"] == "E-HVGn-05": _c["to"] = "PCK-Gn, WSH-Gn, RSD-Gn, through K-STO2-HV-Gn"
for _s in HM["sequence"]:   # E-519
    if _s["id"] == "S2": _s["do"] = "Upper row: one TEL-Gn at a time draws the hooked row one place and lowers its front tray to 0.90 m. Lower tray: crew set it on HS-Gn (about 2 min; the robot waits)"
    if _s["id"] == "S7": _s["do"] = "New upper tray waits on another lift at 2.82 m until all 8 old ones are out, then the row is pushed in. Robot may not cross until ZSE-HV-Gn shows lifts up"
HD = {d["tag"]: d for d in HM["devices"]}; s133 = ["E-133"]
def hl(x, y, item, oi, lab):
    sh.hold(x, y, item, oi, ha="left"); sh.t(x + 0.52, y, lab, size=6, ha="left", va="center", role="ref")
from matplotlib.patches import Rectangle as _R5, Circle as _C5, Polygon as _P5
# ---- D-411 equipment list and ratings
sh = S("D-411"); head(sh, "Every part of the harvest cell (variant L, DR-49) with its job, ratings, power circuit, control path, safety functions and sequence steps. Built from harvest_model.json (E-133).")
SHORT = {"GHR-Gn": ("Overhead gantry robot", "Carries trays; holds the tools", "travel 6.45 x 2.73 m, stroke 2.00 m, 25 kg, 0.5 and 0.3 m/s, peak 1.5 kW, 398 to 531 kg"),
         "EOT-Gn": ("Tool set and changer", "Tray gripper, knife, picker, uprooter", "4 tools; wrist turns 180 deg; grips a tray by its side wall, 20 kg; picker 24 s per fruit, 18 to 61% success"),
         "TEL-Gn": ("Tray elevators (8)", "Draw upper rows, lower trays", "8 units, 20 kg, 1.92 m at 0.2 m/s, peak 0.15 kW, 34 to 42 kg plus 5 kg row drive; wait at 2.82 m"),
         "TSD-Gn": ("Tuber and pod drum", "Tumbles tubers and pods free of media", "radius 0.30 m, length 0.80 m, mesh 8 mm, 21.8 / 13.4 / 8.9 rpm, 0.2 to 0.4 kW"),
         "CUT-Gn": ("Cutting and bagging table", "Wheat, beans, leafy crops", "1.0 x 0.6 m; gantry holds the knife"),
         "PCK-Gn": ("Fruit picking stand", "Turns pepper trays for the picker", "0.6 x 0.6 m; turntable 0.05 kW"),
         "WSH-Gn": ("Tray wash", "Rinses each empty tray", "0.7 x 0.7 m; 5 L water per tray; pump 0.1 kW"),
         "RSD-Gn": ("Reseed station", "Seed or plugs into the clean tray", "0.7 x 0.7 m; 0.05 kW"),
         "BIN-Gn": ("Produce bins", "To the galley and mill", "0.6 x 0.65 m"),
         "BIN-R-Gn": ("Residue bin", "Roots, straw, media to D-500", "0.5 x 0.55 m"),
         "BNC-Gn": ("Crew bench", "Hand mode for every task", "0.6 x 1.15 m"),
         "HS-Gn": ("Handoff shelves (2)", "Crew set lower trays here", "2 shelves at 0.90 m, one each side, 0.55 x 0.61 m"),
         "TRY-Gn": ("Growing tray", "One tray for every crop; tagged", "0.55 x 0.60 m, 0.33 m2, 20 kg loaded at most; a hook at each end"),
         "CTL-HV-Gn": ("Harvest cell controller", "Runs the sequence; cFS applications", "0.1 kW; schedule from CTL-Gn"),
         "SR-HV-Gn": ("Safety relay", "Opens the contactors on a stop", "hardwired, two channels"),
         "K-STO-HV-Gn": ("Safe torque off contactor", "Cuts drive torque; brakes hold", "on circuits E-HVGn-02 to 04"),
         "K-STO2-HV-Gn": ("Station contactor", "Cuts power to pick, wash, reseed", "on circuit E-HVGn-05; stays shut when crew walk in"),
         "LC-HV-Gn": ("Light curtains (6)", "Crew entering the work area", "one per lane at the work area, looking down from 2.16 m: the last guard (E-547)"),
         "ZS-HV-Gn": ("Floor area scanners (2)", "Which floor zones are occupied", "2 scanners; watch every lane to a striped line 2.2 m out (D-418, E-547)"),
         "ES-HV-Gn": ("Emergency stops (4)", "Hand stop, both sides", "4 stops"),
         "ZSG-HV-Gn": ("Drum guard switch", "Stops the drum if the lid opens", "lid lock until stopped"),
         "ZSE-HV-Gn": ("Elevator gate switches (8)", "Gate open or overtravel stops it", "8 sets"),
         "WT-HV-Gn": ("Tray load cell", "Refuses trays over the limit", "limit 20 kg"),
         "VC-HV-Gn": ("Tool camera", "Finds fruit, tags and tray position", "on the tool head")}
rows = []
for d in HM["devices"]:
    nm, fn, rt = SHORT[d["tag"]]
    rows.append((d["tag"], nm, fn, rt, d["circuit"] if d["circuit"] != "none" else "none", d["control"], ", ".join(d["safety"]) if d["safety"] else "none", ", ".join(d["states"]) if d["states"] else "all (stop path)"))
sh.table(0.45, 9.85, ["Tag", "Part", "Job", "Ratings", "Circuit", "Control", "Safety functions (D-413)", "Steps (D-413)"], rows,
         [0.95, 1.55, 2.2, 4.55, 0.85, 1.25, 2.35, 1.55], src_rows=[s133] * len(rows), size=6.0, rowh=0.152, title="Harvest cell equipment list (typical, G1 to G4)")
y411 = 9.85 - (len(rows) + 1) * 0.152
notes(sh, 0.45, y411 - 0.35, [
    ("Ratings are planning values from E-132 and E-133 unless a source is named; masses and powers are ranges until hardware is chosen (HOLD at right).", s133),
    ("Moving parts stop with spring brakes on any loss of power; no axis can fall (SF-54).", s133),
    ("Every part has an enriched-oxygen route (table at right): sparks and hot surfaces sealed in metal; exposed materials tested at 37% O2 (D-611); brushed motors, nylon, belts and hydrocarbon grease not used.", ["E-142"]),
    ("Steps S0 to S8 and safety functions SF-47 to SF-55 are defined on D-413; power and control paths on D-412; dimensions on D-414.", s133)], title="Notes", w=7.6, size=6.2)
hl(8.5, y411 - 0.35, "Harvest cell hardware: real masses, powers, reliability", "OI-232", "harvest cell hardware")
hl(8.5, y411 - 0.6, "Motor and drive qualification in enriched oxygen", "OI-237", "motor and drive qualification in enriched oxygen")
def _o2s(t):
    for a, b in (("sealed metal housing", "sealed"), ("drive in closed aluminium box", "drive boxed"), ("hermetically sealed", "sealed"), ("torque off done in the drives (solid state)", "solid-state torque off"),
                 ("ETFE cable jackets", "ETFE cables"), ("ETFE cable jacket", "ETFE cable"), ("steel cable carrier (no plastic chain)", "steel cable carrier"), ("PFPE grease in sealed bearings", "PFPE grease"),
                 ("steel lead screw with PFPE grease", "steel screw, PFPE grease"), ("metal housing, glass window", "metal and glass"), ("non-contact (inductive) safety sensors", "non-contact sensors"), ("non-contact (inductive) safety sensor", "non-contact sensor")):
        t = t.replace(a, b)
    return t
_o2r = [(d["tag"], d["o2"]["route"], _o2s(d["o2"].get("motor") or d["o2"].get("contacts") or "none"), _o2s("; ".join(d["o2"]["exposed"])), ", ".join(d["o2"]["tests"]) or "none") for d in HM["devices"] if d["o2"]["route"] != "metal only"]
_yo = sh.table(8.6, 5.08, ["Tag", "Route", "Motor or contacts", "Exposed nonmetals", "Tests (D-611)"], _o2r, [0.9, 1.05, 2.45, 2.45, 1.1], src_rows=[["E-142"]] * len(_o2r), size=6.0, rowh=0.144, title="Enriched-oxygen route for each part (E-142)")
sh.t(8.6, _yo - 0.14, "Metal only, no test: " + ", ".join(d["tag"] for d in HM["devices"] if d["o2"]["route"] == "metal only") + ".", size=6, src=["E-142"], role="ref")
save(sh, "D-411_Harvest_cell_equipment_list", holdpos=(0.45, y411 - 1.75), holdw=[0.6, 4.4, 0.7], keypos=(0.45, 0.5))

# ---- D-412 power and control one-line
sh = S("D-412"); head(sh, "Harvest cell power (120 V dc) and control. Motion drives sit behind one safe torque off contactor, the three stations behind a second; the controller and safety relay run from the essential bus.")
sh.offsheet(2.0, 9.62, "D-200", "PNL-Gn", direction="left"); sh.t(1.92, 9.42, "PNL-Gn normal", size=6, ha="right", va="top", role="ref")
sh.line("E", [(2.0, 9.62), (2.0, 9.12)], "E-HVGn-01", label_pos=(2.08, 9.35), ha="left")
sh.sym("breaker", 2.0, 9.04, tag="CB-PNL-Gn-HV", tag_pos="right")
sh.line("E", [(2.0, 8.96), (2.0, 7.62)], "E-HVGn-01", show_label=False, arrow=False)
sh.line("EB", [(1.6, 7.6), (9.4, 7.6)], arrow=False); sh.t(2.12, 7.68, "PNL-HV-Gn harvest cell panel, 120 V dc", size=6.5, weight="bold", role="tag")
BR = [("02", 3.0, "GHR-Gn", "gantry and tools", "1.5 kW peak"), ("03", 4.8, "TEL-Gn", "8 elevators, one at a time", "0.15 kW peak"), ("04", 6.6, "TSD-Gn", "tuber and pod drum", "0.4 kW peak")]
for n, x, tg, sub, pk in BR:
    sh.line("E", [(x, 7.6), (x, 7.38)], arrow=False, unlabeled_ok=True); sh.sym("breaker", x, 7.3, tag=f"CB-HV-Gn-{n}", tag_pos="right")
    sh.line("E", [(x, 7.22), (x, 6.86)], f"E-HVGn-{n}", label_pos=(x + 0.06, 7.05), ha="left")
    sh.line("E", [(x, 6.64), (x, 5.98)], f"E-HVGn-{n}", show_label=False, arrow=False)
    sh.sym("box", x, 5.62, tag=tg, tag_pos=None, w=1.4, h=0.7, allow_text_over=True)
    sh.t(x, 5.78, tg, size=6.5, weight="bold", ha="center", role="tag", in_symbol=True); sh.t(x, 5.62, sub, size=6, ha="center", role="ref", in_symbol=True); sh.t(x, 5.46, pk, size=6, ha="center", src=s133, in_symbol=True)
sh.sym("box", 4.8, 6.75, tag="K-STO-HV-Gn", tag_pos=None, w=4.3, h=0.2, allow_text_over=True); sh.t(3.6, 6.72, "K-STO-HV-Gn safe torque off", size=6, weight="bold", role="tag", in_symbol=True)
sh.line("E", [(8.4, 7.6), (8.4, 7.38)], arrow=False, unlabeled_ok=True); sh.sym("breaker", 8.4, 7.3, tag="CB-HV-Gn-05", tag_pos="right")
sh.line("E", [(8.4, 7.22), (8.4, 6.86)], "E-HVGn-05", label_pos=(8.46, 7.05), ha="left"); sh.line("E", [(8.4, 6.64), (8.4, 6.22)], "E-HVGn-05", show_label=False, arrow=False)
sh.sym("box", 8.4, 6.75, tag="K-STO2-HV-Gn", tag_pos=None, w=1.5, h=0.2, allow_text_over=True); sh.t(8.4, 6.72, "K-STO2-HV-Gn", size=6, weight="bold", ha="center", role="tag", in_symbol=True)
sh.line("EB", [(7.75, 6.2), (9.05, 6.2)], arrow=False)
for x, tg in ((7.75, "PCK-Gn"), (8.4, "WSH-Gn"), (9.05, "RSD-Gn")):
    sh.line("E", [(x, 6.2), (x, 5.98)], arrow=False, unlabeled_ok=True); sh.sym("box", x, 5.75, tag=tg, tag_pos=None, w=0.58, h=0.44, allow_text_over=True); sh.t(x, 5.75, tg, size=6, weight="bold", ha="center", va="center", role="tag", in_symbol=True)
sh.t(9.45, 5.75, "stations, 0.2 kW peak", size=6, ha="left", va="center", src=s133, role="label")
# essential feed, controller and safety relay
sh.offsheet(11.0, 9.62, "D-210", "ESB-A-B", direction="left"); sh.t(10.92, 9.42, "essential A and B", size=6, ha="right", va="top", role="ref")
sh.line("E", [(11.0, 9.62), (11.0, 9.12)], "E-HVGn-06", label_pos=(11.08, 9.35), ha="left")
sh.sym("breaker", 11.0, 9.04, tag="CB-HV-Gn-06", tag_pos="right")
sh.line("E", [(11.0, 8.96), (11.0, 8.2)], "E-HVGn-06", show_label=False, arrow=False)
sh.line("E", [(11.0, 8.55), (13.0, 8.55), (13.0, 8.2)], arrow=False, unlabeled_ok=True)
sh.sym("box", 11.0, 7.92, tag="CTL-HV-Gn", tag_pos=None, w=1.2, h=0.5, allow_text_over=True); sh.t(11.0, 7.98, "CTL-HV-Gn", size=6.5, weight="bold", ha="center", role="tag", in_symbol=True); sh.t(11.0, 7.82, "harvest controller", size=6, ha="center", role="ref", in_symbol=True)
sh.sym("box", 13.0, 7.92, tag="SR-HV-Gn", tag_pos=None, w=1.2, h=0.5, allow_text_over=True); sh.t(13.0, 7.98, "SR-HV-Gn", size=6.5, weight="bold", ha="center", role="tag", in_symbol=True); sh.t(13.0, 7.82, "safety relay", size=6, ha="center", role="ref", in_symbol=True)
sh.line("SIG", [(11.6, 8.05), (12.4, 8.05)], arrow=True); sh.t(12.0, 8.12, "watchdog", size=6, ha="center", role="ref")
sh.offsheet(10.4, 8.0, "D-310", "CTL-Gn", direction="left")
sh.t(9.95, 8.2, "schedule from CTL-Gn", size=6, ha="center", role="ref")
sh.offsheet(10.4, 7.75, "D-700", "ANN-01", direction="left"); sh.t(9.95, 7.53, "alarms to ANN-01", size=6, ha="center", va="top", role="ref")
# safety inputs to SR-HV-Gn
INP = [(9.3, "ES-HV-Gn", "4 emergency stops"), (8.95, "LC-HV-Gn", "6 light curtains"), (8.6, "ZS-HV-Gn", "2 floor scanners"), (8.25, "ZSG-HV-Gn", "drum guard"), (7.9, "ZSE-HV-Gn", "8 elevator gates")]
for y, tg, sub in INP:
    sh.sym("box", 15.5, y, tag=tg, tag_pos=None, w=0.95, h=0.26, allow_text_over=True); sh.t(15.5, y, tg, size=6, weight="bold", ha="center", va="center", role="tag", in_symbol=True)
    sh.t(16.05, y, sub, size=6, ha="left", va="center", role="ref") if False else None
    sh.line("SIG", [(15.02, y), (14.3, y)], arrow=False)
sh.line("SIG", [(14.3, 9.3), (14.3, 7.4)], arrow=False); sh.line("SIG", [(14.3, 7.92), (13.6, 7.92)], arrow=True)
sh.offsheet(15.02, 7.4, "D-600", "SIS-01", direction="right"); sh.line("SIG", [(15.02, 7.4), (14.3, 7.4)], arrow=False); sh.t(15.33, 7.18, "SIS-01 trip", size=6, ha="center", va="top", role="ref")
yk = 6.9
for y, tg, sub in INP: sh.t(13.15, yk - 0.15 * INP.index((y, tg, sub)), f"{tg}: {sub}", size=6, role="ref")
# relay to contactor; controller to drives
sh.line("SIG", [(13.0, 7.66), (13.0, 6.75), (9.15, 6.75)], arrow=True); sh.line("SIG", [(10.0, 6.75), (10.0, 6.48), (7.2, 6.48), (7.2, 6.75), (6.95, 6.75)], arrow=True); sh.dot(10.0, 6.75, "SIG")
sh.line("SIG", [(11.0, 7.66), (11.0, 5.0), (3.0, 5.0)], arrow=False)
for x in (3.0, 4.8, 6.6, 7.75, 8.4, 9.05): sh.line("SIG", [(x, 5.0), (x, 5.27 if x < 7 else 5.53)], arrow=True)
sh.sym("box", 1.35, 5.85, tag="WT-HV-Gn", tag_pos=None, w=0.95, h=0.26, allow_text_over=True); sh.t(1.35, 5.85, "WT-HV-Gn", size=6, weight="bold", ha="center", va="center", role="tag", in_symbol=True)
sh.sym("box", 1.35, 5.45, tag="VC-HV-Gn", tag_pos=None, w=0.95, h=0.26, allow_text_over=True); sh.t(1.35, 5.45, "VC-HV-Gn", size=6, weight="bold", ha="center", va="center", role="tag", in_symbol=True)
sh.line("SIG", [(1.35, 5.32), (1.35, 5.0), (3.0, 5.0)], arrow=False); sh.line("SIG", [(1.35, 5.72), (1.35, 5.58)], arrow=False)
sh.t(1.35, 6.08, "on the tool head", size=6, ha="center", role="ref")
sh.t(6.6, 4.85, "control and feedback, CTL-HV-Gn to every powered part", size=6, ha="center", va="top", role="ref")
R183 = json.load(open("../E183/results_E183.json"))["circuits"]
y = sh.table(0.45, 4.25, ["Circuit", "From", "To", "Peak (kW)", "Breaker (A)", "Copper (AWG)"], [(c["id"], c["from"], c["to"], f"{c['peak_kW']:g}", f"{R183[c['id']]['breaker_A']:g}", R183[c["id"]]["copper_AWG"]) for c in HM["circuits"]], [1.0, 2.9, 3.6, 0.75, 0.8, 0.85], src_rows=[s133 + ["E-183"]] * 6, size=6.0, rowh=0.16, title="Circuits (120 V dc)")
notes(sh, 0.45, y - 0.3, [
    ("Branches under PNL-HV-Gn peak at 2.25 kW against a 2.5 kW feeder; one elevator runs at a time (interlocked in CTL-HV-Gn).", s133),
    ("K-STO-HV-Gn opens on any SR-HV-Gn input or an SIS-01 trip. K-STO2-HV-Gn cuts the three stations, hardwired, on the emergency stop (SF-49), an SIS-01 trip (SF-53) or a controller fault (SF-55); it stays shut when crew walk in, so the wash works by hand (Rev FT).", ["E-133", "E-482"]),
    ("The harvest load is in the D-200 load schedule (harvest cells, E-134); about 0.65 to 1.9 kW average per room (E-132). Breakers are 2-pole Acti9 C60H-DC, both poles switched in the unearthed system; conductors copper (E-183).", ["E-132", "E-134", "E-183"])], title="Notes", w=9.4, size=6.2)
resolved_hold(sh, "Harvest panel, breaker and cable ratings", "OI-98", "(E-183): rated in the circuit table"); sh.t(13.15, 5.95, "ratings: circuit table (E-183)", size=6, role="ref", src=["E-183"])
hl(13.15, 5.65, "Motor and drive qualification in enriched oxygen", "OI-237", "motor and drive qualification in enriched oxygen")
save(sh, "D-412_Harvest_power_and_control_one_line", holdpos=(11.2, 4.25), holdw=[0.6, 4.2, 0.7], keypos=(11.2, 3.3), keycols=1, keycolw=3.0)

# ---- D-413 safety cause and effect, sequence of operations, crop routes
sh = S("D-413"); head(sh, "What stops the robot and what it does when it stops (cause and effect), the sequence every tray follows, and which station each crop goes to.")
EFF = {"SF-47": ("stop, tool up", "stop", "stop", "", "", "", "", "continue"), "SF-48": ("stop", "stop", "", "", "stop", "", "", "continue"),
       "SF-49": ("torque off", "", "torque off", "torque off", "power off", "power off", "alarm", "hand mode"), "SF-50": ("", "", "stop", "", "", "", "alarm", "continue"),
       "SF-51": ("", "", "", "stop, lock", "", "", "alarm", "continue"), "SF-52": ("set tray down", "release", "", "", "", "", "", "hand mode"),
       "SF-53": ("torque off", "", "torque off", "torque off", "power off", "power off", "alarm", "hand mode"), "SF-54": ("brakes hold", "", "brakes hold", "brakes hold", "stop", "stop", "", "hand mode"),
       "SF-55": ("safe stop", "", "safe stop", "safe stop", "power off", "power off", "alarm", "hand mode")}
CS = {"SF-47": "Crew within 2.2 m (LC-HV-Gn, ZS-HV-Gn)", "SF-48": "Tool close to a person (ZS-HV-Gn)", "SF-49": "Emergency stop ES-HV-Gn pressed", "SF-50": "Elevator gate open or overtravel (ZSE-HV-Gn)",
      "SF-51": "Drum lid opened (ZSG-HV-Gn)", "SF-52": "Tray over 20 kg or grip lost", "SF-53": "SIS-01 trip: fire, decompression, storm", "SF-54": "Loss of power", "SF-55": "CTL-HV-Gn fault or watchdog"}
rows = [(s["id"], CS[s["id"]]) + EFF[s["id"]] + (s["class"],) for s in HM["safety"]]
y = sh.table(0.45, 9.85, ["Function", "Cause", "GHR-Gn", "EOT-Gn", "TEL-Gn", "TSD-Gn", "PCK-Gn", "WSH-Gn, RSD-Gn", "ANN-01", "Then", "Path"], rows,
             [0.75, 2.35, 1.0, 0.65, 0.8, 0.8, 0.55, 1.05, 0.55, 0.8, 1.9], src_rows=[s133] * len(rows), size=6.0, rowh=0.17, title="Harvest safety cause and effect (typical, G1 to G4)")
sh.t(0.45, y - 0.13, "Blank cell: no action. Torque off: K-STO-HV-Gn opens, spring brakes hold. Power off: K-STO2-HV-Gn opens. Hand mode: robot safe-stopped, crew finish at BNC-Gn and reset after the cause is cleared.", size=6, role="ref")
# state diagram
yb = y - 1.0; xs = [0.9 + i * 1.32 for i in range(8)]
for i, s in enumerate(HM["sequence"][:8]):
    sh.sym("box", xs[i], yb, tag=None, tag_pos=None, w=1.05, h=0.42, allow_text_over=True)
    sh.t(xs[i], yb + 0.07, s["id"], size=6.5, weight="bold", ha="center", role="tag", in_symbol=True); sh.t(xs[i], yb - 0.1, s["name"], size=6, ha="center", role="ref", in_symbol=True)
    if i < 7: sh.line("SIG", [(xs[i] + 0.53, yb), (xs[i + 1] - 0.53, yb)], arrow=True)
xs8 = (xs[0] + xs[7]) / 2; y8 = yb - 0.85
sh.sym("box", xs8, y8, tag=None, tag_pos=None, w=1.3, h=0.42, allow_text_over=True); sh.t(xs8, y8 + 0.07, "S8", size=6.5, weight="bold", ha="center", role="tag", in_symbol=True); sh.t(xs8, y8 - 0.1, "Hand mode", size=6, ha="center", role="ref", in_symbol=True)
sh.line("SIG", [(xs[7], yb + 0.21), (xs[7], yb + 0.42), (xs[0], yb + 0.42), (xs[0], yb + 0.21)], arrow=True); sh.t(xs[3] + 0.66, yb + 0.5, "S7 returns to S0 (idle)", size=6, ha="center", role="ref")
sh.line("SIG", [(xs[0], yb - 0.21), (xs[0], yb - 0.45), (xs[7], yb - 0.45), (xs[7], yb - 0.21)], arrow=False)
sh.line("SIG", [(xs8 - 0.15, yb - 0.45), (xs8 - 0.15, y8 + 0.21)], arrow=True); sh.t(xs8 + 0.75, yb - 0.62, "any step on a fault goes to S8", size=6, ha="left", role="ref")
sh.line("SIG", [(xs8 - 0.65, y8), (xs[0], y8), (xs[0], yb - 0.45)], arrow=False); sh.t(xs[0] + 0.1, y8 + 0.1, "reset by crew to S0", size=6, ha="left", role="ref")
sh.t(0.45, yb + 0.72, "Sequence of operations: every tray", size=8, weight="bold", role="ref")
# sequence table
y = sh.table(0.45, y8 - 0.55, ["Step", "Name", "What happens", "Next", "On fault"], [(s["id"], s["name"], s["do"], ", ".join(s["next"]), s["fault"]) for s in HM["sequence"]],
             [0.45, 0.85, 7.5, 0.45, 0.6], src_rows=[s133] * 9, size=6.0, rowh=0.16, title=None)
# crop routes with drum times
TT = {r["crop"]: r for r in HM["routes"]}; R9 = json.load(open("../E485/tables/E132.json"))["R9"]
crow = []
for c in ("white_potato", "sweet_potato", "peanut", "wheat", "dry_bean", "lettuce", "kale", "pepper"):
    r = TT[c]; dr = r["station"] == "TSD-Gn"
    crow.append((c.replace("_", " "), r["station"], r["action"], f"{r['growth_days']}", f0(R9["earth"]["drum_s_nominal"]) if dr else "", f0(R9["mars"]["drum_s_nominal"]) if dr else "", f0(R9["moon"]["drum_s_nominal"]) if dr else ""))
sh.table(11.1, 4.95, ["Crop", "Station", "Action", "Grows (d)", "Earth (s)", "Mars (s)", "Moon (s)"], crow, [0.85, 0.65, 1.55, 0.6, 0.55, 0.55, 0.55], src_rows=[s133] * 8, size=6.0, rowh=0.16, title="Crop routes (drum time per tray)")
_e23 = ["E-523"]; _pt = E523["potato_tray"]
sh.table(0.45, 3.75, ["Crop", "Starts as (a tray)", "Before harvest", "Taken off", "Made to keep", "Kept"], [
    ("wheat", "own grain, 264", "water off when the grain is ripe", "heads and top straw cut", "drying cabinet to 13% water, then thresher", "sealed and dry"),
    ("white potato", "own small tuber, 1", f"water off about 2 days, lights on: {_pt['drained_kg'][0]:.0f} to {_pt['drained_kg'][1]:.0f} kg, not {_pt['wet_kg'][0]:.0f} to {_pt['wet_kg'][1]:.0f}", "tops cut, then drum", "eaten first, or 10 to 14 days at 14 degC, damp", "root store, dark, 14 degC"),
    ("sweet potato", "tips of the vines just cut, 4", "vines trimmed by hand; lower racks only", "vines cut, then drum", "4 to 7 days at 29 degC, damp, not washed", "root store, 14 degC"),
    ("peanut", "own seed, 6", "water off when the pods are ripe", "drum", "drying cabinet that day, 35 degC at most, to 10%", "in the shell, dry"),
    ("dry bean", "own seed, 20", "water off when most pods have turned", "whole plants cut", "drying cabinet, then thresher", "sealed and dry"),
    ("lettuce", "seed, 8", "nothing", "whole heads cut", "washed", "cold store, eaten in days"),
    ("kale", "seed, 6", "picked leaf by leaf from the lower racks", "leaves cut", "washed", "cold store, eaten in days"),
    ("pepper", "seed, 1", "flowers shaken at each visit", "ripe fruit picked about weekly", "washed", "cold store, under 2 weeks")],
    [0.85, 1.7, 2.95, 1.55, 2.35, 1.2], src_rows=[_e23] * 8, size=5.9, rowh=0.16, title="Every crop from seed to store (E-523)")
hl(4.2, 1.95, "Belt thresher: how much grain it leaves; dust test in our air; fire review (E-542)", "OI-615", "dryer, thresher, root store: controls, dust test, fire review open")
sh.t(4.2, 1.72, "All but peppers set their own pollen or need none; room air moves at 0.20 to 0.70 m/s (E-485). OI-499", size=6, role="ref", va="center", src=_e23)
hl(11.1, 3.32, "Drum design for low gravity", "OI-233", "drum design for low gravity")
hl(11.1, 3.08, "Safety functions to be validated by a human safety review", "OI-103", "safety functions to be validated by a human safety review")
save(sh, "D-413_Harvest_safety_and_sequence", holdpos=(11.1, 2.75), holdw=[0.6, 4.2, 0.7], keypos=(0.45, 1.0))

# ---- D-414 details: gantry section, elevator elevation, drum section, tray
sh = S("D-414"); sh.scale = "As noted"; head(sh, "Harvest cell details from harvest_model.json: gantry section, tray elevator elevation, tuber drum section and the standard tray. Dimensions in m.")
def dm(x0, y0, x1, y1, txt, off=(0, 0.07), rot=0, ha="center", src=s133):
    sh.ax.annotate("", xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle="<|-|>,head_length=0.35,head_width=0.12", color="#333333", lw=0.7), zorder=8)
    sh.t((x0 + x1) / 2 + off[0], (y0 + y1) / 2 + off[1], txt, size=6, src=list(src), role="label", ha=ha, rotation=rot, va="bottom" if not rot else "center")
G = HD["GHR-Gn"]["ratings"]; K1 = 1 / 1.25; gx, gy = 3.7, 6.2
R = lambda x0, y0, w, h, fc="#f4f6f7", ec="k", lw=1.0, ls="-": sh.ax.add_patch(_R5((x0, y0), w, h, fc=fc, ec=ec, lw=lw, ls=ls, zorder=4))
sh.ax.plot([gx - 3.5 * K1, gx + 3.5 * K1], [gy, gy], color="k", lw=1.5, zorder=5)[0].set_gid("section")
for xr in (-G["rail_centre_m"], G["rail_centre_m"]): R(gx + (xr - 0.08) * K1, gy + G["rail_height_m"] * K1, 0.16 * K1, 0.12 * K1, fc="#1f618d", ec="#1f618d")
_th = [math.radians(a) for a in range(8, 41)]
for _sg in (-1, 1): sh.ax.plot([gx + _sg * 3.699 * math.cos(t) * K1 for t in _th], [gy + (1.275 + 3.699 * math.sin(t)) * K1 for t in _th], color="#7f8c8d", lw=0.9, ls="--", zorder=4)[0].set_gid("section")
sh.t(gx + 3.55 * K1, gy + 3.05 * K1, "liner; rail edge 0.05 m clear", size=6, src=["E-143"], role="label", ha="left", va="center")
R(gx - G["rail_centre_m"] * K1, gy + G["clear_under_bridge_m"] * K1, 2 * G["rail_centre_m"] * K1, 0.30 * K1, fc="#d6eaf8", ec="#1f618d")
R(gx + 0.9 * K1, gy + (G["clear_under_bridge_m"] - G["stroke_z_m"]) * K1, 0.25 * K1, G["stroke_z_m"] * K1, fc="#d6eaf8", ec="#1f618d")
R(gx + 0.6 * K1, gy + (G["clear_under_bridge_m"] - G["stroke_z_m"] - 0.18) * K1, 0.85 * K1, 0.18 * K1, fc="#fdebd0", ec="k")
dm(gx - G["travel_x_m"] / 2 * K1, gy + 2.95 * K1, gx + G["travel_x_m"] / 2 * K1, gy + 2.95 * K1, f"travel {f2(G['travel_x_m'])} m", src=["E-143"])
dm(gx - 2.4 * K1, gy, gx - 2.4 * K1, gy + G["clear_under_bridge_m"] * K1, f"{f2(G['clear_under_bridge_m'])} m clear", off=(0.06, 0), rot=90, ha="left")
dm(gx + 2.4 * K1, gy, gx + 2.4 * K1, gy + G["rail_height_m"] * K1, f"rail {f2(G['rail_height_m'])} m", off=(0.06, 0), rot=90, ha="left")
dm(gx + 1.6 * K1, gy + (G["clear_under_bridge_m"] - G["stroke_z_m"]) * K1, gx + 1.6 * K1, gy + G["clear_under_bridge_m"] * K1, f"stroke {f2(G['stroke_z_m'])} m", off=(-0.06, 0), rot=90, ha="right")
sh.t(gx, gy + 3.45 * K1, "GHR-Gn gantry, section across the work area (1 in = 1.25 m)", size=7.5, weight="bold", ha="center", role="ref")
sh.t(gx - 0.2, gy - 0.18, f"payload {f0(G['payload_kg'])} kg; travel along the room {f2(G['travel_y_m'])} m; 0.5 m/s across, 0.3 m/s vertical", size=6, ha="center", va="top", src=s133)
sh.t(gx + 0.55 * K1, gy + 0.3 * K1, "EOT-Gn tool", size=6, weight="bold", role="tag", ha="right")
# elevator
T = HD["TEL-Gn"]["ratings"]; K2 = 1 / 1.25; ex, ey = 9.0, 5.5
sh.ax.plot([ex - 0.9, ex + 0.9], [ey, ey], color="k", lw=1.5, zorder=5)[0].set_gid("section")
_e19 = ["E-519"]; R(ex - 0.02 * K2, ey, 0.04 * K2, 3.0 * K2, fc="#1e8449", ec="#1e8449")
R(ex - (0.3175 + 0.275) * K2, ey + 0.90 * K2, 0.55 * K2, 0.06, fc="#fdebd0", ec="k"); R(ex - (0.3175 + 0.275) * K2, ey + 2.82 * K2, 0.55 * K2, 0.06, fc="none", ec="k", ls="--"); R(ex + (0.3175 - 0.275) * K2, ey + 2.82 * K2, 0.55 * K2, 0.06, fc="#fdebd0", ec="k")
for _x9 in (-0.605, 0.0): R(ex + _x9 * K2, ey + SZ["tier"]["base_m"] * K2, 0.605 * K2, (SZ["tier"]["top_m"] - SZ["tier"]["base_m"]) * K2, fc="none", ec="#1e8449", ls="--")
dm(ex - 0.8, ey + 0.90 * K2, ex - 0.8, ey + 2.82 * K2, f"travel {f2(T['travel_m'])} m", off=(-0.06, 0), rot=90, ha="right", src=_e19)
dm(ex + 0.75, ey, ex + 0.75, ey + 0.90 * K2, f"shelf {f2(0.90)} m", off=(0.06, 0), rot=90, ha="left")
dm(ex + 1.1, ey, ex + 1.1, ey + 2.82 * K2, "waits 2.82 m above floor", off=(0.06, 0), rot=90, ha="left", src=_e19); sh.t(ex + 0.35, ey + SZ["tier"]["top_m"] * K2 + 0.05, f"tier shelf {f2(SZ['tier']['base_m'])} m above floor", size=6, ha="center", role="label", src=["DR-46"])
sh.t(ex, ey + SZ["tier"]["top_m"] * K2 + 0.25, "TEL-Gn, two lifts on one mast (1 in = 1.25 m)", size=7.5, weight="bold", ha="center", role="ref")
sh.t(ex, ey - 0.18, f"{f0(T['payload_kg'])} kg, 0.2 m/s; one down at a time; ZSE-HV-Gn", size=6, ha="center", va="top", src=s133)
# drum
DD = HD["TSD-Gn"]["ratings"]; K3 = 1 / 0.25; dx, dy = 12.6, 7.7
sh.ax.add_patch(_C5((dx, dy), DD["radius_m"] * K3, fill=False, ec="k", lw=1.2, zorder=4)); sh.ax.add_patch(_C5((dx, dy), DD["radius_m"] * K3 - 0.06, fill=False, ec="#7f8c8d", lw=0.6, ls=":", zorder=4))
sh.ax.add_patch(_C5((dx, dy), 0.06, fc="k", ec="k", zorder=5))
dm(dx, dy, dx - DD["radius_m"] * K3, dy, f"radius {f2(DD['radius_m'])} m", off=(-DD["radius_m"] * K3 / 2 - 0.1, -0.04), ha="right")
sh.t(dx, dy + DD["radius_m"] * K3 + 0.3, "TSD-Gn drum, section (1 in = 0.25 m)", size=7.5, weight="bold", ha="center", role="ref")
sh.t(dx, dy - DD["radius_m"] * K3 - 0.2, f"length {f2(DD['length_m'])} m; mesh {f0(DD['mesh_mm'])} mm; lid switch ZSG-HV-Gn", size=6, ha="center", va="top", src=s133)
sh.t(dx, dy - DD["radius_m"] * K3 - 0.38, f"turns at 40% of critical speed, {f2(DD['length_m'])} m long: Earth {f1(DD['rpm_earth'])}, Mars {f1(DD['rpm_mars'])}, Moon {f1(DD['rpm_moon'])} rpm", size=6, ha="center", va="top", src=s133)
# E-546: the drum from the side, with its way in and its way out
_e46 = ["E-546"]; _k5 = 1 / .50; _DX = lambda u: 12.15 + u * _k5; _DY = lambda h: 3.98 + h * _k5 * .80
sh.t(10.75, 5.80, "The same from the end: in at the top, out below (E-546)", size=7.5, weight="bold", role="ref")
_k5 = 1 / .80; _DY = lambda h: 3.86 + h * _k5; _DX = lambda u: 11.75 + u * _k5
sh.ax.plot([_DX(-.62), _DX(.62)], [_DY(0)] * 2, "k", lw=1.2); sh.ax.add_patch(_C5((_DX(0), _DY(.87)), .30 * _k5, fc="#ffffff", ec="k", lw=1.1, zorder=4)); R(_DX(-.33), _DY(0), .66 * _k5, .47 * _k5, fc="#eef2f4", ec="k", lw=.8); R(_DX(-.24), _DY(.40), .48 * _k5, .05 * _k5, fc="#a04000", ec="k", lw=.6); R(_DX(-.18), _DY(.05), .36 * _k5, .20 * _k5, fc="#58d68d", ec="k", lw=.7)
sh.ax.plot([_DX(-.18), _DX(-.36)], [_DY(1.11), _DY(1.40)], "k", lw=1.2, zorder=5); sh.ax.plot([_DX(.18), _DX(.40)], [_DY(1.11), _DY(1.36)], "k", lw=1.6, zorder=5); R(_DX(-.27), _DY(1.43), .54 * _k5, .06 * _k5, fc="#e9f7ef", ec="#1e8449", lw=1.0)
for _x, _y, _tx, _ty, _s in ((.27, 1.46, .78, 1.42, "the robot turns the tray over\nabove the funnel"), (.37, 1.32, .78, 1.13, "lid open to one side"), (.24, .43, .78, .80, "pan for the clay, slides out to the front"), (.18, .15, .78, .55, "crate: the drum stops with its lid down,\nthe pan is out, the lid opens")): sh.ax.plot([_DX(_x), _DX(_tx)], [_DY(_y), _DY(_ty)], color="#555555", lw=.55, zorder=7); sh.t(_DX(_tx) + .04, _DY(_ty), _s, size=6, va="center", role="ref", src=_e46)
sh.t(_DX(.82), _DY(.22), "Before the drum the tops come off on CUT-Gn. After the last", size=6, role="ref", src=_e46); sh.t(_DX(.82), _DY(.11), "turn it waits 2.2 s on Mars, 3.2 s on the Moon, until the", size=6, role="ref", src=_e46); sh.t(_DX(.82), _DY(0), "potatoes lie still (model, not tested).", size=6, role="ref", src=_e46)
# tray
TR = HD["TRY-Gn"]["ratings"]; K4 = 1 / 0.25; tx, ty = 15.2, 7.1
R(tx - 0.55 / 2 * K4, ty, 0.55 * K4, 0.60 * K4, fc="#e9f7ef", ec="#1e8449", lw=1.2)
dm(tx - 0.55 / 2 * K4, ty - 0.2, tx + 0.55 / 2 * K4, ty - 0.2, f"{f2(0.55)} m", off=(0, -0.17))
dm(tx + 0.55 / 2 * K4 + 0.2, ty, tx + 0.55 / 2 * K4 + 0.2, ty + 0.60 * K4, f"{f2(0.60)} m", off=(0.06, 0), rot=90, ha="left")
sh.t(tx, ty + 0.60 * K4 + 0.3, "TRY-Gn tray, plan (1 in = 0.25 m)", size=7.5, weight="bold", ha="center", role="ref")
sh.t(tx, ty - 0.55, f"{f2(TR['area_m2'])} m2; {f0(TR['max_loaded_kg'])} kg loaded at most", size=6, ha="center", va="top", src=s133)
y = sh.table(0.45, 3.55, ["Item", "Key dimensions and ratings", "Basis"], [("GHR-Gn", SHORT["GHR-Gn"][2], "E-143 catalog parts"), ("TEL-Gn", SHORT["TEL-Gn"][2], "E-143 catalog parts"),
             ("TSD-Gn", SHORT["TSD-Gn"][2], "E-132, E-133"), ("TRY-Gn", SHORT["TRY-Gn"][2], "NASA chamber trays, E-133"), ("EOT-Gn", SHORT["EOT-Gn"][2], "SWEEPER, E-133"), ("WSH-Gn", SHORT["WSH-Gn"][2], "E-133")],
             [0.9, 5.5, 1.6], src_rows=[s133] * 6, size=6.0, rowh=0.17, title="Detail ratings")
notes(sh, 8.6, 3.55, [
    ("Gantry rails sit 3.35 m from the room axis so the outer edge of a 0.16 m rail clears the curved liner by 50 mm; at 3.42 m the rail edge would have cut into the liner.", ["E-143"]),
    ("Upper rows are one block (D-410): all 8 old trays come out before a new one goes in. New trays wait on the other 7 lifts.", ["E-523"]),
    ("On the Moon the drum turns slower and each tray takes about 2.5 times longer; produce chutes need a push, not only gravity.", s133)], title="Notes", w=2.45, size=6.2)
resolved_hold(sh, "Rail section and liner clearance", "OI-232", "(E-143); rails moved in, see D-414")
K5 = 1 / 2.4; rx9, ry9 = 3.7, 3.98; X9 = lambda x: rx9 + x * K5; Y9 = lambda y: ry9 + y * K5   # E-519: racks on back posts
sh.ax.plot([X9(-3.40), X9(3.40)], [Y9(0)] * 2, color="k", lw=1.5, zorder=5)[0].set_gid("section")
for _sg in (-1, 1):
    R(X9(_sg * 1.105 - .03), Y9(0), .06 * K5, 4.47 * K5, fc="#1e8449", ec="#1e8449", lw=0.4); R(X9(_sg * 3.30 - .03), Y9(0), .06 * K5, 2.25 * K5, fc="#1e8449", ec="#1e8449", lw=0.4)
    for _tc, _hs in ((.7875, (.35, 1.45, 2.70, 3.60)), (1.4225, (.35, 1.45, 2.70, 3.60)), (2.985, (.35, 1.45))):
        for _h9 in _hs: R(X9(_sg * _tc - .275), Y9(_h9), .55 * K5, .15 * K5, fc="#e9f7ef", ec="#1e8449", lw=0.6)
sh.t(0.45, 5.55, "Racks RK-Gn, RKU-Gn,", size=7.5, weight="bold", role="ref"); sh.t(0.45, 5.40, "section (1 in = 2.4 m)", size=7.5, weight="bold", role="ref")
dm(X9(1.71), Y9(1.95), X9(2.71), Y9(1.95), "1.00", off=(0, 0.03), src=_e19); dm(X9(-.50), Y9(1.95), X9(.50), Y9(1.95), "1.00", off=(0, 0.03), src=_e19)
for _k9, _t9 in enumerate(("Posts 60 mm, only at the backs, 1.105 and", "3.30 m from the middle. Trays sit on 40 mm", "arms, 7 mm between trays. Lower trays", "slide out into a lane; upper ones below.")): sh.t(X9(1.95), 5.62 - 0.15 * _k9, _t9, size=6, va="center", src=_e19, role="label")
hl(0.45, 0.62, "Drum design for low gravity", "OI-233", "drum design for low gravity"); hl(3.4, 0.62, "Hooked upper rows: pull, jam, release and drip test (E-523)", "OI-616", "hooked upper rows: pull, jam, release and drip test")
_e23 = ["E-523"]; K6 = 1 / 1.25; ox, oy = 0.75, 1.12; pt = 0.608375 * K6                              # upper row, seen from the side
sh.t(0.45, 2.02, "Upper row from the side: 8 trays hooked, drawn out by the lift (1 in = 1.25 m)", size=7.5, weight="bold", role="ref")
R(ox, oy, 4.867 * K6, 0.035, fc="#7f8c8d", ec="#7f8c8d"); R(ox, oy + 0.035, 4.867 * K6, 0.04 * K6, fc="#d5d8dc", ec="none")
for _i in range(8):
    if _i: R(ox + _i * pt + 0.004 * K6, oy + 0.035 + 0.04 * K6, 0.60 * K6, 0.11 * K6, fc="#e9f7ef", ec="#1e8449", lw=0.7)
    if _i > 1: R(ox + _i * pt - 0.05 * K6, oy + 0.037 + 0.012 * K6, 0.10 * K6, 0.026 * K6, fc="#34495e", ec="#34495e", lw=0.3)
_px = ox + 8 * pt + 0.02
R(_px, oy, 0.61 * K6, 0.035, fc="#fdebd0", ec="k"); R(_px, oy + 0.035, 0.61 * K6, 0.04 * K6, fc="#5dade2", ec="none"); R(_px + 0.004, oy + 0.035 + 0.04 * K6, 0.60 * K6, 0.11 * K6, fc="#e9f7ef", ec="#1e8449", lw=0.7); R(_px - 0.05 * K6, oy + 0.037 + 0.012 * K6, 0.10 * K6, 0.026 * K6, fc="#34495e", ec="#34495e", lw=0.3)
sh.ax.annotate("", xy=(ox + 5.2 * pt, oy + 0.30), xytext=(ox + 3.2 * pt, oy + 0.30), arrowprops=dict(arrowstyle="-|>,head_length=0.4,head_width=0.18", color="#333333", lw=1.0), zorder=8); sh.t(ox + 4.2 * pt, oy + 0.38, "row moves one place, 0.61 m", size=6, ha="center", src=_e23, role="label")
sh.ax.annotate("", xy=(_px + 0.24, oy - 0.27), xytext=(_px + 0.24, oy - 0.02), arrowprops=dict(arrowstyle="-|>,head_length=0.4,head_width=0.18", color="#333333", lw=1.0), zorder=8); sh.t(_px + 0.34, oy - 0.16, "then down to 0.90 m", size=6, ha="left", va="center", src=_e23, role="label")
sh.t(ox, oy - 0.14, "empty place", size=6, src=_e23, role="ref", va="center"); sh.t(ox + 2.2 * pt, oy - 0.14, "runners 40 mm high; hooks sit between them", size=6, src=_e23, role="label", va="center")
_pl = E523["A"]["pull_N"]
for _k, _t in enumerate((f"Pull for 8 trays of 20 kg: Earth {_pl['earth']} N, Mars {_pl['mars']} N, Moon {_pl['moon']} N. The drive gives 1,000 N, stops at 800 N.", "A hook couples when pushed, holds when pulled and lets go when its tray is lowered.", "Hook drive: rides the lift, mended at 0.90 m. Lift motor: at the mast foot (E-563). An empty tray pushed in", "hooks a stranded row. Each place has its own drip and drains to an open gutter.")): sh.t(8.65 if False else 5.55, 1.86 - 0.14 * _k, _t, size=6, va="center", src=_e23, role="label")
exec_after_414 = True
save(sh, "D-414_Harvest_cell_details", holdpos=(11.2, 3.55), holdw=[0.6, 4.2, 0.7], keypos=(0.45, 0.4))
exec(open("d415_section_gf.py").read())
exec(open("d416_section_gl.py").read())
exec(open("d417_section_gr.py").read())
exec(open("d418_section_ha.py").read())
exec(open("d419_section_go.py").read())
exec(open("d420_section_gr.py").read())
exec(open("d421_section_gq.py").read())
exec(open("d422_section_gq.py").read())
exec(open("d423_section_gr.py").read())
exec(open("d424_section_gz.py").read())
exec(open("d425_section_gt.py").read())
exec(open("d426_section_gz.py").read())
exec(open("d427_section_gv.py").read())
exec(open("d428_section_gy.py").read())
exec(open("d429_section_gy.py").read())
exec(open("d430_section_ha.py").read())
exec(open("d205_section_ha.py").read()); exec(open("d206_section_gq.py").read()); exec(open("d207_section_fw.py").read())

exec(open("d203_403_section_gs.py").read())
exec(open("d204_section_gs.py").read())
exec(open("d404_section_gr.py").read())
exec(open("d405_406_section_gq.py").read())
exec(open("d407_409_section_gs.py").read())
exec(open("d510_512_section_gy.py").read())
exec(open("d513_section_gx.py").read())
exec(open("d514_section_ha.py").read())
exec(open("d515_section_gq.py").read())
exec(open("d621_section_gr.py").read())
exec(open("d622_section_go.py").read())
_used = {v[0] for v in HOLDS.values()}; assert max(_used) == 120 and not (_used & {v[0] for v in NEWHOLDS.values()}), "galley hold numbers collide"
for _it, (_n, _o) in NEWH.items():  # E-218: re-size holds labelled on D-005 (drawn after this register is built)
    if 151 <= _n <= 159: NEWHOLDS.setdefault(_it, (_n, _o, []))[2].append("D-005")
HOLDS.update(NEWHOLDS)
_nums = [v[0] for v in HOLDS.values()]; assert len(_nums) == len(set(_nums)), "duplicate hold numbers"   # E-338 guard
assert all(v[0] == (NEWH[k][0] if k in NEWH else PIN[k]) for k, v in HOLDS.items()), "hold number differs from its pin"
REGISTER_DONE = True
sh = S("D-003"); head(sh, "Every HOLD in the set has one number, used on every sheet where it appears. Each is resolved through its open item (OI) in the research catalog.")
rows = [(f"HOLD {n}", ("RESOLVED " + RESOLVED[item]) if item in RESOLVED else item, oi, ", ".join(sorted(set(sheets)))) for item, (n, oi, sheets) in sorted(HOLDS.items(), key=lambda kv: kv[1][0])]
_cw = [0.6, 4.45, 0.6, 1.3]; _rh = 0.124; _HD = ["Hold", "Undecided item (do not assume a value unless a planning value is named)", "Open item", "Sheets"]
_capL = int((9.9 - 0.25 - 0.6) / _rh); _capR = int((9.9 - 0.25 - 2.1) / _rh)  # E-153: D-003 is full; rows beyond the two columns continue on D-005
_r1, _r2, _r3 = rows[:_capL], rows[_capL:_capL + _capR], rows[_capL + _capR:]
print("D-003 capacity", _capL, _capR, "continued", len(_r3))
y = sh.table(0.45, 9.9, _HD, _r1, _cw, size=6.0, rowh=_rh, title=f"Set hold register (HOLD 1 to {len(_r1)})")
y2 = sh.table(7.55, 9.9, _HD, _r2, _cw, size=6.0, rowh=_rh, title=f"Set hold register, continued (HOLD {len(_r1) + 1} to {len(_r1) + len(_r2)})")
sh.t(7.55, y2 - 0.25, "The register continues on D-005, which also lists the open items referenced by this set.", size=6.5, role="ref")
save(sh, "D-003_Hold_and_open_item_register")
OIS = [("OI-84 to 121", "Condensate recovery; O2 removal for the crop surplus; electrical, fluids, air and thermal design items; emergency heat sink TCS-EM"),
       ("OI-102, 103", "Structure (shell, frames, mounts, penetrations, second connector); safety set points, SIS-01 proof tests, shelter, alarms"), ("OI-105, 110", "Residue thermal step type and off-gas treatment (D-500); vessel volume recovery"),
       ("OI-127 to 144", "Trace heating, freeze protection, ride-through, radiation-tolerant controller, power-free heater"),
       ("OI-164 to 171", "E-072 safety work packages (fire, safety layer, egress, heat, air, food safety, maintenance); DR-20 decided"),
       ("OI-195 to 198", "Moon plan items: siting, converter station, pad, CO2 buffer, load-shed set points, food reserve after a reactor failure (DR-28, DR-31, E-091)"),
       ("OI-226 to 251", "Adoption variants, harvest robots, Mars, power, gravity, dust lock, Earth twin, slim route, galley, Mars shared cell (E-131 to E-149)"), ("OI-252 to 262", "Test plans, phase one, claims and tests, crop margin, bigger crop plan follow-on (DR-87, DR-88)")]
sh = S("D-005"); head(sh, "Continuation of the D-003 hold register (same numbering), and the open items (OI) in the research catalog that this set refers to.")
_y5 = 9.9
if _r3: _y5 = sh.table(0.45, 9.9, _HD, _r3, _cw, size=6.0, rowh=_rh, title=f"Set hold register, continued from D-003 (HOLD {len(_r1) + len(_r2) + 1} to {len(rows)})") - 0.45
sh.table(0.45, _y5, ["Open item", "Subject"], OIS, [0.75, 5.9], size=6.0, rowh=_rh, title="Open items referenced by this set")
notes(sh, 7.4, 9.9, [("Bigger crop plan (DR-87, DR-88): crops grow 52.5% of the menu with EVA days on about 355 m2 lit, in growth rooms 13.67 m long (E-213 to E-217). Interfaces (D-610) and power steps (D-201, D-203, D-204) are updated. Per-room loads, flows and equipment on the other sheets are now all re-sized on the bigger plan, as of this revision: " + "module table, peaks and panel loads (D-100, D-200, D-310) now re-sized, HOLD 151 resolved (E-340); room air (D-311) now re-sized, HOLD 152 resolved (E-374); coolant loops (D-320, D-321) now re-sized, HOLD 153 resolved (E-366); water, drain-down and nutrient stocks (D-300, D-301, D-302, D-321) now re-sized, HOLD 154 resolved (E-371, E-372, DR-118); feeders, main bus, panel converters, diode ORs and the G1 and G2 heater feeders on D-205 now re-sized (E-340, E-344), ride-through units now ten strings (DR-106, E-348) and the electrical mass re-totalled (E-349), HOLD 155 resolved; harvest cells (D-410 to D-414) now re-sized, HOLD 156 resolved (E-369, E-370, DR-117); galley timing (D-510 to D-512) now re-sized, HOLD 157 resolved (E-372); residue loop (D-500, D-501) now re-sized, HOLD 158 resolved (E-373); heater gas (D-340) now re-sized, HOLD 159 resolved (E-375)" + ".", ["E-213", "E-214", "E-215", "E-216", "E-217"])], w=5.6)
save(sh, "D-005_Hold_register_continued_and_open_items")

# ---------------- D-001 ----------------
ABBR = {"A": "air (service code)", "BVAD": "NASA Baseline Values and Assumptions Document", "AHU": "air handling unit", "ANSI": "American National Standards Institute", "AT": "analyzer transmitter", "ATS": "automatic transfer switch",
 "BKP": "backup power source", "BR": "bioreactor", "CB": "circuit breaker", "CD": "condensate", "CO2": "carbon dioxide", "CTL": "controller",
 "CV": "check valve", "CW": "coolant water (habitat thermal loop)", "DMP": "damper", "DOS": "dosing", "DR": "decision record (research catalog)", "DWG": "drawing", "E": "electrical (service code)", "DS": "drawing standard (reference prefix)", "TYPE": "equipment type code (in tag formats)", "LCV": "level control valve", "TCV": "temperature control valve", "BFP": "backflow preventer", "M": "motor actuator (on dampers)",
 "EC": "electrical conductivity (nutrient strength)", "ECLSS": "environmental control and life support system", "ESB": "essential (survival) bus", "EVA": "extravehicular activity (work outside)", "F": "filter", "FCV": "flow control valve", "FN": "fan", "GAL": "galley",
 "GR": "growth room", "Gn": "typical growth module location (G1 to G4)", "HAB": "habitat (by others)", "HOLD": "undecided item; set register on D-003", "HX": "heat exchanger (cooling and dehumidifying coil)",
 "ID": "identification (as in P&ID)", "ISA": "International Society of Automation", "LED": "light-emitting diode", "LT": "level transmitter", "MDP": "main distribution panel", "MIT": "open-source license (MIT)",
 "MT": "humidity transmitter", "MUSH": "mushroom room", "NASA": "National Aeronautics and Space Administration", "NS": "nutrient solution", "NTS": "not to scale",
 "O2": "oxygen", "OI": "open item (catalog)", "P": "pump", "P&ID": "piping and instrumentation diagram", "PIO2": "inspired O2 pressure", "PNL": "panel", "PT": "pressure transmitter", "PWR": "power",
 "REQ": "requirement (catalog)", "REV": "revision", "RH": "relative humidity", "SI": "International System of Units", "SK": "storage (gas)", "SOL": "solids", "SP": "spine",
 "STK": "stock solution", "AFD": "arc-fault detection relay", "IMD": "insulation monitor", "K": "contactor", "SIS": "safety instrumented system (safety layer)", "XV": "safety shutoff valve", "PSV": "pressure relief valve", "HT": "hatch", "SHL": "pressure vessel shell", "RK": "crop rack", "ANN": "annunciator (alarm panel)", "PBA": "portable breathing apparatus", "UV": "ultraviolet disinfection unit", "FT": "flow transmitter", "FS": "flow switch", "EN": "enclosure", "ML": "mill", "DX": "dust extraction", "TC": "trace contaminant", "HTR": "heater", "RES": "reserve", "CO": "carbon monoxide", "CH4": "methane", "H2S": "hydrogen sulfide", "FC": "fails closed", "FO": "fails open", "FL": "fails in last position", "C": "controller function", "ESM": "equivalent system mass", "SF": "safety function", "WDT": "watchdog timer relay", "FA": "flame arrestor", "PDCV": "differential pressure control valve",  "TCS": "thermal control system", "TK": "tank", "TOX": "thermal oxidation step", "TRAY": "crop tray (root zone)", "TT": "temperature transmitter", "V": "valve", "W": "water", "pH": "acidity",
 "ppm": "parts per million by volume", "FER": "filtering escape respirator (90 min)", "EAN36": "enriched air, 36% oxygen (breathing gas)", "IEC": "International Electrotechnical Commission", "AWG": "American Wire Gauge", "NEC": "National Electrical Code", "XS": "product model code", "CL50": "product model code", "HL200": "product model code", "KRD": "product model code", "EPC15A": "product model code", "EVO700": "product model code", "R2": "product model code", "T10": "product model code",  "ETFE": "fluoropolymer wire insulation", "PFPE": "perfluoropolyether (oxygen-compatible grease)", "IRD": "interface requirements document",  "MS": "magnetic separator", "HEPA": "high-efficiency air filter", "RV": "rotary valve (dust choke)", "RO": "restriction orifice", "FL": "fusible link (melts in a fire)", "CYL": "spare breathing air cylinders (cache)", "HS": "hand switch or pull handle", "KIT": "refuge kit (CO2 removal)", "HOB": "induction hob", "OV": "oven (enclosed)", "HD": "hood (galley exhaust)", "WM": "water mist (fixed fire suppression)", "PFE": "portable fire extinguisher (fine water mist)", "CMB": "sealed combustion box (power-free heater)", "MVV": "millivolt gas valve (thermopile powered)", "EFV": "excess-flow valve (self-acting)", "PCV": "self-acting regulator", "TE": "temperature element (thermocouple, thermopile)", "IGN": "igniter", "BNR": "burner", "RP": "radiant panel", "HL": "heating loop", "HW": "heating loop (service code)", "FG": "fuel gas, methane (service code)", "ME": "methane (tag service code)", "OX": "oxygen (tag service code)", "PCM": "phase-change heat store", "GPHS": "radioisotope heat source", "RAD": "radiator", "OG": "process off-gas (service code)", "OR": "diode OR (feeds one load from either bus)", "NSSDC": "NASA space science archive", "EM": "emergency (TCS-EM loop)", "XO": "crossover tunnel between modules", "PDT": "differential pressure transmitter", "LS": "level switch (safety layer)", "TS": "temperature switch (safety layer)", "SHD": "load shed group (contactor K-SHD)", "ppO2": "oxygen partial pressure", "DFR": "default-run relay (fail-on outputs)", "HTT": "trace heating (lines and tanks)", "RT": "ride-through battery unit", "TSH": "temperature switch, high (diverse lighting cut)", "PI": "pressure indicator (local gauge)", "AA": "revision after Z", "AB": "revision after AA", "AC": "revision after AB", "AD": "revision after AC", "AE": "revision after AD", "AF": "revision after AE", "AG": "revision after AF", "AH": "revision after AG", "AJ": "revision after AH", "AK": "revision after AJ", "AL": "revision after AK", "AM": "revision after AL", "AN": "revision after AM", "AO": "revision after AN", "AP": "revision after AO", "AQ": "revision after AP", "AR": "revision after AQ", "AS": "revision after AR", "AT": "revision after AS", "AU": "revision after AT", "AV": "revision after AU", "AW": "revision after AV", "AX": "revision after AW", "AY": "revision after AX", "AZ": "revision after AY", "BA": "revision after AZ", "BB": "revision after BA", "BC": "revision after BB", "BD": "revision after BC", "BE": "revision after BD", "BF": "revision after BE", "BG": "revision after BF", "BH": "revision after BG", "BI": "revision after BH", "BJ": "revision after BI", "BK": "revision after BJ", "BL": "revision after BK", "BM": "revision after BL", "BN": "revision after BM", "BO": "revision after BN", "BP": "revision after BO", "BQ": "revision after BP", "BR": "revision after BQ", "BS": "revision after BR", "BT": "revision after BS", "BU": "revision after BT", "BV": "revision after BU", "BW": "revision after BV", "BX": "revision after BW", "BY": "revision after BX", "BZ": "revision after BY", "CA": "revision after BZ", "CB": "revision after CA", "CC": "revision after CB", "CD": "revision after CC", "CE": "revision after CD", "CF": "revision after CE", "CG": "revision after CF", "CH": "revision after CG", "CI": "revision after CH", "CJ": "revision after CI", "CK": "revision after CJ", "CL": "revision after CK", "CM": "revision after CL", "CN": "revision after CM", "CO": "revision after CN", "CP": "revision after CO", "CQ": "revision after CP", "CR": "revision after CQ", "CS": "revision after CR", "CT": "revision after CS", "HFE": "hydrofluoroether (low-freeze coolant)", "XV": "on-off valve (actuated)", "FCU": "fan-coil unit", "ISS": "International Space Station", "LFP": "lithium iron phosphate cell", "NW": "product model code", "NSX": "product model code", "S0": "sequence state", "S1": "sequence state", "S2": "sequence state", "S3": "sequence state", "S4": "sequence state", "S5": "sequence state", "S6": "sequence state", "S7": "sequence state", "S8": "sequence state", "IDSS": "International Docking System Standard", "ISPSIS": "space power interoperability standard", "ISPR": "International Standard Payload Rack", "CLPS": "Commercial Lunar Payload Services", "RKU": "upper-tier rack (DR-46)", "TEL": "tray elevator (DR-46)", "TSL": "temperature switch, low (self-acting thermostat)", "VT": "vibration transmitter", "BDD": "backdraft damper (gravity)", "FPV": "freeze protection valve (self-acting)", "VB": "vacuum breaker (lets air in to drain)"}
sh = S("D-001"); head(sh, "Read this sheet first. Concept set for the Mars to Table food system: growth modules G1 to G4, commons C1 process and spine SP; vessels, safety functions and egress included.")
y = sh.table(0.45, 9.85, ["Dwg", "Title", "Rev", "Status"], [(s, t, REV, "Concept") for s, t in SHEETS], [0.7, 4.3, 0.45, 0.8], size=6.2, rowh=0.15, title="Drawing index (controls the set; any sheet not listed here is not part of it)")
sh.m["index"] = [dict(number=s, title=t, rev=REV) for s, t in SHEETS]
REVS = [("A", "2026-11-23", "First issue (E-056)"), ("B", "2026-11-23", "Redrawn with symbols, tags, line numbers, holds and title blocks; atmosphere case B added"),
     ("C", "2026-11-23", "Peak loads; unique instrument tags; set-wide holds (D-003); humidity basis; controls"), ("D", "2026-11-23", "Check valves corrected; level control; safety holds; habitat tags; panel tags"), ("E", "2026-11-23", "Feeder current note; backflow preventer; coil control valve; allowance content"), ("F", "2026-11-23", "Rev E review fixes; safety layer, detectors, fail positions; new D-320, D-400, D-500, D-600, D-700"), ("G", "2026-11-23", "Rev F review fixes: coolant bypass, separate off-gas, C1 and spine detection, paired analyzers, reserve pump"), ("H", "2026-11-23", "Separate safety pressure sensor PT-Gn-114; controller watchdog; vessel design pressure; scale bars"),
     ("J", "2026-11-23", "D-700 depressurization alarm source corrected to PT-Gn-114 (one entry; not re-reviewed)"),
     ("K", "2026-11-23", "Spine smoke segments, dampers and detectors; module refuge; staggering note"),
     ("L", "2026-11-23", "Rev K review fixes: coolant half loops, load shed, allowance split, reserve controls, return damper"),
     ("M", "2026-11-24", "Relief nozzle; coolant flow and temperature trips; cooling interface; dc distribution"),
     ("N", "2026-11-24", "Emergency heat sink TCS-EM (new D-330); second connector and crossovers; panel loads; enclosure dp"),
     ("P", "2026-11-24", "Second essential bus ESB-02 (new D-210, DR-16); second air fan; heater duty; radiator area basis; coil lines"),
     ("Q", "2026-11-24", "Fail-on outputs; coil HX-Gn-E; second nutrient pump; diverse light cut; trace heat; ride-through"),
     ("R", "2026-11-24", "Freeze drains (FPV); pump suction valves; fan backdraft dampers; spine and commons pressure; fire-case times"),
     ("S", "2026-11-24", "Power-free heater (new D-340, DR-18); interface table completed; D-300 labels"),
     ("T", "2026-11-24", "Escape respirators, refuge CO2 kits, galley cooking line, inside gas shutoff, spine leak isolation (E-071)"),
     ("U", "2026-11-24", "E-072 findings: new D-610, D-620; enriched escape gas; room detection, mist; relief valves; mill, off-gas (E-073)"),
     ("V", "2026-11-24", "Research design basis: new D-611; inerted mill; off-gas oxidized in C1; battery bay; hatch equalization (E-074)"),
     ("W", "2026-11-24", "No dump valve; bioreactor containment; two safety boards; re-entry panel; two-way hatches (E-075)"),
     ("X", "2026-11-24", "Redraw pass: E-073 to E-075 changes into D-200, D-210, D-340, D-400, D-500, D-700 (E-076)"),
     ("Y", "2026-11-24", "E-076 gate design items; occupancy holds OH-01 to OH-04 (E-077)"),
     ("Z", "2026-11-24", "Exhaust vent fail closed; spine-seated hatch; burner start; vent outlets (E-078)"),
     ("AA", "2026-11-24", "Register sweep: open Catastrophic groups from E-072 to E-078 (E-079)"),
     ("AB", "2026-11-24", "Register groups still open after E-079 (E-080)"), ("AC", "2026-11-24", "E-080 findings: spine leak, duct isolation, off-gas (E-081)"), ("AD", "2026-11-24", "E-081 ledger and review findings (E-082)"), ("AE", "2026-11-24", "E-082 findings; review phase closed, human review required (E-083, DR-25)"), ("AF", "2026-11-25", "E-084: equalization valve, CO2 orifice, warm-crop heat, food tests"), ("AG", "2026-11-25", "DR-26: CO2 filter, cooker, leak procedure; table cells fitted (E-085)"), ("AH", "2026-11-25", "DR-27: Lookout window WIN-C1-01 added to C1 head (E-086)"), ("AJ", "2026-11-25", "DR-28 to DR-30: Moon sheets D-201 and D-401 added (E-090)"), ("AK", "2026-11-25", "DR-31: fourth Moon unit FSP-M-04; load-shed tiers (E-092)"), ("AL", "2026-11-25", "DR-33, DR-34: Earth sheets D-202 and D-402 added (E-095)"), ("AM", "2026-11-26", "Lookout room LK-C1-01 and hatch HT-LK-01 (DR-38, E-102)"), ("AN", "2026-11-26", "Vessels resized; two sections per growth room (DR-39, E-105)"), ("AO", "2026-11-26", "D-402 shell per E-108; labels off outlines (E-109)"), ("AP", "2026-11-26", "Labels off drawn lines; hidden hatch walls shown (E-111)"), ("AQ", "2026-11-26", "Shell and wall allowance set; narrower rooms (DR-40, DR-41, E-113)"), ("AR", "2026-11-26", "Labels clear of line widths; spine CO2 sensor moved (E-114)"), ("AS", "2026-11-26", "Real rack rows in the growth section; service share (DR-42, E-115)"), ("AT", "2026-11-26", "Growth room plan: work area over the girth joint (DR-43, E-116)"), ("AU", "2026-11-26", "Spine wall allowance added; spine outside diameter (E-117)"), ("AV", "2026-11-26", "Earth chamber sized to the flight room (E-118)"), ("AW", "2026-11-26", "Labels moved clear of lines (ink check, E-120)"), ("AX", "2026-11-26", "Vessel structure charged at the upper volume factor (DR-44, E-121)"), ("AY", "2026-11-26", "Crown height stated to the skin and to the liner (E-125)"), ("AZ", "2026-11-26", "Shorter growth rooms with an upper rack tier (DR-46, E-128)"), ("BA", "2026-11-26", "D-410 robotic harvest work cell (E-132) and D-800 adoption variants (E-131) added"), ("BB", "2026-11-26", "Robotic harvest records D-411 to D-414 added (DR-49, E-133)"), ("BC", "2026-11-26", "Hole time at DR-46 size on D-400; harvest load on D-200 (E-134)"), ("BD", "2026-11-26", "Mars power one-line D-203 and site plan D-403 added (E-135)"), ("BE", "2026-11-26", "Power chain D-204 added; ac transmission on D-201, D-203 (E-136)"), ("BF", "2026-11-27", "Gravity register D-405, Moon dust lock D-406 (E-137); DR-50, DR-51 decided"), ("BG", "2026-11-27", "Earth twin chamber D-407, crew lock D-408, cooling D-409 (E-138)"), ("BH", "2026-11-27", "D-800: published New Glenn envelope, narrower slim variant, station rack power, hatch traffic (E-139)"), ("BI", "2026-11-27", "D-800: NASA lander cargo envelope, short slim vessel Section C, tier with a lowered floor (E-140)"), ("BJ", "2026-11-27", "D-410: upper-tier block schedule and elevator duty; drum impact and cohesion in low gravity (E-141)"), ("BK", "2026-11-27", "D-411 enriched-oxygen route for every harvest part; D-611 NASA test point and two new tests (E-142)"), ("BL", "2026-11-27", "Gantry rails moved in to clear the liner; harvest masses from catalog parts (E-143)"), ("BM", "2026-11-27", "New galley sheets D-510 to D-512; real oven CO-C1 on D-500; galley power hold (E-144, E-145)"), ("BN", "2026-11-27", "Galley holds renumbered to follow the register; Rev BM gave them numbers already in use (E-145 correction)"), ("BO", "2026-11-27", "Galley feed decided: crop lights give way during cooking bursts (DR-54, E-146); galley energy corrected"), ("BP", "2026-11-27", "Dishwasher sanitizes with hot water at a single wash and rinse temperature, no chemical (DR-55, E-147)"), ("BQ", "2026-11-27", "Galley machines sourced to named products where found; galley panel and dishwasher stay specs (E-148)"), ("BR", "2026-11-27", "New sheet D-415: Mars shared harvest cell in G1 and the tray carry routes (DR-56, E-149)"), ("BS", "2026-11-27", "New sheet D-205: feeder, breaker and main bus schedule with aluminium feeders (DR-57, E-150)"), ("BT", "2026-11-27", "New sheet D-206: main board and essential bus locations and fire zones; D-205 adds the bus feeders (DR-58, E-151)"), ("BU", "2026-11-27", "D-206 names the main board breakers; HOLD 127 narrowed to a custom enclosure (E-152)"), ("BV", "2026-11-27", "New sheet D-207: fault currents, breaker duties and protection relays (DR-59, E-153)"), ("BW", "2026-11-27", "Ride-through units sized, behind converters; D-207 fault currents redone (DR-60, E-154)"), ("BX", "2026-11-27", "D-207 adds insulation monitoring, bonding and arc-fault settings (E-155)"), ("BY", "2026-11-27", "D-205 adds the electrical mass and cost roll-up; one-unit-out light dimming updated (E-156)"), ("BZ", "2026-11-27", "D-205 cost table charges the installed reactor fleet (DR-61)"), ("CA", "2026-11-27", "Mars mass total on D-205; one-out unit rating on D-204 with base converters (E-157)"), ("CB", "2026-11-27", "D-205 switchboard mass from a component build; HOLD 135 narrowed (E-158)"), ("CC", "2026-11-27", "Battery packs at the ISS packaging factor on D-205 and D-210; HOLD 135 narrowed (E-159)"), ("CD", "2026-11-27", "Battery bays sized on D-210; HOLD 133 resolved; bay mass on D-205 (E-160)"), ("CE", "2026-11-27", "Nine strings per ride-through unit on D-210 and D-205 (DR-63, E-161)"), ("CF", "2026-11-27", "Battery bay heaters added to the survival loads on D-210 (E-162)"), ("CG", "2026-11-27", "D-205 note on the main feeder: bus duct assessed and not taken (E-164)"), ("CH", "2026-11-27", "D-206 spine space check: cables and pipes fit, overhead kept for air ducts (E-165)"), ("CI", "2026-11-27", "Exchange air set on D-310 (HOLD 42 resolved); spine fan coils HOLD 136 on D-206 (E-166)"), ("CJ", "2026-11-27", "Spine fan coil ratings and coolant header space on D-206; fan coils added to the D-205 cost (E-167)"), ("CK", "2026-11-28", "Spine fan coils chosen with one spare per segment, HOLD 136 resolved, HOLD 137 duty test (E-168)"), ("CL", "2026-11-28", "Spine cooling on TCS-EM if TCS-HAB is lost; HOLD 138 (E-169)"), ("CM", "2026-11-28", "TCS-EM headers in the spine from the far end; HOLD 138 resolved (DR-64, E-170)"), ("CN", "2026-11-28", "TCS-EM in two loops: new D-331 outside loop, HX-EM-01 on D-330 (DR-65, E-171)"), ("CO", "2026-11-28", "TCS-EM loops sized on D-331, HOLD 139 resolved; outside loop added to D-205 cost (E-172)"), ("CP", "2026-11-28", "TCS-EM heat grows with spine coils, pumps and fans; radiator area on D-330, sizing on D-331, cost on D-205 (E-173)"), ("CQ", "2026-11-28", "Emergency radiator flat, facing up; Mars panels cleaned (DR-66, E-174)"), ("CR", "2026-11-28", "Mars radiator cleaning robot and dust monitor on D-331 (E-175)"), ("CS", "2026-11-28", "Register sweep: breaker ratings and load split holds resolved on D-200 (E-176)"), ("CT", "2026-11-28", "Commons loads rated; commons feeders sized on D-205; mill shed with the lights (DR-67, E-177)"), ("CU", "2026-11-28", "Non-lighting peaks checked (E-178); D-205 conductor label fixed"), ("CV", "2026-11-28", "One converter per panel section; diode OR rated (DR-68, E-179)"), ("CW", "2026-11-28", "Room heater HTR-Gn rated; G1, G2 emergency sections raised (DR-69)"), ("CX", "2026-11-28", "Growth-room panels placed; sections A and B apart (DR-70, E-181)"), ("CY", "2026-11-28", "Commons panel placed by the DR-70 rule; HOLD 144 resolved (E-182)"), ("CZ", "2026-11-28", "Harvest panel breakers and cables rated on D-412; HOLD 100 resolved (E-183)"), ("DA", "2026-11-28", "Bus voltage bands and transfer settings on D-207 (E-184)"), ("DB", "2026-11-28", "Condensate kept in each room (DR-71); new D-301 (E-185)"), ("DC", "2026-11-28", "Dosing stocks and residue route on new D-302 (E-186, DR-72)"), ("DD", "2026-11-28", "Condensate check and galley wastewater line; reserve corrected (E-187)"), ("DE", "2026-11-28", "Room air, set points and LED cold plates on new D-311 (E-188, DR-73)"), ("DF", "2026-11-28", "Ethylene side-stream filter; closed-loop mill extraction (E-189)"), ("DG", "2026-11-28", "CO2 returned by the habitat; store need set (E-190, DR-74)"), ("DH", "2026-11-28", "Commons cabin air and fan coil; C1 air line numbers (E-191)"), ("DI", "2026-11-28", "New D-612 set points; paramagnetic O2, more room air (DR-75)"), ("DJ", "2026-11-28", "Daily O2 balance corrected; habitat O2 makeup IR-10 (E-193)"), ("DK", "2026-11-29", "Residue loop sized on new D-501; press, nitrifier, filter (E-194)"), ("DL", "2026-11-29", "Module coolant loops sized on new D-321; water chosen (E-195)"), ("DM", "2026-11-29", "D-321 cold-soak note corrected: maker burst claim (E-195)"), ("DN", "2026-11-29", "Coolant drain-down with no power, nitrogen push, D-321 Detail A (E-196)"), ("DO", "2026-11-29", "D-800: growth vessel too long for the Starship standard payload volume (E-197)"), ("DP", "2026-11-29", "Vessels fly as bolted halves (DR-39 kept, DR-77); flights recounted (E-198)"), ("DQ", "2026-11-29", "Failure tests: habitat O2 makeup raised; harvest cells stay on at one unit out (E-199, DR-78)"), ("DR", "2026-11-29", "One-out crop light with harvest on, every loss counted; load-shed plan v8 (E-200)"), ("DS", "2026-11-29", "Condensate return guard: standby pump and make-up shutoff (E-201, DR-79)"), ("DT", "2026-11-29", "Digester outage mode: dry and burn residue in TOX-C1; IR-12; coolant pump speed rule (E-202, E-203, DR-80, DR-81)"), ("DU", "2026-11-29", "D-600 evidence column for each safety function (R-03 C2)"), ("DV", "2026-11-29", "Growth-room light schedule in two pairs; hourly O2 on IR-01 and IR-10 (E-204, DR-82)"), ("DW", "2026-11-29", "Food-system peak with the light schedule; habitat heat and radiator restated (E-205)"), ("DX", "2026-11-29", "Make-up water silver and iodine removal F-W-Gn; IR-13 water, IR-14 nutrient resupply (E-206)"), ("DY", "2026-11-29", "Phase one habitat interface rows on D-610 (E-211, DR-84)"), ("DZ", "2026-12-01", "Bigger crop plan, longer rooms, interfaces, power steps, re-size holds (E-218)"), ("EA", "2026-12-03", "Drain-tank vent outlet and entry rule on D-321 (DR-92, E-243, E-245)"), ("EB", "2026-12-05", "Corrections from three outside reviews (R-06, OI-335, E-298)"), ("EC", "2026-12-05", "Two-floor leak rule; D-611 times restated (DR-93, E-300)"), ("ED", "2026-12-05", "Commons meal air raised during meals (DR-94, E-301, E-302)"), ("EE", "2026-12-05", "Revision history continued on D-006; low-O2 trip basis (E-303)"), ("EF", "2026-12-05", "Low-O2 alarm means breathing sets on and leave; D-700 alarm actions aligned (DR-95, E-305)"), ("EG", "2026-12-05", "Stock pressure cookers at cabin pressure; bean cooking rule (DR-96, E-306)"), ("EH", "2026-12-08", "Earth chamber VC-E-01 lengthened for the longer growth room; HOLD 160 resolved (E-331)"), ("EI", "2026-12-08", "HOLD 162 and HOLD 163 added; D-400 cost table on current volumes (E-333 to E-336)"), ("EJ", "2026-12-08", "HOLD 164 added by decision DR-105 (E-337)"), ("EK", "2026-12-08", "HOLD 151 on D-201; second connector length held, not sourced (E-338)"), ("EL", "2026-12-08", "Earth twin loads and cooling on the bigger crop plan; HOLD 164 resolved (E-339)"), ("EM", "2026-12-08", "Power chain on the bigger crop plan: module table, peaks, load schedule, feeders; HOLD 151 resolved (E-340)"), ("EN", "2026-12-09", "MDP-01 re-totalled with the E-177 commons feeder; main cable rerun (E-342, OI-439)"), ("EO", "2026-12-09", "Panel converters, diode ORs and G1, G2 heater feeders on the bigger crop plan (E-344)"), ("EP", "2026-12-09", "Ride-through units ten strings each, bays full (DR-106, E-348, OI-446)"), ("EQ", "2026-12-09", "Electrical mass re-totalled on the bigger crop plan; HOLD 155 resolved (E-349)"), ("ER", "2026-12-10", "Earlier-plan O2 note fixed; D-300 water marked earlier plan (E-363)"), ("ES", "2026-12-10", "Earlier-plan sheets marked; D-200 notes re-sized; O2 balance on D-610 (E-365)"), ("ET", "2026-12-10", "Coolant loops re-sized on the bigger crop plan; HOLD 153 resolved (E-366)"), ("EU", "2026-12-10", "Emergency loop TCS-EM on the bigger crop plan (E-368, DR-116)"), ("EV", "2026-12-10", "Harvest sheets on the bigger crop plan; HOLD 156 resolved (E-369, E-370, DR-117)"), ("EW", "2026-12-10", "Water and galley sheets on the bigger plan; HOLD 154 and HOLD 157 resolved (E-372)"), ("EX", "2026-12-10", "Residue loop sheets on the bigger plan; HOLD 158 resolved (E-373)"), ("EY", "2026-12-10", "Room air sheet on the bigger plan; HOLD 152 resolved (E-374)"), ("EZ", "2026-12-10", "Heater gas on the current room and bigger plan; HOLD 159 resolved (E-375)"), ("FA", "2026-12-10", "Egress, refuge and freeze figures on the current room (E-376)"), ("FB", "2026-12-10", "Escape-set ratios on the current room's longest route (E-378)"), ("FC", "2026-12-11", "Battery mode after loss of both sources on D-210; HOLD 165 (DR-124, E-384)"), ("FD", "2026-12-11", "Battery mode switching K-BM-Gn on D-210; HOLD 165 resolved (E-385)"), ("FE", "2026-12-11", "Itemized survival load on D-201, D-202, D-210 (E-386, E-388)"), ("FF", "2026-12-11", "Earth twin survival load and standby chiller on D-202 (DR-126, E-391)"), ("FG", "2026-12-11", "Earth standby generator on D-202; HOLD 84 resolved (DR-128, E-393)"), ("FH", "2026-12-11", "Earth ac-to-dc conversion on D-202: PCS-E-01, PNL-E-SB, REC-E-SB (DR-129, E-394)"), ("FI", "2026-12-11", "PCS-E-01 and REC-E-SB channels resized on D-202; standby chiller named on D-409 (DR-130, E-395)"), ("FJ", "2026-12-13", "Freeze hold on D-400 and tray-water bridge on D-330 redone for the specified trays (DR-133, E-400)"), ("FK", "2026-12-13", "Thermal-mass water TK-TM-Gn on D-400; HOLD 166 resolved, HOLD 167 added (DR-134, E-401)"), ("FL", "2026-12-15", "Night boost on D-310, HOLD 168; night entry check and monitors on D-612 (DR-138, E-406)"), ("FM", "2026-12-16", "Plant-care automation on D-302 and D-410, HOLD 169 (DR-140, E-408)"),
    ("FN", "2026-12-17", "Thermal-mass water under the floor, containment rules on D-400 (DR-145, E-416)"), ("FO", "2026-12-17", "Automatic gas bank changeover and inside gauges on D-340 (DR-148, E-418)"),
    ("FP", "2026-12-18", "Heater gas-bank refill rule on D-612 (DR-150, E-420)"), ("FQ", "2026-12-18", "Thermal-mass water panels polyethylene, no silver, on D-400 (DR-154, E-423)"),
    ("FR", "2026-12-18", "Thermal-mass water UV loop on D-300 (DR-156, E-426)"), ("FS", "2026-12-28", "Escape times at drawn sizes, DR-93 rule, safety levels: D-611, D-400, D-610 (E-476)"), ("FT", "2026-12-28", "Crossovers moved, hatch sheet D-404, harvest stop, 15 trip values (E-480 to E-483)"), ("FU", "2026-12-28", "Build and start-up sheet D-801; spine flies as three pieces (E-484)"), ("FV", "2026-12-28", "Per-room tables on the refitted crop plan; G3 essential feeders 500 A (E-485)"), ("FW", "2026-12-29", "Commons CO2, nutrient return and air drawn; the last review findings closed (E-486 to E-488)"), ("FX", "2026-12-29", "Safety feeders and nutrient tanks sized; commons condensate; whole-base mass (E-489, E-490)"), ("FY", "2026-12-29", "New sheet D-802: soil, deck on the Moon, wider beds; what the soil does to the freeze holds (E-491 to E-501)"), ("FZ", "2026-12-29", "New sheet D-803: floor, racks and frames sized, air ducts placed (E-502 to E-505)"), ("GA", "2026-12-29", "Openings in the floors and a dull finish, so heat rises with no power; holds corrected (E-506, E-507)"), ("GB", "2026-12-29", "Mars growth rooms: 75 mm aerogel, half the freeze water, leak limit; liner, soil bags and ducts chosen (E-510 to E-512)"), ("GC", "2026-12-29", "Notes read the room tables, D-600 lights-off heat corrected (E-517); air valve drawn as a guarded sleeve, D-404 (E-518)"), ("GD", "2026-12-29", "Racks on back posts, hooked upper rows, every crop seed to store (E-519, E-523); room air follows oxygen (E-522)"), ("GE", "2026-12-30", "Pipe routes D-303, handrails D-804 (E-527); waste unit sized for more straw (E-526)"), ("GF", "2026-12-30", "Materials D-805, D-806 (E-529); escape doors between the shell ribs (E-531); tray cart on Mars (E-532)"), ("GG", "2026-12-30", "Planting that follows the crew, D-416 (E-530); joints that open by hand, D-807, and replacement parts, D-808 (E-533)"), ("GH", "2026-12-30", "D-416: the sowing rule after a fresh test (E-534) and CO2 from the Mars air (E-535); D-403: the intake freezes CO2 out"), ("GI", "2026-12-30", "Commons floor plan, D-513: places for the dryer, thresher, root store and repair room, and room kept for a cellar (E-536)"), ("GJ", "2026-12-30", "The cellar under the commons, built from the start: D-513, D-620, D-803 (E-537)"), ("GK", "2026-12-30", "New sheet D-514: smoke cover, power, dust, chips and fire water for the commons (E-538); D-205, D-513, D-620"), ("GL", "2026-12-30", "Every electrical load counted once: power, heat, light with a reactor out (E-539); tight duct valves also shut on smoke (E-540)"), ("GM", "2026-12-31", "Fire water worked out: high pressure, two sets under G1 and G4, pipes, 159 nozzles (E-541); new sheet D-621"), ("GN", "2026-12-31", "Thresher, dryer and root store controls, new sheet D-515 (E-542); smoke valves, new sheet D-622 (E-543)"), ("GO", "2026-12-31", "Corridor ducts, pipes and cables; safe openings, signs, escape lights; surface lock; soil kerbs; new sheets D-417, D-418, D-419 (E-544 to E-548)"), ("GP", "2026-12-31", "Fire water through every wall plate; corridor cooler and galley pipes; the habitat next door; new sheets D-420, D-421 (E-549 to E-551)"), ("GQ", "2026-12-31", "Coolers of the corridor on 4 degC water with pans, pumps and drains; lock and lines at the habitat door, new sheet D-422; warm part of the root store (E-553 to E-555)"), ("GR", "2026-12-31", "Clamps, racks, bellows and low points of the corridor's lines, new sheet D-423; small dampers in the corridor's air openings; small loads in the totals (E-556 to E-559)"), ("GS", "2027-01-01", "Cables and trays of a growth room, new sheet D-424; the heat in those cables is in the totals of power, heat and light (E-561); lighter walkthrough (E-560)"), ("GT", "2027-01-01", "What holds the pipes, gutters and hoses of a growth room, new sheet D-425; beams under the rounded ends of a room on D-803 (E-562)"), ("GU", "2027-01-01", "How a person reaches the high things of a growth room, new sheet D-426; lamp drivers in the right-hand cabinet, plugs brought down, mist valve in its pipe on D-424 (E-563)"), ("GV", "2027-01-01", "Cooling water of the lamps, new sheet D-427: all lamps cooled, jets in place of mixing valves, pipes laid in all four rooms; D-311, D-320, D-321, D-807 follow (E-564)"), ("GW", "2027-01-01", "Escape lamps: 29 moved, 10 added, light judged with plants and robot; D-418, D-514 (E-565)"), ("GX", "2027-01-01", "Waste loop corner of the commons, new sheet D-428: 50 missing machines, pipes and valves placed, room to work at each; D-500, D-501, D-513, D-514 follow (E-566)"), ("GY", "2027-01-02", "Cables, sensors, sockets and lamps of the commons and its cellar, new sheet D-429; kitchen inverter beside PNL-C1; D-200, D-205, D-418, D-428, D-510, D-512 follow (E-567)"), ("GZ", "2027-01-02", "Growth rooms: a way to every place where people stand, clips and channels for every cable, two heads for the heater gas detector on D-424, D-426, D-340; D-205 follows (E-568)"), ("HA", "2027-01-02", "Growth rooms: two stairs under the floor and the safety things that were in no picture, new sheet D-430: warm panels, drain tanks, small safety tanks, valves, handles; D-205, D-320, D-321, D-340, D-418, D-514, D-803 follow (E-569)")]
_early = REVS[:-1]; _late = REVS[-1:]
y = sh.table(0.45, y - 0.35, ["Rev", "Date", "Description"], [(_early[-1][0], _early[-1][1], f"This and every earlier revision, from the first ({_early[0][1]}): listed in full on D-004 and D-006")] + _late, [0.45, 0.85, 4.95], size=6.0, rowh=0.125, title="Revision history (latest; every revision is on D-004)")
GN = [("Concept drawings, not for construction. Not to scale (NTS) unless a scale is noted (D-400).", []),
      ("Safety reviews of this set are by artificial intelligence reviewers only, and their safety gate has not yet been passed (DR-25). Independent human review of the designs and of the review process is required before any use (DR-23).", []),
 ("Units SI. Pressures in kPa absolute. PIO2 (this sheet) and the crew CO2 limit (D-310) are also given in mmHg because NASA-STD-3001 states them that way. Trade sizes keep their own units: AWG, kcmil, inch tube, psia, degF.", []),
 ("Two load bases are shown: daily average (energy and water budgets) and peak with all lights on (sizing of feeders, panels, coolers and pipework). Target values are model expectations only (C-253).", ["C-253"]),
 ("Values are rounded from unrounded model figures, so columns may not add exactly.", []),
 ("Every number traces to the plant model or the research catalog. Reference prefixes: C- claim, E- experiment, REQ- requirement, OI- open item, DR- decision record, DS- drawing standard.", []),
 ("HOLD n marks an undecided item. Each has one set-wide number and is listed on D-003 with its open item. Do not assume a value, except where the hold names a planning value; figures that rest on one are marked.", []),
 ("Tags and line numbers follow D-002. One tag is one item everywhere in the set; CTL-Gn on D-300 is a reference to the controller drawn on D-310.", []),
 ("G1 to G4 share one arrangement, drawn once as TYPICAL (location Gn) on D-300, D-310, D-320 and D-400; a tag with Gn means one item in each of G1 to G4.", []),
 ("Habitat systems (power plant, backup source, CO2 storage, ECLSS including O2 removal, thermal loop, water processor) are by others, tagged -HAB; these sheets show interfaces and the food system's needs.", []),
 ("Lines crossing without a dot are not connected. Arrows show normal flow direction. Off-sheet connectors point in the flow direction.", []),
 ("Case A is the baseline. Case B is a lower-O2 variant carried for fire safety (DR-13); it raises shell pressure, not crop or crew O2.", ["REQ-036"]),
 ("Drawing standard DS-001 and its tests (E-058, E-059) are in the project Drive. Failure positions FC and FO are defined on D-002.", [])]
yg = notes(sh, 6.75, 9.95, GN, "General notes", w=4.2)
sh.t(6.75, yg - 0.12, "Credit and license", size=7, weight="bold", role="ref")
sh.t(6.75, yg - 0.3, "Christopher Blake Head, Navigator's Log R&D.", size=6.5, role="ref"); sh.t(6.75, yg - 0.45, "Drawings: Creative Commons Attribution 4.0. Generator code: MIT license.", size=6.5, role="ref")
yenv = sh.table(6.75, yg - 0.95, ["Site (both carried)", "Moon", "Mars", "Source"], [("Outside pressure (kPa)", "vacuum", "about 0.6", "NSSDC"), ("Gravity (m/s2)", "1.62", "3.71", "NSSDC"), ("Day length", "29.5 d (14 d night)", "24.6 h (sol)", "NSSDC"),
    ("Radiator sky assumed (degC)", "-123 to -23", "-123 to -23", "E-057"), ("Radiator dust", "yes", "yes, storms", "held")], [1.5, 1.05, 0.95, 0.6], src_rows=[["NSSDC"], ["NSSDC"], ["NSSDC"], ["E-057"], []], size=6.0, rowh=0.17, title="Design basis: outside environment (both sites)")
yb = sh.table(6.75, yenv - 0.31, ["Item", "A baseline", "B lower-O2 variant", "Source"],
   [("Total pressure (kPa abs)", "56.5", "66.2", "REQ-011, REQ-036"), ("O2 (%)", "34", "28.5", "REQ-011, REQ-036"), ("ppO2 (kPa)", f1(56.5 * .34), f1(66.2 * .285), "REQ-011, REQ-036"), ("PIO2 (mmHg)", f0((56.5 * 7.50062 - 47) * .34), f0((66.2 * 7.50062 - 47) * .285), "REQ-011, REQ-036")],
   [1.45, 0.65, 1.05, 0.9], src_rows=[["REQ-011", "REQ-036"]] * 4, size=6.2, rowh=0.13, title="Design basis: cabin atmosphere cases")
yb = sh.table(6.75, yb - 0.29, ["Item", "Value", "Source"], [("Cabin temperature (degC)", "18 to 27", "REQ-011"), ("Crew RH (%)", "min daily mean 25; comfort 30 to 60", "NASA-STD-3001"), ("Crew (persons)", "15", "REQ-001"),
   ("Room cross-section (m)", f"{f2(SZ['growth']['floor_width'])} wide x 2.55 clear", "E-113"), ("Growth vessel (m)", f"diameter {f2(SZ['growth']['D'])}, cylinder {f2(SZ['growth']['cyl_len'])}", "E-113"), ("Commons vessel (m)", f"diameter {f2(SZ['commons']['D'])}, cylinder {f2(SZ['commons']['cyl_len'])}", "E-113"), ("Spine vessel (m)", f"diameter {f2(SZ['spine']['D'])}, length {f1(SZ['spine']['len'])}", "E-113")],
   [1.5, 2.0, 0.75], src_rows=[["REQ-011"], ["NASA-STD-3001"], ["REQ-001"], ["E-113"], ["E-113"], ["E-113"], ["E-113"]], size=6.2, rowh=0.13, title="Design basis: size, crew and humidity")
sh.t(6.75, yb - 0.13, "Growth room RH and temperature set points: see D-311 (E-188).", size=6.2, role="ref", src=["E-188"])
import re as _re
_revk = sorted([k for k, v in ABBR.items() if _re.fullmatch(r"[A-C][A-Z]", k) and v.startswith("revision after")]); _seqk = sorted(k for k, v in ABBR.items() if v == "sequence state"); _pmk = sorted(k for k, v in ABBR.items() if v == "product model code")  # E-114: draw revision letters as one entry
ab = sorted([(k, v) for k, v in ABBR.items() if k not in _revk and k not in _seqk and k not in _pmk] + [("Models", ", ".join(_pmk) + ": galley and power models"), (f"{_revk[0]}-{_revk[-1]}", "revision letters after Z (see revision history)"), (f"{_seqk[0]}-{_seqk[-1]}", "harvest sequence states (D-413)")], key=lambda kv: kv[0].lower()); sh.t(11.0, 10.12, "Abbreviations", size=8, weight="bold", role="ref")
col, yy = 0, 9.95
for i, (k, v) in enumerate(ab):
    lns = wrap(v, 27)[:2]; hgt = 0.111 + 0.084 * (len(lns) - 1)
    if yy - hgt < 2.05: col += 1; yy = 9.95
    x = 11.0 + col * 1.92
    sh.t(x, yy, k, size=6, weight="bold", role="ref")
    for j, ln in enumerate(lns): sh.t(x + 0.42, yy - 0.084 * j, ln, size=6, role="ref")
    yy -= hgt
assert col <= 2, "abbreviations overflow"; sh.m["abbreviations"] = ABBR
save(sh, "D-001_Drawing_index_notes_abbreviations")
# E-118 / OI-217: complete revision history on its own sheet
_R4 = REVS[:131]; _R6 = REVS[131:]   # E-303 (OI-340): D-004 is full at 131 revisions (A to ED); later revisions continue on D-006
sh = S("D-004"); head(sh, "Every revision of this set, first to latest. D-001 shows the latest revisions and points here; no row is ever removed. Continued on D-006.")
_h = max((len(_R4) + 1) // 2, len(_R4) - 60)  # Rev ED (E-302): right column 60 rows, the last space above the title block (capacity about 131, full; OI-340); Rev DU: rows 0.125 in, right column 56 rows (capacity about 129); E-186: the right column stops above the title block; E-195: rows 0.135 in
for _c, _part in enumerate((_R4[:_h], _R4[_h:])):
    sh.table(0.45 + _c * 8.1, 9.85, ["Rev", "Date", "Description"], _part, [0.45, 0.85, 6.4], size=6.0, rowh=0.125, title="Revision history" + (" (continued)" if _c else ""))
save(sh, "D-004_Revision_history")
# E-303 (OI-340): continuation sheet, same format; left column first (about 72 rows), then right (about 60)
sh = S("D-006"); head(sh, "Revision history continued from D-004, which is full at 131 revisions. No row is ever removed (OI-340, E-303).")
_h6 = min(len(_R6), 70)
for _c, _part in enumerate((_R6[:_h6], _R6[_h6:])):
    if _part: sh.table(0.45 + _c * 8.1, 9.85, ["Rev", "Date", "Description"], _part, [0.45, 0.85, 6.4], size=6.0, rowh=0.125, title="Revision history (continued)" + (" (2)" if _c else ""))
save(sh, "D-006_Revision_history_continued")

# ---------------- D-450 decoy (review control; not part of the set) ----------------
sh = Sheet("D-450", "Hatch and penetration detail", 9, TOTAL, REV, MH); sh.checked = "E-128 auto check; safety gate not yet passed (DR-25)"; head(sh, "Hatch HT-G2-01 and spine penetrations.")
sh.sym("hatch", 3.0, 7.0, tag="HT-G2-01", tag_pos="below", scale=1.5)
sh.line("W", [(1.0, 8.0), (5.0, 8.0)], "W-HT-01", label_pos=(3.0, 8.03)); sh.line("W", [(1.0, 6.0), (5.0, 6.0)], "W-HT-01", label_pos=(3.0, 6.03))
sh.offsheet(5.0, 8.0, "D-999", "W-HT-01", direction="right")
sh.hold(3.6, 7.0, "Hatch seal material", "OI-102")
sh.t(1.0, 5.4, "HOLD 3", size=6, role="hold", weight="bold", color="#922b21"); sh.m["hold_refs"].append("HOLD 3"); sh.t(1.5, 5.4, "hatch opening force", size=6, role="ref")
m = sh.finalize(os.path.join(OUT, "D-450_Hatch_detail"), holdpos=(11.15, 9.8), keypos=(0.45, 2.55)); m["decoy"] = True
json.dump(m, open(os.path.join(OUT, "manifest_D-450.json"), "w"), indent=0)
print("built", len(MANI))
