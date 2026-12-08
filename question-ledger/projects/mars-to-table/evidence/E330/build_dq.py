"""DR-103 drawing question bank (DQ). Writes drawing_questions.json and drawing_questions.md.
Stages: B before drawing, D while drawing, R at release (after). Modules: CORE (every drawing), PID, PLAN (plans, sections, arrangements),
ONELINE (electrical one-lines), SITE (site plans), SCENE (3D walkthroughs), IMAGE (AI concept images). Written by Claude [CL] for Christopher's request (DR-103)."""
import json

Q = []
def q(mod, stage, topic, text, why):
    Q.append(dict(id=None, module=mod, stage=stage, topic=topic, q=text, why=why))

# ---------------- CORE: every drawing, diagram, scene or image ----------------
C = "CORE"
q(C, "B", "Purpose", "What question is this drawing for, and who will use it to decide or build what?", "a drawing without a stated use collects detail nobody needs and misses detail somebody does")
q(C, "B", "Purpose", "What kind of drawing is it (P&ID, plan, section, one-line, site plan, 3D scene, concept image), and is that the right kind for the question?", "each kind can carry some facts and not others")
q(C, "B", "Scope", "What is inside the drawing's boundary, what is outside, and where does it hand over to another drawing or another party?", "unstated boundaries are where interfaces get lost")
q(C, "B", "Scope", "Which base or bases (Moon, Mars, Earth twin) does it apply to, and what differs between them?", "one drawing shared by three bases hides the differences")
q(C, "B", "Sources", "Which records does it draw from (sheets, experiments, decisions, data values, sources), at which revision?", "every value needs a home before it is drawn")
q(C, "B", "Sources", "Which values does it need that no record holds yet?", "this is the list of placeholders before they are drawn")
q(C, "B", "Sources", "Does any source disagree with another source on a value this drawing will show?", "conflicts found before drawing are cheap; after, they are buried")
q(C, "B", "Audience", "Who must be able to read it: an engineer, a reviewer, a crew member, the public? What do they already know?", "sets the symbols, the notes and the plain-language summary")
q(C, "B", "Safety", "Which safety functions, hazards or occupancy holds does it touch?", "safety content needs the strictest sourcing")
q(C, "D", "Identity", "Does it carry a unique number, a title, a revision, a date and a status (concept, for review, approved)?", "a drawing that cannot be named cannot be checked or superseded")
q(C, "D", "Identity", "Does it say who drew it, who checked it, and who approved it, and is any of those an AI?", "DR-25: no AI review counts as human review")
q(C, "D", "Units", "Are the units stated once for the whole drawing, and is every number in them?", "mixed units are a classic, silent error")
q(C, "D", "Scale", "Is it to scale, partly to scale, or not to scale, and is that stated where a reader will see it?", "a not-to-scale drawing read as scaled gives wrong distances")
q(C, "D", "Orientation", "Is orientation given (north, up, flow direction, viewing direction) wherever it matters?", "the same layout read mirrored is a different layout")
q(C, "D", "Values", "For every number shown: is it printed from a record, worked out (with the formula), a modelling choice, or a placeholder, and does the drawing say which?", "the provenance rule (E-329): no unknown dimension may look like a specification")
q(C, "D", "Values", "Is each number shown at the precision of its source, no more and no less?", "0.575 shown as 0.57 misstates the source; 7.7 shown as 7.700 overstates it")
q(C, "D", "Values", "Is any value shown twice on this drawing or on another, and do the two agree?", "duplicated values drift apart between revisions")
q(C, "D", "Values", "Does every value that will be built to have a tolerance or a stated range?", "a single number with no range is a guess presented as a target")
q(C, "D", "Values", "Are design values marked as design, never as measured?", "no hardware has been built (FACT-03) and no Earth-twin test has run (FACT-01)")
q(C, "D", "Placeholders", "For every placeholder: what value is needed, why, its plausible range, who decides it, and which open item or HOLD settles it?", "the placeholder rule: a placeholder must point at the decision it waits for")
q(C, "D", "Placeholders", "Is every undecided item shown as a HOLD with its number, and does the HOLD appear in the register?", "a HOLD that is drawn but not registered will never be closed")
q(C, "D", "Identity of parts", "Does every part, line, room and instrument carry a tag that is unique across the whole package?", "two parts with one tag, or one part with two, breaks every cross-reference")
q(C, "D", "Identity of parts", "Does every tag follow the tag rules on D-002, and is every prefix in the glossary?", "readers decode tags from the rules")
q(C, "D", "Interfaces", "Where a line, wire, duct or route leaves the sheet, does it say where it goes (sheet and point), and does the other sheet say where it came from?", "OI-417 item 6: a line that left one box on one sheet and another box on the next")
q(C, "D", "Interfaces", "Where it meets work by others (habitat, lander, partner), is the interface stated with its values and its owner?", "by-others boundaries need an interface control sheet (OI-278)")
q(C, "D", "Materials", "Is the material of every part that carries load, pressure, heat or food contact stated or held?", "material decides strength, compatibility and food safety")
q(C, "D", "Environment", "Are the conditions it must survive stated: pressure, temperature range, gravity, dust, radiation, humidity?", "conditions drive every sizing; unstated ones are assumed Earth-normal")
q(C, "D", "Environment", "Is thermal expansion or contraction over that temperature range considered where parts are long or joined?", "OI-425: thermal loads have no record yet")
q(C, "D", "Loads", "Are the loads stated (weight, pressure, impact, vibration, cycles) and where they go (load path)?", "a part drawn without its load path cannot be sized (HOLD 60)")
q(C, "D", "Operation", "Which operating modes does it cover (normal, startup, shutdown, maintenance, emergency, storm, power loss), and is each mode's state shown or referenced?", "most accidents happen outside normal mode")
q(C, "D", "People", "Can a person reach, see, operate, maintain and leave every part they must, at the gravity of the base?", "access and egress problems are drawn in, not added later")
q(C, "D", "People", "Are clearances, hatch sizes and routes for people, carts and trays shown or held?", "the Moon dust lock's structure, hatch sizes and cart fit are still open (HOLD 113, 114; D-406)")
q(C, "D", "Safety", "Is every safety device on it (relief, trip, interlock, detector, isolation) shown with its set point or held?", "a safety device without a set point does nothing on paper")
q(C, "D", "Safety", "Does it show what happens when a part fails, or point to where that is worked?", "failure behaviour is part of the design, not an appendix")
q(C, "D", "Redundancy", "Where a function needs redundancy, are both trains shown, and are they physically separated?", "redundant parts in one place fail together")
q(C, "D", "Notes", "Does every note say something the drawing cannot show, and is every note still true?", "stale notes outlive the geometry they describe")
q(C, "D", "Notes", "Is there a plain-language summary of what the drawing shows and what is still open?", "the project's writing standard; reviewers outside the field read it first")
q(C, "R", "Checks", "Has every value been checked against its source by someone or something other than its author, and is that recorded?", "self-checking finds what you expect, not what is there")
q(C, "R", "Checks", "Has every tag, line and HOLD on it been checked for coverage (in a record or stated out of scope) before review?", "E-323's lesson: coverage after review is too late")
q(C, "R", "Consistency", "Does it agree with every other drawing, page, scene and image that shows the same thing?", "R-11 found the walkthrough calling module 2 module 1")
q(C, "R", "Consistency", "Do the sheet and its own tables agree (a drawn size against a scheduled size, a drawn length against a stated length)?", "HOLD 160: the chamber drawn 13.6 m while the room it holds is 13.67 m")
q(C, "R", "Consistency", "Does the same item have the same name and meaning wherever it appears (drawings page, safety page, ledger)?", "HOLD 60 meant one thing on the drawings page and another on the safety page (OI-417)")
q(C, "R", "Revision", "Is every change since the last revision listed, with the reason and the decision or experiment behind it?", "an unexplained change cannot be reviewed")
q(C, "R", "Revision", "Are superseded values struck through or listed, not silently replaced?", "history is evidence")
q(C, "R", "Revision", "Does the release record name this revision, and do all pages that show it name the same one?", "CQ-01: pages naming different revisions")
q(C, "R", "Review", "Has it had the review its use needs (AI, human, specialist, code authority), and is the status line honest about which?", "DR-25: AI safety gate not yet passed; human review required")
q(C, "R", "Review", "Were planted errors (decoys) used to show the review could catch a wrong value?", "a review that cannot fail tells you nothing")
q(C, "R", "Open items", "Is every open question found while drawing recorded as an open item or HOLD, not left in a note?", "questions that live only in notes are lost at the next revision")
q(C, "R", "Publication", "Is it published where people look (drawings page, package PDF, repository) and linked from every page that relies on it?", "a drawing nobody can find does not inform decisions")
q(C, "R", "Accessibility", "Can someone who cannot see the picture get its content (text table, tag list, alt text)?", "R-11 (R11-06): no full text listing of connections")

