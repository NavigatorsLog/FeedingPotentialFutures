# E-331: Earth chamber length for the longer growth room (HOLD 160), Rev EH

Date 2026-12-08. Desk calculation and drawing revision by Claude [CL]. Decided by Christopher Blake Head (DR-104): "proceed with your recommendation but make sure it's done correctly". AI safety gate not yet passed; human review required (DR-25). Preregistration prereg_E331.md (fd731e38); run script, consistency check and E-138's frozen files hashed before running (FROZEN_HASHES_E331.txt).

**Verdict: PASS.** The chamber is now 13.7 m long, HOLD 160 is resolved, and drawings Rev EH are issued.

## Plain-language summary
The Earth twin tests one real growth room inside a steel vacuum chamber. The chamber was 13.6 m long, sized to hold a 13.54 m room. When the crop plan grew (DR-88), each room became 13.67 m, so the chamber was 7 cm too short. Using the same rule that sized the chamber the first time (room length rounded up to the next 0.1 m, provided the ground under its two saddles can carry it), the chamber becomes 13.7 m. It weighs 0.24 t more, and the ground load goes from 59.8 to 60.0 kPa, well under the 72 kPa limit. The drawings, the Earth page and the 3D walkthrough now all say 13.7 m.

Doing it correctly turned up one real problem in how the drawings are built. A clean rebuild failed 159 label checks on sheets nobody had touched, because a file of small label shifts used for the last revision had not been kept. It was rebuilt from the published sheets and shown to reproduce them exactly before being used.

## Results
| Rule | Result |
|---|---|
| C1 control: E-138's published result reproduced | PASS: 73.11 t, 59.8 kPa, 481 kN, 745 m3, all exact |
| R1 length by E-138's rule, adopt if bearing <= 72 kPa | PASS: 13.7 m; 73.35 t with interior (+0.24 t), 60.0 kPa, 482 kN seismic, 751 m3; ADOPT |
| R2 no current 13.6 m chamber anywhere | PASS on hand classification (below): the sheet records are clean (check exit 0); the decoy (a planted "13.6 m cylinder" on D-407) was flagged |
| R3 Rev EH passes the drawing checker; HOLD 160 resolved | PASS: checks D1 to D20 clean, frame check clean; D-005 lists HOLD 160 as resolved; 161 holds, 67 resolved, 94 open |
| R4 Earth walkthrough checks at the new length | PASS: E-326 acceptance (copy with the expected length 13.6 changed to 13.7 and the record file changed, nothing else) passes in the browser, with traceability, sizes, status on 27 panels, no partner objects, no console errors, and Mars and modules 1 and 2 still working; the same check rejects the old 13.6 m scene; E-329 provenance rules G1 to G6 pass on all three sites |

What changed in the drawings (every sheet compared with Rev EG): D-001 and D-006 (revision line EH), D-005 (HOLD 160 resolved), D-402 (chamber length 13.7, source E-331), D-407 (dimension, basis table, note, hold removed). Every other sheet changed only its revision letter and date.

## R2: the 14 remaining flags, each classed by hand
The frozen check flags every "13.6 m chamber" outside the revision history; it cannot tell a history record from a current statement. All 14 left after the update are history, kept as written: E-138's result and report; E-218's report (HOLD 160 opened); E-326's report and catalog row (the conflict as it stood then); the R-06 review register (R06-08); DR-104's description of the option not chosen; E-331's own rule text; the drawing question bank's example of this very defect (DQ-042, part of E-330's frozen instrument); and the struck superseded fields kept in the walkthrough records T03 and T04.

## Finding: a build input was not kept
Rebuilding the drawings with today's inputs failed 43 + 46 + 70 label-placement checks (D16, D18, D20) on unchanged sheets. Unchanged Rev EG rebuilt the same way failed the same checks in exactly the same places, so the cause was the build, not this change. Same plotting library (3.11.2), same fonts. The cause: Rev EG was built with 81 label nudges (M2T_NUDGES), and that file was not kept, the same gap blind review P102 found for Rev EA. The nudges were rebuilt from the published Rev EG sheet records (nudges_from_EG.py). Control: Rev EG rebuilt with them reproduces every published sheet record exactly (0 differing fields). Rev EH was built with them. The build inputs are now recorded (build_inputs_RevEH.json), and the site publishing step is a kept script (publish_revision.py; control: it reproduces all 159 published Rev EG sheet files byte for byte).

## Limits
- E-138's rounding rule leaves the room 0.03 m of the cylinder to spare (0.06 m before). How the room fits the heads, and the final length, are for the pressure-vessel code design (OI-203, HOLD 115).
- Only E-138's chamber result depends on length. The Earth cooling (D-409) still uses E-138's room heat; the bigger crop plan's effect on it is not part of HOLD 160 and is not checked here.
- The 3D liner and floor lengths follow the chamber (my drawn-inside choices, tagged [CL]); racks moved 0.05 m with the chamber's centre.
- Desk calculation; maturity 1.

## Files
prereg_E331.md, e331_run.py, results_E331.json, e331_consistency.py, decoy/ and d1.json, r2_sheets.json, r2_after.json, checker/ (registry with the E-331 values), chk_revEH.json, nudges_from_EG.py, nudges_from_EG.json, build_inputs_RevEH.json, publish_revision.py, structures_earth_EH.json, build_earth_eh.py, accept_E326_eh.py and results, accept_E329_result.json, FROZEN_HASHES_E331.txt. Generator: E071/draw_eh.py, d407_409_section_eh.py.
