# E-318 report: explicit connection records for the water module (D-300)

Date 2026-12-07. Desk work and blind review by Claude [CL], following the E-317 stopping rule; walkthrough decided by Christopher (DR-101). AI safety gate not yet passed; human review required (DR-25). Preregistration 6d6b8f4d and the records and review key were hashed before review (FROZEN_HASHES_E318.txt).

Verdict: PASS.

## Plain-language summary
Instead of guessing pipe connections from where lines sit on the page, each connection on the water sheet D-300 was written down by hand from the drawing program: 48 records covering the water supply, the nutrient loop, the condensate return, waste water, residue and the instrument taps. Two AI reviewers checked every record against the drawing image without the answer key; four planted wrong records were mixed in, and both reviewers caught all four. They confirmed 46 of 48 real records. One record had the wrong line label (the sheet labels the branch to the commons valve W-C1-01, while the drawing code calls that stretch W-SP-01); it was corrected and both reviewers confirmed it in a second round, again catching two new decoys. One record was questioned by one reviewer only and was kept with the reason written down. An independent cross-check also agreed: every one of the 32 records that join two drawn parts was joined in E-317's extracted register.

## Rules
| Rule | Result |
|---|---|
| R1 coverage | PASS: all 34 D-300 equipment tags in a record or the out-of-scope list (6 items: two controllers, the safety system, heat trace and its switch, the lights) |
| R2 blind review | PASS: round 1, both reviewers flagged all 4 decoys; 46 of 48 real records confirmed by both; R25 corrected (line W-C1-01) and confirmed by both in round 2 with 2 new decoys caught; R27 (pump outlet to check valve on CD-Gn-02) kept: one reviewer read the nearby CD-Gn-03 label, which sits over the pump suction (code line 374); the other confirmed CD-Gn-02 |
| R3 cross-check, reported | 32 comparable records all joined in the E-317 v3 register; 16 end at a header, another sheet or a line and are not comparable |

## Findings for the drawing register
- On D-300 the stretch from the W-SP-01 header to XV-W-C1 is drawn as part of line W-SP-01 but labelled W-C1-01 on the sheet.
- The suction pipes from TK-W-RES to P-W-RES and from TK-WW-C1 to P-WW-C1 carry no line label of their own; both reviewers read them as part of the next labelled line.

## What follows
Walkthrough module 1 (one growth module's water, nutrient and condensate loops) can be built from connections_D300.json, each pipe linked to its D-300 line id and marked "design, from drawing D-300 Rev EG; reviewed by AI, not by a human".