# ---------------- PID: piping and instrument diagrams ----------------
M = "PID"
q(M, "D", "Lines", "Does every line carry a line number, a fluid class and a flow direction, with continuity through every off-sheet connector?", "P&ID checklists check line continuity through off-page connectors")
q(M, "D", "Lines", "Is every pipe or duct size, pressure class and material stated or held?", "OI-418: sizes and materials not yet on the walkthrough parts")
q(M, "D", "Lines", "Does every short connection (a tank to its pump, a branch to its header) carry its own line id?", "OI-417 item 3: suction pipes with no line id")
q(M, "D", "Equipment", "Does every piece of equipment carry a tag, a duty (flow, head, capacity) and its rating or a HOLD?", "equipment numbers and specs should agree with the equipment list")
q(M, "D", "Instruments", "Does every instrument carry an ISA-style tag and a loop number, and does its location (field, panel, room air) show?", "ANSI/ISA-5.1 tags tell the measured variable and function")
q(M, "D", "Instruments", "Is every alarm and trip set point given, with its basis and the action it causes?", "set points belong with the instrument and the safety table (D-612)")
q(M, "D", "Instruments", "Is every sensor drawn inside the space it measures?", "OI-417 item 4: room sensors drawn outside the room")
q(M, "D", "Valves", "Is every valve's normal position, fail position and operator (hand, automatic) shown?", "Q-2488: an automatic shutoff (LCV-Gn-205) was first taken for a manual control, until blind review corrected it")
q(M, "D", "Safety", "Does every space or vessel that can be overpressured have relief, and does the relief discharge somewhere safe?", "relief without a safe discharge moves the hazard")
q(M, "D", "Drains and vents", "Are high-point vents, low-point drains and freeze protection shown where the line can trap gas, liquid or ice?", "E-196: drain-down with no power")
q(M, "D", "Labels", "Does every label name the line it sits on, and is no label carrying a different line's number?", "OI-417 items 2 and 5: labels naming the wrong lines")
q(M, "R", "Consistency", "Do the P&ID, the line list, the equipment list, the set-point table and the control description agree?", "P&ID checklists cross-check the instrument index, control philosophy and line list")

