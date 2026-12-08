# E-332: The drawing question bank in use (second look)

Date 2026-12-08. Desk work by Claude [CL]; one blind AI applier; two blind AI reviewers. AI safety gate not yet passed; human review required (DR-25). Preregistration prereg_E332.md (1484a3a1); bank, artifacts, decoy copies, findings and scoring script hashed before review (FROZEN_HASHES_E332.txt).

**Verdict: Useful in use by the preregistered rule, at screen maturity, with two of its three checks weaker than planned (below).**

## Plain-language summary
E-330 showed that the 93 drawing questions would have caught most problems earlier reviews found. This time they were actually used: on the Mars structures sheet D-400, the Mars 3D walkthrough and one concept image (EA-03, the Earth chamber being built). Asking them turned up ten findings. Two blind reviewers checked each against the drawings and the records. Five are real problems that no record held. The biggest: D-400's cost table still uses the pressurized volume from before the rooms were lengthened (3,879 m3 against the 3,903 m3 its own schedule adds up to). It was found twice, once by Claude and once, independently, by a separate agent applying the questions without being told what to look for. Another is Claude's own miss from earlier the same day: the Earth walkthrough still said its drawings were Rev EG after the chamber changed in Rev EH.

## Findings
| ID | Artifact | Finding | Both reviewers: real | No record held it | Counted |
|---|---|---|---|---|---|
| F1 | D-400 | Cost table on the pre-DR-88 volume: 3,879 m3, 52.0 t; the schedule sums to 3,903 m3 | yes | yes | new |
| F2 | D-400 | First habitat connector "about 20 m": no source, no HOLD | yes | no (OI-102 and OI-278, in general terms) | known |
| F3 | Mars scene | Cylinder worked out from the rounded head: 13.66 m (DR-88: 13.67; D-400: 13.7) | yes | yes | not counted (family noted before the run) |
| F4 | Earth scene | Status said Rev EG after E-331 moved the chamber to Rev EH | yes | yes | new (fixed) |
| F5 | Mars and Moon scenes | Status said Rev EG; the package is Rev EH | one partly | yes | not counted (fixed) |
| F6 | EA-03 | About 9 to 10 rings shown; D-407's 1.0 m spacing needs about 14 | yes | yes | new |
| F7 | EA-03 and the image set | No caption names the drawing revision it was checked against; no rule rechecks images when drawings change | yes | yes | new |
| B1 | D-400 | Section heights appear not to add up | partly | E-125 explains it (skin 0.03 m inside the surface) | known; the sheet does not state the split |
| B2 | D-400 | Spine "Overall" cell empty in the vessel schedule | yes | yes | new (found by the blind applier) |
| B3 | D-400 | 13.7 + 2 x 1.93 = 17.56 against the printed 17.52 | yes | one reviewer found E-324 | not counted (family noted before the run) |

New confirmed: 5 (F1, F4, F6, F7, B2). Rule: at least 3, with the control and decoy passing.

## Control and decoy
- **Control (D-300):** the three known D-300 defects (OI-417 items 2, 3 and 6) were all found by the questions that name them. Weak by construction: the bank was partly written from these very defects (E-330 cites them), so this shows the questions work when asked, not that they find the unknown. The preregistration also named OI-417 item 5 as a D-300 item; it is on D-320, so 3 of 3 was the most possible.
- **Decoy (blind applier):** the planted label ("floor 6.49 m wide" against the printed 6.94 m) was reported in the planted copy only, but the applier found it by comparing the two copies line by line, not through the questions. The rule is met; the result says nothing about the bank. Next time one copy is given, planted or not. The same applier did, working through the questions on the unplanted copy, find F1 and B2, which is the better evidence that someone other than the bank's author can use it.

## Limits
- Claude applied the bank to drawings Claude mostly drew, and wrote the bank: answers may be generous either way. The blind applier and the two reviewers limit this; they do not remove it.
- Three artifacts and one control. Screen maturity: one look in use.
- A value Claude noticed before the run (D-400 labels 13.7 m against DR-88's 13.67 m) and its family (F3, B3) are reported but not counted.

## What follows
- Fixed now: F4 and F5 (the three scenes' status lines; walkthrough checks rerun and passed).
- OI-431 opened for the rest: D-400's cost table and spine overall length at the next drawing revision (F1, B2), HOLD candidates for hatch clear openings and the first habitat connector (placeholders written to the P1 to P8 rule), the scene's derived cylinder (F3, B3), EA-03's caption and a recheck rule for concept images (F6, F7).
- Candidate bank questions for revision 2, from E-330 and here: is only the current revision in the current folder; does each safety function carry its evidence status; does every derived value use unrounded inputs; does every caption name the drawing revision it was checked against.
