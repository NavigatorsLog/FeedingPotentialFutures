# E-479 scene list and checks. Usage: python3 scenes_E479.py REPO OUT.json. AI safety gate not yet passed; human review required (DR-25).
import json, os, sys, collections
REPO, OUT = sys.argv[1:3]
S = [ # episode, scene, label, records, what still has to come first, open item
 (1, "The Earth twin stands on its site near Fresno, with its saddles, crew lock and cooling", "SHOW", ["D-402", "D-407", "D-408", "D-409"], "", ""),
 (1, "The Earth twin is put together, step by step", "WAIT", ["OI-269"], "a staged plan: built, commissioned, tested, accepted", "OI-269"),
 (1, "Tests on Earth: seed cassette, galley, fire and leak tests, with pass marks set beforehand", "SHOW", ["D-611", "E-447", "E-459"], "", ""),
 (2, "A room's shell is made: aluminium-lithium skin, ring frames every metre, triangle-pattern lining", "LABEL", ["DR-40", "DR-45", "D-400"], "how it is welded and inspected; the shell is still on hold", "OI-102"),
 (2, "Racks, lights and pipes go in, and the room is finished as two halves", "LABEL", ["DR-39", "E-198", "D-400"], "what is fitted on Earth and what is fitted after landing", "OI-305"),
 (3, "Twelve loads: eight growth halves, two commons halves, two corridor pieces", "SHOW", ["E-198", "DR-77", "DR-39"], "", ""),
 (3, "A half slides into the ship's bay with about 0.15 m to spare", "OTHERS", ["E-197", "E-198"], "the ship is someone else's; only its published bay size is on record", ""),
 (3, "Everything else is loaded: reactors, cables, food, seed, spares", "WAIT", ["OI-270"], "one list of every mass, with its place on a flight", "OI-270"),
 (4, "The order of flights: cargo a window early, landed and confirmed before the crew leaves", "SHOW", ["DR-185", "E-467", "DR-165"], "", ""),
 (4, "The trip: days to the Moon, about 275 days to Mars, windows 780 days apart", "LABEL", ["E-464", "DR-183"], "timing is accepted for now, not our own trajectory", ""),
 (4, "Landing on a pad 2 km from the base", "OTHERS", ["D-401", "D-403", "E-089"], "the lander is someone else's; the pad surface and approach are still on hold", "OI-239"),
 (5, "A half comes off the lander", "WAIT", ["DR-39"], "no crane, ramp or lifting points on any record", "OI-305"),
 (5, "It travels 2 km to the base", "WAIT", ["D-401", "D-403"], "no carrier, route, load or speed on any record", "OI-305"),
 (5, "Two halves meet, are bolted, sealed and checked for leaks", "LABEL", ["DR-39", "DR-43", "OI-496"], "the joint itself: bolts, seal, preload, leak test", "OI-496"),
 (5, "Rooms are joined to the corridor, with hatches and crossovers", "LABEL", ["D-400", "D-700"], "the size of the hatch opening, the order of joining", "OI-305"),
 (5, "Insulation goes on, then at least half a metre of soil", "LABEL", ["DR-41", "D-611", "D-400"], "which machine moves the soil, how much, how long", "OI-305"),
 (5, "Four reactors go out 3 km and their cables come back", "LABEL", ["E-091", "E-136", "D-204", "D-401", "D-403"], "who places them, and the final sites", "OI-239"),
 (5, "Radiators are laid out", "LABEL", ["E-433", "D-330", "D-403"], "their place and how they unfold; the main field is by others", "OI-305"),
 (6, "First air, first power, first water, each step with a stop or go", "WAIT", ["OI-485", "OI-285", "OI-305"], "a start-up sequence from a dead, empty base, with a check at every step", "OI-305"),
 (6, "The empty farm is checked, then planted room by room while the lights build up over 12 weeks", "SHOW", ["E-048", "E-258", "C-251"], "", ""),
 (6, "Mars: the farm grows for months before anyone arrives, or the crew bring a reserve", "LABEL", ["E-444", "DR-166"], "two options are kept on purpose; robots to tend it alone don't exist yet", ""),
 (7, "Planting, growing, harvest, wash and reseed", "SHOW", ["D-410", "D-411", "D-413", "D-414"], "", ""),
 (7, "Mars: crew carry trays through the corridor to the shared robot", "SHOW", ["D-415", "DR-53", "DR-56"], "", ""),
 (7, "Milling, baking, cooking and eating together", "SHOW", ["D-510", "D-511", "D-512"], "", ""),
 (7, "Waste becomes plant food, mushrooms and ash", "SHOW", ["D-500", "D-501"], "", ""),
 (7, "Water and air go round", "SHOW", ["D-300", "D-310", "D-301"], "", ""),
 (7, "Sleep, exercise, medicine, time off", "OTHERS", ["D-100"], "the habitat is someone else's", ""),
 (8, "A reactor stops and the lights dim in steps", "SHOW", ["E-091", "D-600", "D-203"], "", ""),
 (8, "Fire in the corridor", "SHOW", ["D-700", "D-206", "E-061"], "", ""),
 (8, "A leak, and how long the crew have to get out", "LABEL", ["E-475", "D-611", "OI-573"], "mask first or hatch first needs medical and safety people", "OI-573"),
 (8, "A cargo landing is lost", "SHOW", ["E-467", "DR-185"], "", ""),
 (8, "The crew miss their ride home", "LABEL", ["E-469", "OI-562"], "seats home are the mission's to solve", "OI-562"),
 (8, "Handing over or shutting down at the end of a stay", "LABEL", ["D-401", "OI-258"], "what ends a stay is not defined", "OI-258"),
]
NAMES = {1: "Built and run on Earth", 2: "Making the rooms", 3: "Packing and launch", 4: "The flight and the landing", 5: "Putting it together", 6: "Waking it up", 7: "Living there", 8: "When things go wrong"}
cat = json.load(open(REPO + "/site/assets/data/catalog.json", encoding="utf-8")); d = json.load(open(REPO + "/site/assets/data/decisions.json", encoding="utf-8")); d = d if isinstance(d, list) else d["decisions"]
ids = {r[0] for t in cat.values() for r in t["rows"]} | {x["id"] for x in d} | {f[:-5] for f in os.listdir(REPO + "/question-ledger/projects/mars-to-table/evidence/drawings") if f.startswith("D-")}
def faults(rows): return [(s, r) for _, s, l, rec, w, o in rows for r in rec + ([o] if o else []) if r not in ids] + [(s, "SHOW with fewer than two records") for _, s, l, rec, w, o in rows if l == "SHOW" and len(rec) < 2] + [(s, "gap not named") for _, s, l, rec, w, o in rows if l in ("LABEL", "WAIT") and not w]
f = faults(S); decoy = faults(S + [(5, "planted", "SHOW", ["D-999", "D-400"], "", "")]); n = collections.Counter(x[2] for x in S)
mid = [x for x in S if x[0] == 5 or x[1].startswith("First air")]
R = dict(experiment="E-479", scenes=len(S), counts=dict(n), faults=f, control_harvest_SHOW=[x[2] for x in S if x[1].startswith("Planting")] == ["SHOW"], decoy_crane_WAIT=[x[2] for x in S if x[1].startswith("A half comes off")] == ["WAIT"], decoy_missing_record_caught=len(decoy) == len(f) + 1, P1_under_half_SHOW=n["SHOW"] < len(S) / 2, P2_landing_to_power_none_SHOW=all(x[2] in ("WAIT", "LABEL") for x in mid), rows=[dict(episode=e, name=NAMES[e], scene=s, label=l, records=r, first=w, item=o) for e, s, l, r, w, o in S])
json.dump(R, open(OUT, "w"), indent=1); print({k: v for k, v in R.items() if k != "rows"})