# ---------------- PLAN: plans, sections, arrangements, details ----------------
M = "PLAN"
q(M, "D", "Views", "Are there enough views and sections to fix every part's position in three dimensions?", "a plan alone cannot place anything vertically")
q(M, "D", "Dimensions", "Is every part placed by a dimension from a stated datum, not only by its drawn position?", "drawn positions on a not-to-scale sheet are not dimensions")
q(M, "D", "Dimensions", "Is every dimension needed to build it present once, and no dimension duplicated?", "checklists ask whether any dimension is duplicated")
q(M, "D", "Structure", "Are ring frames, floor beams, supports, anchors and foundations shown or held, with the loads they carry?", "HOLD 60: rack anchoring, ring frames and floor structure")
q(M, "D", "Pressure boundary", "Is the pressure boundary shown, with every penetration, hatch, seal and relief on it?", "R-12: pressure boundary layer; HOLD 61 and HOLD 65")
q(M, "D", "Clearances", "Are walkways, work areas, hatch openings and maintenance envelopes shown with their sizes?", "people need room to work and leave")
q(M, "D", "Fit", "Does everything drawn inside fit (racks inside the liner, tanks under the floor, chamber around the room)?", "HOLD 160: room longer than its chamber")
q(M, "D", "Shipping", "Does it fit the vehicle or path it travels in, and are the sections it is split into shown?", "each growth vessel and the commons fly as two bolted halves (DR-39, E-198)")

# ---------------- ONELINE: electrical one-lines ----------------
M = "ONELINE"
q(M, "D", "Ratings", "Does every source, bus, feeder, breaker, converter and load carry its rating, or a HOLD?", "unrated parts cannot be coordinated")
q(M, "D", "Protection", "Is fault current, protection and coordination shown or referenced for every bus?", "D-207 carries fault currents and relays")
q(M, "D", "Modes", "Is the load-shed order and the restore order shown for each loss case?", "Q-2452: return-to-normal criteria are not defined; the only restore order is for power")
q(M, "R", "Consistency", "Do the one-line, the feeder schedule, the panel locations and the load list agree?", "the D-205 feeder schedule and E-213 give different design loads, not yet reconciled (OI-263)")

