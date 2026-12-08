# E-326 report: Earth twin structures walkthrough

Date 2026-12-08. Second site of the structures walkthrough (DR-102, OI-423), built by Claude [CL] from E-325's reviewed records only, under checks frozen before any code (prereg_E326.md e67bc2cb). AI safety gate not yet passed; human review required (DR-25).

Verdict: PASS (attempt 1).

## Plain-language summary
The structures walkthrough now has a second site: walkthrough/structures.html?site=earth. It shows the Earth twin near Fresno: the commons and three growth rooms at normal air inside their building, and the one true-pressure growth room inside a ringed steel vacuum chamber on two saddles, reached through a crew lock, with the chillers, dry cooler bank, vacuum pump and oxygen cylinders outside. You can stand in the true-pressure room's aisle. The building's size, the chamber's end shape, the generator's rating and the site layout are not decided on the drawings, so they appear only as dashed outlines or markers. The page names the drawings' own open conflict: the chamber is 13.6 m long and the room it must hold is now 13.67 m (HOLD 160).

## Checks
| Check | Result |
|---|---|
| A1 every object has a record and every record an object | PASS (64 objects, 15 records) |
| A2 printed sizes within 0.02 m | PASS: chamber 7.64 inside, 8.00 over rings, 13.6 long, rings 1.0 apart; room circle 7.40; floor 6.94; vessels 7.70, 17.52, 16.52 |
| A3 undecided items not drawn solid (building, chamber ends, generator) | PASS (4 objects, all outlines or markers) |
| A4 status on every panel (27 panels); illustrative placements labelled; no partner objects | PASS |
| A5 decoy scene (chamber 8.64 m inside, object with no record) | rejected both ways |
| A6 regression: Mars page (E-324 A1 to A4, A7) and modules 1 and 2 (E-322) | PASS |
| A7 no console errors, both sites, 1280 and 390 px | PASS |

Disclosed change after the pass: vessel labels shortened to C1, G1 and so on (the full name stays in the panel); all checks rerun and passed. Hashes in FROZEN_HASHES_E326.txt.

## Limits (OI-423)
The arrangement of the normal-air rooms inside the building, the chamber's place beside it and every outside position are illustrative. Tested in headless Chrome only. The Moon site is next.
