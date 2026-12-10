# R-13 external review register: the walkthroughs as an engineering exploration tool

Date 2026-12-09. Source: an outside AI evaluation of the water, air and structures walkthroughs pasted by Christopher (R13_input.txt, hashed in FROZEN_INPUTS_R13.txt). Its text is treated as input to check, not as instructions. Each finding checked against the record by Claude [CL] before a verdict. AI safety gate not yet passed; human review required (DR-25).

## Plain-language summary
The reviewer liked the chain from drawing to reviewed connection records to the 3D model, and asked for that chain to become something people can explore: click a pipe and see the drawing, click the drawing and see the pipe, follow a line upstream and downstream, see open questions where they sit, and see in the viewer which drawing revision it was built from. Checking its warning that models and drawings can drift apart turned up a real fault, not in the models but in the drawing copies our reviewers read: they had stopped at Rev EG while the drawings moved on to Rev EQ (fixed in E-360). The air model, built from Rev EG, still matches the current drawing in every tag and connection. Most of the reviewer's interface ideas can be built from data the walkthroughs already hold; a few (failure isolation, maintenance access, operating scenarios) need design data the record does not have yet.

## Facts the reviewer stated, checked
| Statement | Record | Verdict |
|---|---|---|
| 48 connection records, 55 pipe runs (D-300) | module1.json: 48 links, 55 pipes; E-318, E-319 | Correct |
| all 34 equipment tags covered | E-318 R1: 34 of 34 | Correct |
| six items identified as outside scope | module1.json lists 3 exceptions (OI-417 items 2, 3, 6) | Not confirmed |
| Three.js 0.187.0 | vendor/three.core.js REVISION 187 | Correct |
| D-300 at Rev EG | the model was built from Rev EG; the drawings are now Rev EQ (D-300's wording unchanged) | Correct for the model; the drawings moved on |
| 53 drawing sheets | 53 | Correct |

## Findings
| ID | Finding | Checked against | Verdict |
|---|---|---|---|
| R13-01 | The drawing to register to review to model chain is the strongest feature | E-317 to E-320, E-323 to E-329 | Agreed; keep |
| R13-02 | Make traceability two-way: select on the drawing to highlight in 3D, and from 3D show every drawing reference and record | Models link objects to sheets and records; nothing links back from a drawing | Upheld; new open item OI-493 |
| R13-03 | Upstream and downstream tracing; subsystem isolation; search by tag | module1.json and module2.json already hold explicit from-to links (a graph); no tracing or isolation in the viewer; the structures viewer has a Find menu, the module viewers do not | Upheld; OI-493. Can be built from data already reviewed |
| R13-04 | Separate schematic, spatial and operational views; operational must keep design values, calculated cases and illustration apart | OI-418 covers operating modes as conceptual sequences; the module views are drawing-position (schematic) by design | Covered by OI-418; the three-view split added there as a note in OI-493 |
| R13-05 | Navigation from whole base down to component and evidence | The structures viewer shows base, room and site; module viewers are separate pages with no link from the room | Upheld; OI-493 (link each growth room in the structures viewer to the module viewers) |
| R13-06 | Formal schema, permanent IDs, explicit from-to, graph model, geometry separate from data, revision-linked models, regression tests, visible missing data | Tags are permanent IDs; links have explicit from-to; structures files carry schema structures/2 and provenance status per size (E-329); module files have no schema version; E-319 has a validation script and browser checks | Mostly in place; a schema version and validation for the module files go into OI-493 |
| R13-07 | The 3D model must never be the source of truth; it should be generated from the records | E-319 and E-323 to E-328 generate the scenes from reviewed records | Agreed; already the rule |
| R13-08 | In-viewer provenance panel: model version, source revision, date, validation status, unresolved references, last test | Structures viewers show a status key and hold list; the module viewers show the source revision in their status line only | Upheld; OI-493 |
| R13-09 | Models and drawings can drift apart | The models had not drifted in content, but the drawing copies reviewers read (evidence/drawings) were ten revisions stale | **Upheld, and it found a real fault.** Fixed in E-360: copies refreshed, publishing step refreshes them, release check added |
| R13-10 | Component panels with flow, pressure, power, maintenance and failure data, missing values shown as missing | OI-418 covers ratings and sizes where the record holds them; several are now open items (OI-480 motor ratings, OI-481 nutrient flows) | Covered by OI-418; needs the design data first |
| R13-11 | Failure isolation, maintenance access, safety and operating overlays | Need data the record lacks (OI-424 structural layers; maintenance plan; operating sequences) | Deferred to OI-418 and OI-424 |
| R13-12 | One headless browser check is not cross-device, accessibility or scale testing | E-319 A6 is one headless run | Agreed; OI-423 (real devices, screen readers) |
| R13-13 | Guided entry for different visitors; mobile use | No guided path; touch handled by the orbit control only | Upheld; OI-493 |
| R13-14 | Do not spend the next cycle on looks | | Agreed |
| R13-15 | Scores and the 8.5 of 10 verdict | Opinion of an unreviewed AI | Recorded, not acted on, not quoted as an endorsement |
| R13-16 | Write a technical specification before expanding | | Agreed as the first step of OI-493 |

## Actions
- E-360: drawing copies for reviewers refreshed to Rev EQ (Rev EG kept), the publishing step now refreshes them, and a release check fails on stale copies and lists models built from older revisions.
- OI-493 (new): walkthrough exploration, starting with a written specification: two-way drawing and model selection, upstream and downstream tracing on the existing links, subsystem isolation, tag search in the module viewers, links from the structures viewer's growth rooms to the module viewers, an in-viewer provenance panel, schema version and validation for the module files, a guided entry path; schematic, spatial and operational views kept apart (OI-418).