# ---------------- SITE: site plans ----------------
M = "SITE"
q(M, "D", "Distances", "Is every stand-off given as a number with its basis (blast, ejecta, radiation, setback)?", "D-401 gives distances (reactors 3.06 km, landing pad 2 km) but the reasons live elsewhere")
q(M, "D", "Directions", "Are bearings and relative positions given, or is the sheet clearly marked as distances only?", "the walkthrough's bearings are illustrative because no sheet gives them (E-324, E-328)")
q(M, "D", "Ground", "Are terrain, ground conditions, cover and excavation stated or held?", "the R-12 reviewer noted the Mars record does not establish regolith cover thickness")
q(M, "D", "Partner", "Is everything by others shown as by others, with no design invented for it?", "DR-102: partner spaces stay empty")

# ---------------- SCENE: 3D walkthroughs ----------------
M = "SCENE"
q(M, "B", "Records", "Does every object to be drawn come from a reviewed record, and is coverage checked before review?", "E-318 and E-323")
q(M, "D", "Provenance", "Does every size in the scene carry its tag (printed, worked out, modelling choice, placeholder), and does the build refuse an untagged size?", "E-329")
q(M, "D", "Status", "Does every object show how sure it is, in words a reader understands?", "E-324: status on every panel")
q(M, "D", "Placement", "Is every position the drawings do not fix labelled illustrative on screen?", "bearings and heights were Claude's choices (E-324, E-326)")
q(M, "D", "Partner", "Are partner volumes empty, labelled, and never entered by a camera view?", "E-328: the dust lock camera sat inside the habitat box")
q(M, "D", "Scale", "Can a reader tell the size of things (scale cue, person, dimension readout) at every view?", "at site scale the reactors sit kilometres away; E-324 had to move the camera and labels to make the site readable")
q(M, "R", "Checks", "Do automated checks compare every printed size and distance in the scene against its record, with a planted wrong scene rejected?", "E-324, E-326, E-328, E-329")
q(M, "R", "Access", "Can a keyboard and a screen reader reach every object's information?", "R-12: accessibility 6/10; OI-423")

# ---------------- IMAGE: AI concept images ----------------
M = "IMAGE"
q(M, "B", "Purpose", "What is the image for (mood, scale, a specific room), and which drawings must it agree with?", "concept art that contradicts the drawings misleads more than no art")
q(M, "B", "Prompt", "Does the prompt state the drawn facts it must keep (vessel count, diameters, rack rows, the Lookout, regolith cover, crew size)?", "the generator invents whatever the prompt leaves out")
q(M, "D", "Facts", "Which visible features are drawn facts, which are artistic choices, and which contradict a drawing?", "the image needs the same provenance split as the walkthrough")
q(M, "D", "Scale", "Are people, racks, hatches and vessels at believable sizes against each other and against the drawings?", "scale errors are the most common concept-art fault")
q(M, "D", "Inventions", "Does it show equipment, windows, plants or structures the design does not have?", "an invented window becomes an expectation")
q(M, "R", "Label", "Is it labelled concept art, not a photograph, with its revision and the drawings it follows?", "the site already tags CONCEPT ART on every image")
q(M, "R", "Consistency", "Is it replaced or relabelled when the drawings it follows change?", "images outlive the revision they were made for")

for i, x in enumerate(Q, 1): x["id"] = f"DQ-{i:03d}"
PLACEHOLDER_RULE = ["P1 Name the value needed and its unit.", "P2 Say why the drawing needs it (what it decides or sizes).",
    "P3 Give the plausible range and where the range comes from, or say no range is known.", "P4 Say who decides it (a person, a test, a supplier, a partner).",
    "P5 Point to the open item or HOLD that will settle it.", "P6 Say what changes on the drawing when it is settled.",
    "P7 Draw it so it cannot be mistaken for a decided value (the walkthrough's modelling-choice and placeholder tags; a HOLD bubble on a sheet).",
    "P8 Never carry a placeholder into a calculation without carrying its range."]
json.dump(dict(source="DR-103", written_by="Claude [CL]", stages={"B": "before drawing", "D": "while drawing", "R": "at release (after)"}, placeholder_rule=PLACEHOLDER_RULE, questions=Q),
          open("drawing_questions.json", "w"), ensure_ascii=False, indent=1)
import collections
print(len(Q), dict(collections.Counter(x["module"] for x in Q)), dict(collections.Counter(x["stage"] for x in Q)))
