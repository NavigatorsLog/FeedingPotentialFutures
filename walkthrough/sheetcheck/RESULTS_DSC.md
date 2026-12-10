# Deep sheet check: validation on three random sheets (E-357) (QUARANTINE)

AI safety gate not yet passed; human review required (DR-25). Scored against DSC_PROTOCOL.md, frozen before the draw; sheets drawn with seed 4130 (D-204, D-302, D-612); both arms' outputs and the hidden key hashed before judging. Claude's choices marked [CL].

## Plain-language summary
The deep check worked on all three sheets: each time it found at least one real gap the full record, drawings included, does not answer, and nothing it said was made up. So it becomes a standing check on drawing revisions. Against a plain "look for gaps" review by the same kind of reviewer, it did a little better on two sheets and a little worse on one (7 real gaps against 5 overall). That edge is too small to call the method better, so both kinds of review run side by side on the next three revisions before anyone decides. Ten distinct real gaps are now open items OI-483 to OI-492.

## Results (blind judge, arms hidden and shuffled)
| Sheet | Deep check: not covered / partly / covered | Plain review: not covered / partly / covered | Invented |
|---|---|---|---|
| D-204 reactor-to-base power chain | 3 / 5 / 0 | 2 / 6 / 0 | 0 |
| D-302 nutrient dosing and residue transfer | 2 / 6 / 0 | 3 / 5 / 0 | 0 |
| D-612 alarm and trip set points | 2 / 5 / 0 (7 needs) | 0 / 7 / 1 | 0 |

**Decision rule:** the deep check passes on each sheet (at least 1 not covered, no invention), so it **passes all three** and becomes a standing step (maturity gate: three independent looks).
**H-CARD:** the deep check found at least as many as the plain review on 2 of 3 sheets: passes, narrowly (7 against 5). Two gaps were found by both arms.

## The 10 distinct gaps promoted
OI-483 surge arrester rating and insulation withstand for the 3 kV line (both arms); OI-484 pH limit, alarm or trip on an acid overdose or a failed pH sensor (both); OI-485 tests a laid cable and the converter station must pass before energising (deep); OI-486 where each alarm and trip clears and resets, and who may reset (deep); OI-487 whether the sensors' maker accuracy holds at 56.5 kPa and 34% O2 (deep); OI-488 protective equipment, spill response and exposure limits for the nitric acid stock (deep); OI-489 start-up, paralleling and restart sequence of the converter station controller (deep); OI-490 cleaning and spill handling for the residue bins (plain); OI-491 how the 3 kV line is earthed and how a ground fault is detected and cleared (plain); OI-492 handling and storage rules for the acid, ammonium nitrate and salts (plain).

## Notes
- No invention this time, against one in E-356. Writing needs as questions, not statements, is the likely reason [CL].
- 34 of 47 needs were "partly": the record touches nearly everything and answers part. The judge did not count topic-only open items as covering a need.
- What the deep check found that the plain review did not leans toward commissioning, sequencing and conditions of use (energising tests, restart sequence, reset rules, sensor accuracy at the cabin atmosphere). The plain review's own finds lean toward housekeeping and grounding.
- The method's earlier recall test is dropped, as DR-113 states; the claim is narrowed to finding gaps on a sheet without inventing.

## Correction (E-360, 2026-12-09)
The reviewers for this run read drawing copies that had stopped at Rev EG; the drawings were at Rev EQ (17 of 53 sheets reworded). A second blind judge with the Rev EQ drawings re-judged every promoted gap still open: 10 of 33 no longer stand and are struck back to quarantine (OI-467, OI-470, OI-479, OI-481, OI-482, OI-484, OI-486, OI-487, OI-489, OI-492). Only 2 of the 10 involve a changed drawing; the other 8 are a second judge reading the same record differently, so a single blind judge is not enough to promote a gap. The figures above are left as first reported.
