# E-245 report: drawing Rev EA, drain-tank vent outlet on D-321 (G216)

AI safety gate not passed; human review required (DR-25). Drawing revision and checks by Claude [CL], 2026-12-03. **Verdict: drawing change made and the standing checks pass, but both controls failed, and one failure is a real gap in the checker.**

## Plain-language summary

D-321 Detail A now shows:
- each drain tank as open (DR-92);
- a vent line to a vent outlet at the room's return-air inlet;
- the rule that the outlet sits at least 1.7 m from where anyone works or walks;
- a note on entering a room after a power loss with a portable oxygen monitor.

What is still unknown is HOLD 161: the outlet's exact place in each room, and whether the room oxygen sensors stay powered when the room loses power. All the drawing checks (D1 to D20 and the frame check) pass.

**The checker failed its own test.** I planted a wrong number (1.9 m instead of 1.7 m) and the checker passed it.
- The checker's number test asks only whether a number matches any of the 3,676 values in its registry after rounding.
- With that many values, every one-decimal number from 0.1 to 9.9 matches something, and so do 355 of the integers from 1 to 999.
- So a wrong small number on any drawing would pass. This has been true since the first checker (E-058).
- Matching each number only against values from its own cited source would have caught the planted 1.9.
- Logged under OI-271 (attack our own checkers), which already asked for exactly this kind of test.

## Frozen

prereg_E245.md, check_e245d.py (E-218's checker, rules unchanged), registry_e245.json (adds 1.667 m from E-243 and the sources E-242, E-243 and DR-92) and frame_check.py, in FROZEN_HASHES_E245.txt.

## Results

| Rule | Result |
|---|---|
| R1 D1 to D20 at zero; frame check | PASS (all 0; 0 outside frame) |
| R2 D-321 carries vent line, outlet VO-DB-Gn-A, 1.7 m clearance, entry rule, HOLD 161 | PASS (checked by eye on the sheet image) |
| C1 only title blocks, D-003 to D-005 and D-321 change | **FAIL as worded**: D-001 and D-450 also changed. D-001 repeats the newest revision rows, so it gains the EA row. D-450 is the hidden review-decoy sheet: its hold moved from 161 to 162 because the new hold took 161. Both are mechanical, but my rule did not list them. D-003 did not change; the new hold sits on D-005. |
| C2 checker must fail a planted 1.9 m | **FAIL**: the checker passed it (see summary). |

## Disclosed changes to the method

- **Build options.** The first EA builds failed rules D15 to D20 on every sheet because I built them differently from Rev DZ. Rev DZ was built with ink layers and with 81 declared label nudges, but no nudge file was kept. I rebuilt the nudge list from the Rev DZ manifests; my first attempt keyed it wrongly and applied 1 of 81, and the second applied all 81. The nudge file is hashed in FROZEN_HASHES_E245.txt with that note.
- **Hazard IDs on drawings.** Drawing text cannot carry hazard IDs like "G216": the checker reads "16" as an unsourced number. Those IDs were removed from the drawing text; the register and catalog keep them.
- **Wrong rule letter.** The preregistration named the number test as D8; it is D10.

## Lessons

- A number check that matches against a large pool proves almost nothing for small numbers; tie each number to its own source.
- A control must list every change the build makes, including rolling lists and decoy sheets.
- Keep the build inputs (nudge files, flags) with each revision, so the next one can be built the same way.

## Limits

- The checker cannot confirm the 1.7 m value; the eye check and the source (E-243) do.
- The outlet position is schematic: Detail A is a flow diagram, not a room layout.
- No person has reviewed the sheet.
