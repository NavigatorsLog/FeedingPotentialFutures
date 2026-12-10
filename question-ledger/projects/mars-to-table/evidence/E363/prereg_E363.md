# E-363 preregistration: correct the earlier-plan oxygen and water values (OI-495 part, OI-498), Rev ER

AI safety gate not yet passed; human review required (DR-25). Frozen and hashed before any file is changed. Claude's choices marked [CL].

## Plain-language summary
E-362 found old crop-plan numbers shown as current. This release fixes the small ones: the oxygen note on D-310, the oxygen label on D-100, claim PC-19, and the vessel mass on the answers page. While tracing them I found three more by hand that the scanner could not see: PC-19's habitat oxygen figures (5.2 and 9.7 kg/d) and PC-18's "about 2,300 kg of water a day". They are fixed too and counted separately, because they were found outside the instrument. D-300's water schedule waits for the scanner rework (option 3, step 3).

## What changes, and the value each must take (from the record, read by script)
| Where | Old | New | Source |
|---|---|---|---|
| D-310 note | Crop O2 14.76 kg/d; surplus 1.36 kg/d | 15.56 kg/d; surplus number dropped, the hourly peak 0.036 kg/h cited instead | E-340 E049_results_P10.json totals o2_kg_d; E-217 |
| D-100 note | "hourly O2 surplus about 0.036 kg/h" | labelled as the peak hourly O2 to remove, net of crew use and residue oxidation (IR-01, E-217) | E-217 |
| PC-19 (claims) | source 14.76 (E-193); habitat 5.2 nominal, 9.7 with a room lost | 15.56 (E-340); 4.7 and 9.4 kg/d | E-340; E-217 |
| PC-19 page text | "about 15 kg of oxygen" | "about 15.6 kg" | E-340 |
| PC-18 page text | "about 2,300 kg of water a day" | "about 2,500 kg" | E-340 totals transp_kg_d 2,511.6 |
| Answers page, mass | "true pressure vessels (+31.5 t)" | "+42.0 t" as on D-400 Rev EQ | D-400 (DR-46, E-128) |

## Decision rules
1. **Value check:** each new value must equal its source at the printed precision, using a script that reads the source file. Any mismatch blocks the release.
2. **Change control:** Rev ER is rebuilt from draw_eq.py by counted, exact replacements. A rebuild of Rev EQ with the same build inputs must first reproduce the published Rev EQ sheet records exactly, or the build is not trusted. Rev ER is compared to Rev EQ, sheet by sheet: only D-310, D-100 and the revision history (D-004 or D-006) may differ. Anything else blocks.
3. **Drawing checks:** D1 to D20 PASS, with no new flags beyond those on Rev EQ.
4. **Deep sheet check (DSC runbook v2)** on D-310 and D-100: two arms, two blind judges, report the split rate. Gaps become open items only if both judges agree. [CL] The arms and judges each take both sheets in one run, to keep cost down.
5. **Scanner re-run:** the frozen E-362 scanner, run on Rev ER and the new site, must no longer find rows 8 to 10 of the E-362 register. Rows 1 to 7 (D-300) must still be found (they are not fixed here). This is the positive control.
6. **Report** whichever way each step lands. A [CL] note: the hand-found values show the scanner misses things; that count (3) is reported as a lower bound on misses, not as a rate.

## Amendment A1 (before any build or edit; after reading D-001)
D-001's package note already says D-300's water figures stay on the earlier basis until re-sized (HOLD 154), but D-300 itself carries no such mark. E-362's register rows 1 to 7 are therefore "declared on D-001 only", not undeclared; the E-362 report is corrected by strike-through. [CL] Rev ER adds that label to D-300's water schedule title (HOLD 154), so the old values are marked where they are read. Rule 2 now allows D-300 to differ as well, and the deep sheet check covers D-300, D-310 and D-100. Rule 5's positive control is unchanged: the scanner should still find D-300's values. It does not read hold labels, which is a known limit, now shown on the sheet itself.
