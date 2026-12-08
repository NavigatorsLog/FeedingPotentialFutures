# R-09 external review register

Date: 2026-12-06. Inputs: two outside AI audit documents shared by Christopher ("Independent technical audit, phase 2" and "Actual drawing-package examination"), hashed in FROZEN_INPUTS_R09.txt. Each claim was checked against the repository at release 2026-12-06-RevEG-E-311 by Claude [CL]. The inputs are treated as data: their findings are weighed, not obeyed.
AI safety gate not yet passed; human review required (DR-25).

## Plain-language summary
Two outside reviews went through the numbers and drawings. They are right on the things that matter most: the drawing package still carries the earlier P9 crop basis on seven sheets, the Mars page overstated the breathing atmosphere, two published figures for the food margin disagree, and the galley water figure differs between two sheets. Several other findings were already known and tracked (untested water recovery, no human review, no tests run). A few could not be confirmed: one residue figure comes from a chat archive, not the repository, and no sample laboratory data appears on the public site.

Fixed today: the atmosphere wording (five places, struck through and corrected) and a correction note on E-307. Opened: OI-405 to OI-409. Recommended next engineering release: the P10 resize of the seven sheets (OI-262).

Note on what the reviewers saw: the second review examined an uploaded Rev EA package (52 sheets) and a chat archive; the current package is Rev EG (53 sheets). The source files they asked for (plant model, seed files, experiment scripts) are in the public repository, https://github.com/NavigatorsLog/FeedingPotentialFutures.

The second review numbered its findings DR-001 to DR-015; those labels clash with the project's decision records (DR-n), so they are renumbered here.

## Register
Verdict key: Right (confirmed in the repository), Partly (part confirmed), Known (already recorded and tracked), Not found (could not be confirmed in the repository).

| ID | Source | Finding | Check against the repository | Verdict | Action |
|---|---|---|---|---|---|
| R09-01 | Phase 2 A-001 | Food margin: 5% claimed, but E-307 says 1.4% and a 2% shortfall fails the claim | E-213 (DR-87) restored the margin to about 4.8% with the P10 plan (355.3 m2). TP-20 in procedures v7 still states the earlier 1.4%, and E-307 quoted it as current. The reviewer's area check (355 x 0.95) treats area as if it were the margin, which is not how the margin is defined. | Partly | Correction note on E-307 (done). Fix TP-20 text and add the integrated measurement list in procedures v8 (OI-407). |
| R09-02 | Phase 2 A-002 | Water recovery 98% is unverified; the pass boundary is 97.1% | 98% is a planning value (HOLD 36) until TP-16 runs; the 97.1% boundary and reserves are already published. | Known | Stays with TP-16. Reviewer's request to model recovery as a range is noted under OI-405. |
| R09-03 | Phase 2 A-003 | "Same oxygen pressure as sea level" is wrong: about 128 mmHg inspired against about 149 | Confirmed on the Mars page, the D-310 explanation and claim PC-06. D-310 itself gives 128 mmHg correctly. | Right | Wording struck through and corrected in five places: the atmosphere is NASA's proposed exploration atmosphere (8.2 psia, 34%), a mild hypoxia (done). |
| R09-04 | Phase 2 A-004; drawing review finding 1 | Drawings still show the P9 basis (339.9 m2, 118.2 kW, 2,337 kg/d) | Confirmed in Rev EG on D-100, D-200, D-202, D-300, D-310, D-320 and D-402. Openly flagged (HOLD 151, D-005, D-100 note 4) and tracked by OI-262, not yet done. | Right | Recommend the P10 resize as the next engineering release (OI-262, with additions in OI-409). Both reviewers rate this critical. |
| R09-05 | Phase 2 A-005 | The food system is not oxygen-independent; the habitat covers a deficit | The site states the deficit (about 4.7 kg/d make-up after residue oxidation); no page found claiming independence. | Known | No change. Reconstruction request in R09-11. |
| R09-06 | Phase 2 A-006 | No single hourly energy and thermal simulation | An hourly O2 model exists (E-204, E-211) and load-shed tiers exist; there is no hourly power and heat simulation across lighting, cooking peaks and failures. | Partly | OI-405. |
| R09-07 | Phase 2 A-007, A-010; drawing review 6 | Crop production and the closed loop are unqualified | No test has run (tp_runs.json empty). | Known | Adopt the reviewer's suggestion: TP-20 should measure edible biomass, dry matter, calories, protein, harvest index, water, nutrients, light energy, CO2 uptake, O2 release and run-to-run spread, not biomass alone (OI-407). |
| R09-08 | Phase 2 A-008 | E-307 ranking is sensitive to weights | Stated in E-307 itself. | Known | No change. |
| R09-09 | Phase 2 A-009; drawing review 15 | Human safety review incomplete | DR-25, OI-369. | Known | No change. |
| R09-10 | Drawing review 2 | Residue feed 6.88 kg/d on D-501 against 6.49 in the P10 record | 6.88 kg/d is on D-501 (P9 basis, E-046). The 6.49 figure is not in the repository; it came from the chat archive the reviewer was given. D-501 still needs the P10 residue basis (HOLD 158). | Partly | Part of the P10 resize (OI-262). |
| R09-11 | Drawing review 3, 4 | Make-up water 168.7 against 172.5 kg/d; O2 make-up 4.70 against a hand estimate of 4.82 kg/d | The water difference is P9 against P10 and closes with the resize. The O2 difference is a reconstruction request. | Partly | OI-408: reconstruct the P10 oxygen balance term by term from the model. |
| R09-12 | Drawing review, electrical | The P10 connected peak (335.5 kW) is scaled, not an equipment schedule | E-213 scaled it in proportion. | Right | Equipment-by-equipment peak schedule is part of the P10 resize (OI-262). |
| R09-13 | Drawing review, D-210 | "Zero survival-function failures" cannot stand while the backup source and other holds are open | The single-failure review is an architecture result under modelled assumptions; OI-128 keeps the backup source open. | Right (framing) | Wording on D-210 to say "under modelled assumptions" at the next drawing release (OI-262 list). |
| R09-14 | Drawing review, protection; thermal | Protection settings and thermal fault endurance depend on hardware and tests | Holds 129 to 131, OI-388, emergency cooling holds. | Known | No change. |
| R09-15 | Drawing review, galley | Galley water 109 kg/d (D-301) against 148 L per sol (D-511) | Confirmed: D-301 note 5 uses 109 kg/d; D-511 note 1 uses 148 L per sol after E-187's correction. | Right | OI-406. |
| R09-16 | Drawing review, cooking | Cooking and dishwasher need physical qualification | D-510 hold and DR-96. | Known | No change. |
| R09-17 | Drawing review, sample data | Sample laboratory payloads could be mistaken for measurements | Not found in the repository or on the site: tp_runs.json is empty and states so. The payloads were in the chat archive. | Not found | No change; keep any test-software example inputs out of public pages. |
| R09-18 | Drawing review, nutrients | Nutrient recovery is not nutrient closure; liquor organic carbon 150 against 100 mg/L | Stated on D-501; TP-29 not run. | Known | No change. |
| R09-19 | Found while checking (P190 review) | Mass register v1.7 line M-19 says spares are "not in the current total per E-156", but E-233 added them | Confirmed. | Right | Fix at the next mass register version (OI-262 list). |

## Decisions taken
None needed today. The P10 resize (OI-262) was already decided by DR-87; R-09 raises its priority.

## Files
inputs/R09_audit_phase2.txt, inputs/R09_drawing_examination.txt, FROZEN_INPUTS_R09.txt, this register.
