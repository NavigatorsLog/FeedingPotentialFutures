# Workforce Walkthrough v4: build and qualify stage, and the drawing re-check (E-356) (QUARANTINE)

AI safety gate not yet passed; human review required (DR-25). Scored against PROTOCOL_v4.md (hash 23b4cb7d) and its erratum (14 roles, not 15), frozen before screening; 30-item test list sealed (e592238f) before any walk. Claude's choices marked [CL].

## Plain-language summary
This round failed on every bar. Fourteen deep walks through buying, building, inspecting and qualifying the hardware found only 5 gaps the record does not already answer, against a bar of 14. Of 30 known gaps drawn fairly, the walks found none outright and 11 to 14 in part (about 21%, bar 50%). One of my needs carried an assumption the record does not make (that the vessel wall comes from a weld-efficiency calculation), so an invented detail got through. Separately, re-checking all 40 earlier "confirmed" gaps with the drawings, which the reviewers had not been given, showed 17 were already answered in part or in full; 12 of those had been made open items and are now struck back to quarantine. What held up: going deep makes the walks find engineering gaps rather than paperwork ones. What did not: the record is denser than the walks assumed, and the walks rarely land on the specific gaps the record already lists. The method pauses a fourth time.

## Numbers (stage 2 and 4, 14 walks)
| Measure | Result | Bar | Pass? |
|---|---|---|---|
| Needs | 24 (16 engineering by the blind labeller) | | |
| Confirmed new gaps (gate with drawings) | 5, or 0.36 per walk | at least 1 per walk | **no** |
| Partly / covered | 16 / 3 | | |
| Invention surviving review | 1 (WW-N-0115: the wall is set by flown-module practice and regolith load, not a code calculation with a joint efficiency); accepted | none | **no** |
| Recall, mean of two matchers, partials at half | 20.8% (matcher A 18.3%, B 23.3%; agreement 83%) | at least 50% | **no** |

## The drawing re-check of 40 earlier confirmed gaps (B5)
Covered 1, partly 16, not covered 23. Promoted items now found covered or partly answered are struck, not deleted: OI-448, 449, 462, 463, 464, 466, 468, 469, 472, 474, 477, 478. Of the 8 deep phase 3 gaps Christopher approved for promotion (DR-112), 3 still stand and become OI-480 to OI-482 (vacuum pump motor ratings and starting currents; nutrient loop design flows and head losses; the TP-12 bench loop's flow and pressure drop at the filter); the other 5 are partly answered (four by base-only data) and stay in quarantine.
Effect on earlier results: E-353 to E-355 counted gaps against a record without its drawings, so their confirmed-gap counts were too high. Corrected: shallow walks 20 of 32 still stand; phase 3 deep walks 3 of 8.

## Did depth find engineering gaps? (H-ENG, reported)
| Confirmed gaps, after the drawing re-check | Engineering |
|---|---|
| Shallow walks (E-353, E-354) | 0 of 20 |
| Phase 3 deep walks (E-355) | 3 of 3 |
| Build-stage deep walks (E-356) | 3 of 5 |
Passes again. Christopher's idea, that roles must go deep enough to meet engineering gaps, holds every time it has been measured.

## Recall across all four runs
0% (8 items), 10% (10), 40% (10, partials at half), 21% (30, two matchers). Never near the 50% bar, and not rising with depth or breadth. B7: every missed item in this stage belongs to a system that roster v2 gives an owner, so the breadth explanation from E-355 does not hold here; the likelier limit is scale (24 needs against 30 items) and the screener's broad pool (cost, docking hatches and Mars reserve basis counted as met while building hardware).

## Disclosed
The invented detail came from Claude's trade assumption written into a need's wording. The capability cards' trade practice [CL] is the likely source of such leaks.

## Correction (E-360, 2026-12-09)
The reviewers for this run read drawing copies that had stopped at Rev EG; the drawings were at Rev EQ (17 of 53 sheets reworded). A second blind judge with the Rev EQ drawings re-judged every promoted gap still open: 10 of 33 no longer stand and are struck back to quarantine (OI-467, OI-470, OI-479, OI-481, OI-482, OI-484, OI-486, OI-487, OI-489, OI-492). Only 2 of the 10 involve a changed drawing; the other 8 are a second judge reading the same record differently, so a single blind judge is not enough to promote a gap. The figures above are left as first reported.
