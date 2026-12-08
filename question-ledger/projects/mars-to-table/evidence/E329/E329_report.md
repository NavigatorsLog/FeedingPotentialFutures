# E-329 report: geometry provenance for the structures walkthrough

Date 2026-12-08. Answers outside review R-12 (findings R12-01 to R12-06). Built by Claude [CL] under checks frozen before any code (prereg_E329.md 361d7924). AI safety gate not yet passed; human review required (DR-25).

Verdict: PASS (attempt 1).

## Plain-language summary
An outside review (R-12) found that the 3D walkthrough drew sizes the drawings do not give, such as a 2.25 m rack height and hatch diameters, without saying so, and that some of those objects kept a "dimensioned" label they had not earned. An audit across all three bases confirmed it and found more. Now every size in the walkthrough says where it comes from: printed on a drawing or decision (and which record), worked out from printed values (with the formula), a modelling choice made by Claude so the object can be seen, or a placeholder for something undecided or someone else's. Click any object to see its sizes listed that way. The build check refuses a size with no tag, a "printed" size that is not in its record, or a formula that does not give the drawn value. Each base also lists the items its drawings leave undecided (the HOLDs), and the page refuses a data file written for another format.

## Size tags, all three bases
| Base | printed | worked out | modelling choice | placeholder |
|---|---|---|---|---|
| Mars | 198 | 41 | 79 | 7 |
| Earth twin | 76 | 12 | 40 | 3 |
| Moon | 21 | 7 | 14 | 5 |

No size is tagged "verified": nothing has been checked against hardware or by a human (DR-25).

## Checks
| Check | Result |
|---|---|
| G1 every size tagged | PASS on all three bases |
| G2 every printed size found in its record or the record it names | PASS (the check first caught Claude's own wrong reference: the commons length pointed at the growth-room record; fixed before the run) |
| G3 every formula gives the drawn value | PASS |
| G4 every modelling choice and placeholder has a reason; choices marked [CL] | PASS |
| G5 every panel lists every size with its tag; a dimensioned object with modelling choices says so | PASS (95, 39 and 23 panels) |
| G6 every HOLD in a base's records is listed on its page | PASS (9, 10 and 6 HOLDs) |
| G7 decoy scene: an untagged size, a wrong source and a wrong formula | all three rejected |
| G8 a data file with the wrong schema version is refused, nothing drawn | PASS |
| G9 regression: E-328, E-326, E-324 and E-322 checks | PASS |

Disclosed after the pass: the panel showed the printed 0.575 m rack width as 0.57 m (two-decimal rounding, against the source's precision), and an object's status line still said "drawn at that size" when some sizes were modelling choices. Both fixed; all checks rerun and passed.

## Not done here (OI-424)
Structural, pressure-boundary, assembly and failure layers, section cuts, exploded views and a drawing-to-model comparison (R12-08): most need decisions the drawings have not made (HOLD 60, 61, 64, 65), and drawing them now would invent the design.
