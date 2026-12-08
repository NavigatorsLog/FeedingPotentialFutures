# Drawing question bank (DQ)

AI safety gate not yet passed; human review required (DR-25).

Decided by Christopher Blake Head on 2026-12-08 (DR-103): one long list of questions that every drawing must answer before, while and after it is drawn: schematics, P&IDs, plans, site plans, one-lines, 3D walkthroughs and AI concept images alike. The questions were written by Claude [CL]; every reference in them was checked against its record before use (eleven were corrected).

**Status.** Tested twice at screen maturity: on paper (E-330, WIN: it would have caught 18 of 20 drawing defects from earlier outside reviews, a generic checklist 1) and in use (E-332, useful in use: used on D-400, the Mars walkthrough and concept image EA-03, it turned up five real problems no record held).

## Plain-language summary

There are 93 questions. 50 apply to every drawing; the rest apply only to one kind (P&ID sheets, plans, one-lines, site plans, 3D scenes, concept images). Each says when to ask it: before drawing, while drawing, or at release. Each also says why it is there, usually a mistake this project has already made. Answering them is also how missing values come to light: every value a drawing needs either comes from a record or becomes a placeholder that says exactly what is needed and what will settle it.

## The placeholder rule

A placeholder is allowed only when it carries all of these, so that even a guess is useful:

- P1 Name the value needed and its unit.
- P2 Say why the drawing needs it (what it decides or sizes).
- P3 Give the plausible range and where the range comes from, or say no range is known.
- P4 Say who decides it (a person, a test, a supplier, a partner).
- P5 Point to the open item or HOLD that will settle it.
- P6 Say what changes on the drawing when it is settled.
- P7 Draw it so it cannot be mistaken for a decided value (the walkthrough's modelling-choice and placeholder tags; a HOLD bubble on a sheet).
- P8 Never carry a placeholder into a calculation without carrying its range.

## Every drawing, diagram, scene or image (50)

| ID | When | Topic | Question | Why it is here |
|---|---|---|---|---|
| DQ-001 | Before drawing | Purpose | What question is this drawing for, and who will use it to decide or build what? | a drawing without a stated use collects detail nobody needs and misses detail somebody does |
| DQ-002 | Before drawing | Purpose | What kind of drawing is it (P&ID, plan, section, one-line, site plan, 3D scene, concept image), and is that the right kind for the question? | each kind can carry some facts and not others |
| DQ-003 | Before drawing | Scope | What is inside the drawing's boundary, what is outside, and where does it hand over to another drawing or another party? | unstated boundaries are where interfaces get lost |
| DQ-004 | Before drawing | Scope | Which base or bases (Moon, Mars, Earth twin) does it apply to, and what differs between them? | one drawing shared by three bases hides the differences |
| DQ-005 | Before drawing | Sources | Which records does it draw from (sheets, experiments, decisions, data values, sources), at which revision? | every value needs a home before it is drawn |
| DQ-006 | Before drawing | Sources | Which values does it need that no record holds yet? | this is the list of placeholders before they are drawn |
| DQ-007 | Before drawing | Sources | Does any source disagree with another source on a value this drawing will show? | conflicts found before drawing are cheap; after, they are buried |
| DQ-008 | Before drawing | Audience | Who must be able to read it: an engineer, a reviewer, a crew member, the public? What do they already know? | sets the symbols, the notes and the plain-language summary |
| DQ-009 | Before drawing | Safety | Which safety functions, hazards or occupancy holds does it touch? | safety content needs the strictest sourcing |
| DQ-010 | While drawing | Identity | Does it carry a unique number, a title, a revision, a date and a status (concept, for review, approved)? | a drawing that cannot be named cannot be checked or superseded |
| DQ-011 | While drawing | Identity | Does it say who drew it, who checked it, and who approved it, and is any of those an AI? | DR-25: no AI review counts as human review |
| DQ-012 | While drawing | Units | Are the units stated once for the whole drawing, and is every number in them? | mixed units are a classic, silent error |
| DQ-013 | While drawing | Scale | Is it to scale, partly to scale, or not to scale, and is that stated where a reader will see it? | a not-to-scale drawing read as scaled gives wrong distances |
| DQ-014 | While drawing | Orientation | Is orientation given (north, up, flow direction, viewing direction) wherever it matters? | the same layout read mirrored is a different layout |
| DQ-015 | While drawing | Values | For every number shown: is it printed from a record, worked out (with the formula), a modelling choice, or a placeholder, and does the drawing say which? | the provenance rule (E-329): no unknown dimension may look like a specification |
| DQ-016 | While drawing | Values | Is each number shown at the precision of its source, no more and no less? | 0.575 shown as 0.57 misstates the source; 7.7 shown as 7.700 overstates it |
| DQ-017 | While drawing | Values | Is any value shown twice on this drawing or on another, and do the two agree? | duplicated values drift apart between revisions |
| DQ-018 | While drawing | Values | Does every value that will be built to have a tolerance or a stated range? | a single number with no range is a guess presented as a target |
| DQ-019 | While drawing | Values | Are design values marked as design, never as measured? | no hardware has been built (FACT-03) and no Earth-twin test has run (FACT-01) |
| DQ-020 | While drawing | Placeholders | For every placeholder: what value is needed, why, its plausible range, who decides it, and which open item or HOLD settles it? | the placeholder rule: a placeholder must point at the decision it waits for |
| DQ-021 | While drawing | Placeholders | Is every undecided item shown as a HOLD with its number, and does the HOLD appear in the register? | a HOLD that is drawn but not registered will never be closed |
| DQ-022 | While drawing | Identity of parts | Does every part, line, room and instrument carry a tag that is unique across the whole package? | two parts with one tag, or one part with two, breaks every cross-reference |
| DQ-023 | While drawing | Identity of parts | Does every tag follow the tag rules on D-002, and is every prefix in the glossary? | readers decode tags from the rules |
| DQ-024 | While drawing | Interfaces | Where a line, wire, duct or route leaves the sheet, does it say where it goes (sheet and point), and does the other sheet say where it came from? | OI-417 item 6: a line that left one box on one sheet and another box on the next |
| DQ-025 | While drawing | Interfaces | Where it meets work by others (habitat, lander, partner), is the interface stated with its values and its owner? | by-others boundaries need an interface control sheet (OI-278) |
| DQ-026 | While drawing | Materials | Is the material of every part that carries load, pressure, heat or food contact stated or held? | material decides strength, compatibility and food safety |
| DQ-027 | While drawing | Environment | Are the conditions it must survive stated: pressure, temperature range, gravity, dust, radiation, humidity? | conditions drive every sizing; unstated ones are assumed Earth-normal |
| DQ-028 | While drawing | Environment | Is thermal expansion or contraction over that temperature range considered where parts are long or joined? | OI-425: thermal loads have no record yet |
| DQ-029 | While drawing | Loads | Are the loads stated (weight, pressure, impact, vibration, cycles) and where they go (load path)? | a part drawn without its load path cannot be sized (HOLD 60) |
| DQ-030 | While drawing | Operation | Which operating modes does it cover (normal, startup, shutdown, maintenance, emergency, storm, power loss), and is each mode's state shown or referenced? | most accidents happen outside normal mode |
| DQ-031 | While drawing | People | Can a person reach, see, operate, maintain and leave every part they must, at the gravity of the base? | access and egress problems are drawn in, not added later |
| DQ-032 | While drawing | People | Are clearances, hatch sizes and routes for people, carts and trays shown or held? | the Moon dust lock's structure, hatch sizes and cart fit are still open (HOLD 113, 114; D-406) |
| DQ-033 | While drawing | Safety | Is every safety device on it (relief, trip, interlock, detector, isolation) shown with its set point or held? | a safety device without a set point does nothing on paper |
| DQ-034 | While drawing | Safety | Does it show what happens when a part fails, or point to where that is worked? | failure behaviour is part of the design, not an appendix |
| DQ-035 | While drawing | Redundancy | Where a function needs redundancy, are both trains shown, and are they physically separated? | redundant parts in one place fail together |
| DQ-036 | While drawing | Notes | Does every note say something the drawing cannot show, and is every note still true? | stale notes outlive the geometry they describe |
| DQ-037 | While drawing | Notes | Is there a plain-language summary of what the drawing shows and what is still open? | the project's writing standard; reviewers outside the field read it first |
| DQ-038 | At release (after) | Checks | Has every value been checked against its source by someone or something other than its author, and is that recorded? | self-checking finds what you expect, not what is there |
| DQ-039 | At release (after) | Checks | Has every tag, line and HOLD on it been checked for coverage (in a record or stated out of scope) before review? | E-323's lesson: coverage after review is too late |
| DQ-040 | At release (after) | Consistency | Does it agree with every other drawing, page, scene and image that shows the same thing? | R-11 found the walkthrough calling module 2 module 1 |
| DQ-041 | At release (after) | Consistency | Do the sheet and its own tables agree (a drawn size against a scheduled size, a drawn length against a stated length)? | HOLD 160: the chamber drawn 13.6 m while the room it holds is 13.67 m |
| DQ-042 | At release (after) | Consistency | Does the same item have the same name and meaning wherever it appears (drawings page, safety page, ledger)? | HOLD 60 meant one thing on the drawings page and another on the safety page (OI-417) |
| DQ-043 | At release (after) | Revision | Is every change since the last revision listed, with the reason and the decision or experiment behind it? | an unexplained change cannot be reviewed |
| DQ-044 | At release (after) | Revision | Are superseded values struck through or listed, not silently replaced? | history is evidence |
| DQ-045 | At release (after) | Revision | Does the release record name this revision, and do all pages that show it name the same one? | CQ-01: pages naming different revisions |
| DQ-046 | At release (after) | Review | Has it had the review its use needs (AI, human, specialist, code authority), and is the status line honest about which? | DR-25: AI safety gate not yet passed; human review required |
| DQ-047 | At release (after) | Review | Were planted errors (decoys) used to show the review could catch a wrong value? | a review that cannot fail tells you nothing |
| DQ-048 | At release (after) | Open items | Is every open question found while drawing recorded as an open item or HOLD, not left in a note? | questions that live only in notes are lost at the next revision |
| DQ-049 | At release (after) | Publication | Is it published where people look (drawings page, package PDF, repository) and linked from every page that relies on it? | a drawing nobody can find does not inform decisions |
| DQ-050 | At release (after) | Accessibility | Can someone who cannot see the picture get its content (text table, tag list, alt text)? | R-11 (R11-06): no full text listing of connections |

## Piping and instrument diagrams (P&ID sheets) (12)

| ID | When | Topic | Question | Why it is here |
|---|---|---|---|---|
| DQ-051 | While drawing | Lines | Does every line carry a line number, a fluid class and a flow direction, with continuity through every off-sheet connector? | P&ID checklists check line continuity through off-page connectors |
| DQ-052 | While drawing | Lines | Is every pipe or duct size, pressure class and material stated or held? | OI-418: sizes and materials not yet on the walkthrough parts |
| DQ-053 | While drawing | Lines | Does every short connection (a tank to its pump, a branch to its header) carry its own line id? | OI-417 item 3: suction pipes with no line id |
| DQ-054 | While drawing | Equipment | Does every piece of equipment carry a tag, a duty (flow, head, capacity) and its rating or a HOLD? | equipment numbers and specs should agree with the equipment list |
| DQ-055 | While drawing | Instruments | Does every instrument carry an ISA-style tag and a loop number, and does its location (field, panel, room air) show? | ANSI/ISA-5.1 tags tell the measured variable and function |
| DQ-056 | While drawing | Instruments | Is every alarm and trip set point given, with its basis and the action it causes? | set points belong with the instrument and the safety table (D-612) |
| DQ-057 | While drawing | Instruments | Is every sensor drawn inside the space it measures? | OI-417 item 4: room sensors drawn outside the room |
| DQ-058 | While drawing | Valves | Is every valve's normal position, fail position and operator (hand, automatic) shown? | Q-2488: an automatic shutoff (LCV-Gn-205) was first taken for a manual control, until blind review corrected it |
| DQ-059 | While drawing | Safety | Does every space or vessel that can be overpressured have relief, and does the relief discharge somewhere safe? | relief without a safe discharge moves the hazard |
| DQ-060 | While drawing | Drains and vents | Are high-point vents, low-point drains and freeze protection shown where the line can trap gas, liquid or ice? | E-196: drain-down with no power |
| DQ-061 | While drawing | Labels | Does every label name the line it sits on, and is no label carrying a different line's number? | OI-417 items 2 and 5: labels naming the wrong lines |
| DQ-062 | At release (after) | Consistency | Do the P&ID, the line list, the equipment list, the set-point table and the control description agree? | P&ID checklists cross-check the instrument index, control philosophy and line list |

## Plans, sections, arrangements and details (8)

| ID | When | Topic | Question | Why it is here |
|---|---|---|---|---|
| DQ-063 | While drawing | Views | Are there enough views and sections to fix every part's position in three dimensions? | a plan alone cannot place anything vertically |
| DQ-064 | While drawing | Dimensions | Is every part placed by a dimension from a stated datum, not only by its drawn position? | drawn positions on a not-to-scale sheet are not dimensions |
| DQ-065 | While drawing | Dimensions | Is every dimension needed to build it present once, and no dimension duplicated? | checklists ask whether any dimension is duplicated |
| DQ-066 | While drawing | Structure | Are ring frames, floor beams, supports, anchors and foundations shown or held, with the loads they carry? | HOLD 60: rack anchoring, ring frames and floor structure |
| DQ-067 | While drawing | Pressure boundary | Is the pressure boundary shown, with every penetration, hatch, seal and relief on it? | R-12: pressure boundary layer; HOLD 61 and HOLD 65 |
| DQ-068 | While drawing | Clearances | Are walkways, work areas, hatch openings and maintenance envelopes shown with their sizes? | people need room to work and leave |
| DQ-069 | While drawing | Fit | Does everything drawn inside fit (racks inside the liner, tanks under the floor, chamber around the room)? | HOLD 160: room longer than its chamber |
| DQ-070 | While drawing | Shipping | Does it fit the vehicle or path it travels in, and are the sections it is split into shown? | each growth vessel and the commons fly as two bolted halves (DR-39, E-198) |

## Electrical one-lines (4)

| ID | When | Topic | Question | Why it is here |
|---|---|---|---|---|
| DQ-071 | While drawing | Ratings | Does every source, bus, feeder, breaker, converter and load carry its rating, or a HOLD? | unrated parts cannot be coordinated |
| DQ-072 | While drawing | Protection | Is fault current, protection and coordination shown or referenced for every bus? | D-207 carries fault currents and relays |
| DQ-073 | While drawing | Modes | Is the load-shed order and the restore order shown for each loss case? | Q-2452: return-to-normal criteria are not defined; the only restore order is for power |
| DQ-074 | At release (after) | Consistency | Do the one-line, the feeder schedule, the panel locations and the load list agree? | the D-205 feeder schedule and E-213 give different design loads, not yet reconciled (OI-263) |

## Site plans (4)

| ID | When | Topic | Question | Why it is here |
|---|---|---|---|---|
| DQ-075 | While drawing | Distances | Is every stand-off given as a number with its basis (blast, ejecta, radiation, setback)? | D-401 gives distances (reactors 3.06 km, landing pad 2 km) but the reasons live elsewhere |
| DQ-076 | While drawing | Directions | Are bearings and relative positions given, or is the sheet clearly marked as distances only? | the walkthrough's bearings are illustrative because no sheet gives them (E-324, E-328) |
| DQ-077 | While drawing | Ground | Are terrain, ground conditions, cover and excavation stated or held? | the R-12 reviewer noted the Mars record does not establish regolith cover thickness |
| DQ-078 | While drawing | Partner | Is everything by others shown as by others, with no design invented for it? | DR-102: partner spaces stay empty |

## 3D walkthrough scenes (8)

| ID | When | Topic | Question | Why it is here |
|---|---|---|---|---|
| DQ-079 | Before drawing | Records | Does every object to be drawn come from a reviewed record, and is coverage checked before review? | E-318 and E-323 |
| DQ-080 | While drawing | Provenance | Does every size in the scene carry its tag (printed, worked out, modelling choice, placeholder), and does the build refuse an untagged size? | E-329 |
| DQ-081 | While drawing | Status | Does every object show how sure it is, in words a reader understands? | E-324: status on every panel |
| DQ-082 | While drawing | Placement | Is every position the drawings do not fix labelled illustrative on screen? | bearings and heights were Claude's choices (E-324, E-326) |
| DQ-083 | While drawing | Partner | Are partner volumes empty, labelled, and never entered by a camera view? | E-328: the dust lock camera sat inside the habitat box |
| DQ-084 | While drawing | Scale | Can a reader tell the size of things (scale cue, person, dimension readout) at every view? | at site scale the reactors sit kilometres away; E-324 had to move the camera and labels to make the site readable |
| DQ-085 | At release (after) | Checks | Do automated checks compare every printed size and distance in the scene against its record, with a planted wrong scene rejected? | E-324, E-326, E-328, E-329 |
| DQ-086 | At release (after) | Access | Can a keyboard and a screen reader reach every object's information? | R-12: accessibility 6/10; OI-423 |

## AI concept images (7)

| ID | When | Topic | Question | Why it is here |
|---|---|---|---|---|
| DQ-087 | Before drawing | Purpose | What is the image for (mood, scale, a specific room), and which drawings must it agree with? | concept art that contradicts the drawings misleads more than no art |
| DQ-088 | Before drawing | Prompt | Does the prompt state the drawn facts it must keep (vessel count, diameters, rack rows, the Lookout, regolith cover, crew size)? | the generator invents whatever the prompt leaves out |
| DQ-089 | While drawing | Facts | Which visible features are drawn facts, which are artistic choices, and which contradict a drawing? | the image needs the same provenance split as the walkthrough |
| DQ-090 | While drawing | Scale | Are people, racks, hatches and vessels at believable sizes against each other and against the drawings? | scale errors are the most common concept-art fault |
| DQ-091 | While drawing | Inventions | Does it show equipment, windows, plants or structures the design does not have? | an invented window becomes an expectation |
| DQ-092 | At release (after) | Label | Is it labelled concept art, not a photograph, with its revision and the drawings it follows? | the site already tags CONCEPT ART on every image |
| DQ-093 | At release (after) | Consistency | Is it replaced or relabelled when the drawings it follows change? | images outlive the revision they were made for |
