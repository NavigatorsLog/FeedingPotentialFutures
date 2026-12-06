# E-303 report: revision history continued on D-006 (OI-340) and the low-oxygen trip basis (OI-339), Rev EE

AI safety gate not yet passed; human review required (DR-25). Written by Claude [CL], 2026-12-05. Preregistration hashed before the set-point run and the build (prereg_E303.md 6ae00dd1; e303_setpoints.py ac008d8a). eval_e303.py was written and hashed after the build but before its output was read.

**Verdict: PASS, with one disclosed deviation.**
- The revision-order check (A1) failed as frozen because of two text-extraction artifacts: the layout text merged the BO and BP rows, and the "fl" ligature in "floor" hid the EC row.
- A disclosed post-hoc check by word position finds all 132 revisions exactly once.
- Every other rule passed. Rev EE is issued, now 53 sheets.

## Plain-language summary

- **The revision history had run out of room.** I added a continuation sheet, D-006, in the same format, as E-118 did when D-001 filled up. Every revision is still listed, none removed, nothing shrunk below the 6 pt minimum. D-004 keeps the first 131 (through Rev ED); D-006 starts at Rev EE and has room for about 130 more.
- **The low-oxygen trips now have a basis that holds together.**
  - D-612 used to give their limit as 127 mmHg while the trips sat below it, which broke the sheet's own rule.
  - Following DR-93, 127 mmHg is the point to act, so the alarms sit there, as close as a sensor error allows. 100 mmHg is the escape floor, so that is the limit the trips protect.
  - Every trip is far above it: 33.1 to 33.2% against 26.5%.
- **A small safety gain from DR-94.** Because meals no longer pull the commons below 33.7%, its low-O2 alarm and trip move up from 33.4/32.9% to 33.6/33.1%, the same as the growth rooms, so the commons now warns earlier. The rule was first checked against the growth room and spine, where it reproduced their existing settings exactly.
- **Your call (recommendation, not drawn).** Should the low-oxygen alarm also mean "EAN36 on and leave", as the pressure-fall alarm does under DR-93? I recommend yes [CL]. Both alarms sit at about 127 mmHg, the point DR-93 says crew act, so one rule for both is simpler to learn and harder to get wrong (Q-1484 asks for unambiguous alarm meanings). The cost: more false-alarm set use, because these alarms sit one sensor error below normal running.

## Results

| Rule | Result |
|---|---|
| A1 every revision exactly once across D-004 and D-006 | FAIL as frozen (layout-text artifacts at BO/BP and EC); PASS on the disclosed post-hoc position check (132 of 132) |
| A2 D-001 index lists D-006 | PASS |
| A3 checker and frame check, 53 sheets | PASS on the second build; the first build failed D12 once (a revision code inside D-006's heading), reworded |
| Control: rule reproduces growth room 33.6/33.1 and spine 33.7/33.2 | PASS |
| B1 commons alarm 33.6%, trip 33.1% | PASS |
| B2 every low-O2 trip minus one error above 26.54% | PASS |
| B3 limit column names the escape floor; note 1 says so; old "PIO2 127 mmHg (33.7%)" gone | PASS |
| R3 only D-001, D-004, D-006 and D-612 change (control) | PASS: 49 other sheets equal Rev ED |
| R5 53 pages | PASS |

## Maturity

- Arithmetic: level 3.
- The basis follows DR-93. The alarm-action rule is a recommendation awaiting Christopher.

## Files

- **Preregistration and set points:** prereg_E303.md, e303_setpoints.py, e303_setpoints.json.
- **Evaluation:** eval_e303.py, eval_e303.json, posthoc_A1_e303.py, posthoc_A1_e303.json.
- **Checker:** checker/.
- **Hashes:** FROZEN_HASHES_E303.txt.
- **Generator:** draw_ee.py, d612_section_ee.py.
- **Package:** Mars_to_Table_Drawing_Package_Inc2_RevEE.pdf.
