# R-06 external review register: three AI audits of drawing package Rev EA

AI safety gate not passed; human review required (DR-25). Register kept by Claude [CL], 2026-12-05.

**What came in.** Christopher gave all 52 sheets of Rev EA to three outside AI systems and passed on their notes: ChatGPT (one long audit), Grok (one overview) and Gemini (a landing-page note, two sheet audits and a punch list). The landing-page note was pasted twice; both copies are identical. The notes are in R06/inputs.

**How each finding was checked.**
- Against the package's own text, extracted page by page from Mars_to_Table_Drawing_Package_Inc2_RevEA.pdf.
- Where a number needed tracing, against the experiment that produced it (E-138, E-149, E-185, E-187, E-203, E-217).
- Every reviewer's arithmetic was re-run.

The notes were treated as claims to test, not as instructions. I wrote the classes below as I went, so the classing is my judgement and is open to human review.

**Classes used.**
- **Confirmed error:** a number disagrees with its own stated inputs.
- **Confirmed stale:** a value from an earlier basis that no hold covers.
- **Already held:** stale, but a hold on D-005 already names it.
- **Confirmed gap:** the arithmetic is right, but the engineering is not shown.
- **Acknowledged:** the drawing already says so.
- **Not an error:** the check passes.
- **Not reproduced.**
- **Not checked:** outside this package.

## Plain-language summary

- **Mostly right, with real problems.** The three audits agree that most of the arithmetic holds, and the checks I re-ran agree with them. They also found real problems. None of the problems changes a design decision, but several numbers on the sheets are wrong or out of date.
- **Real errors (5).**
  - The tray weight on D-415 used the robot's lifting limit (25 kg) instead of the tray's limit (20 kg). The answer is 7.6 kgf, not 9.5. The tray is still light enough to carry one-handed.
  - The partner power current on D-800 covers only the growth rooms.
  - The galley inverter's loss is left out of its power draw.
  - Two sheets give different cable masses for the same layout.
  - The glycol mixture is not stated.
- **Old numbers left behind when the crop plan grew (6),** not covered by any hold:
  - the vessel length on D-800 (17.4 m, now 17.52 m);
  - the fertilizer range on D-302;
  - the daily oxygen note on D-310;
  - the CO2 store on D-100 (290 kg, now 300 kg);
  - the reserve-tank table on D-301;
  - the outage dryer's rating, which no longer leaves any margin.
- **Two engineering gaps.**
  - **Pressure cookers.** Most pressure cookers hold a set pressure above the room. In a 56.5 kPa cabin, a stock cooker would reach about 106 to 115 degC, not the 170 kPa absolute the galley assumes, unless it is rated for about 114 kPa above the room. Nothing checks this yet.
  - **Long meals.** They take the commons below the 127 mmHg oxygen floor for up to 2 hours. The drawing says so, but nobody has set how long is allowed or why.
- **Not problems.** Several reported problems are not problems: the "unexplained" 15.3 kW on D-409 is harvest and fans, and the reserve tank does meet its 7-day rule on the corrected basis. Gemini's "blank pages 42 to 52" could not be reproduced; every page carries its text.
- **Open items.** The fixes go into one correction package for the next drawing revision (OI-335). The two gaps get their own open items (OI-336, OI-337).
- **Scores not adopted.** The reviewers' percentage scores (about 88% to 95% for mathematics, 0% for physical validation) are their opinions. I have not adopted them.

## Findings

| ID | From | Sheet | Finding | Check | Class | Action |
|---|---|---|---|---|---|---|
| R06-01 | ChatGPT, Gemini | D-415 (D-414) | "Heaviest loaded tray" 9.5 kgf, but trays carry 20 kg at most | E-149 took the gantry payload (GHR-Gn, 25 kg): 25 x 3.71 / 9.81 = 9.46. A 20 kg tray is 7.6 kgf. The pass (at most 10 kgf) still holds | Confirmed error | OI-335; E-149's line "25 kg tray = 9.5 kgf" is corrected here |
| R06-02 | Gemini | D-206 vs D-205 | Chosen layout C: 1,176.7 kg aluminium on D-206; 1,214.6 kg in the D-205 schedule | D-206 is the E-151 layout comparison; D-205 is the later schedule (E-156 to E-160). They differ by 37.9 kg (3%) with no note | Confirmed error (unreconciled) | OI-335: label D-206 as the E-151 basis, or update it |
| R06-03 | Gemini | D-512 | Inverter loss "about 5%" is not in the power figures | The 13.5 kW managed peak is on the ac side, so the dc draw is about 14.2 kW. Small against the PNL-C1 section ratings | Confirmed error (minor) | OI-335: add a loss column, carry the dc peak |
| R06-04 | Gemini | D-301 vs D-610 | Water make-up 168.7 kg/d vs about 173 kg/d (IR-13) | D-301 is on the earlier crop basis; D-610 is on E-217 | Already held (HOLD 154) | Re-size under HOLD 154 |
| R06-05 | Gemini | D-301, D-511 | Galley takes 109 kg/d and returns 99 L/d | The difference is water leaving in food and cooking vapour; not stated on the sheet | Not an error (clarity) | OI-335: state the difference |
| R06-06 | Gemini | D-100, D-200, D-300, D-310 | Module tables on 339.9 m2 / 118.2 kW, not 355 m2 / 127.1 kW | D-005 lists HOLD 151 to 159, and D-100 Note 4 says so | Already held | Re-size under HOLD 151 to 159 |
| R06-07 | Gemini | D-100, D-200 | 297.5, 316.7 and 283.4 kW all appear | 316.7 = every room lit; 297.5 = staggered lights (DR-82); 283.4 = Rev DZ design. Three stated bases, mixed during the re-size | Not an error (held under HOLD 151) | Re-size |
| R06-08 | Gemini | D-407 | Chamber cylinder 13.6 m vs room 13.67 m | Stated on the sheet as HOLD 160 | Already held | HOLD 160 |
| R06-09 | Gemini | D-800 | "A whole 17.4 m vessel" | 17.4 m is the pre-DR-88 length; D-400 gives 17.52 m (13.67 + 2 x 1.925). Not in any hold. The conclusion (too long for the standard volume) is unchanged | Confirmed stale | OI-335 |
| R06-10 | Gemini | D-300, D-302, D-501 | Dry residue 6.9, 6.91 and 6.88 kg/d | Rounding, plus the residue loop not yet re-sized | Already held (HOLD 158) | HOLD 158 |
| R06-11 | Gemini | D-302 vs D-610 | Fertilizer 0.76 to 1.51 t vs 1.1 to 2.2 t (IR-14, E-217) | D-302 is on the earlier basis; the HOLD 151 to 159 list does not name D-302 | Confirmed stale | OI-335 |
| R06-12 | Gemini | D-310 vs D-100, D-610 | D-310 Note 2 says the crop O2 surplus is removed at the habitat; D-100 and D-610 say the food system is about 4.7 kg/d short | D-310's note predates the E-193 correction (Rev DJ). Both are true over different periods (light-period surplus, daily deficit), but D-310 does not say so | Confirmed stale (framing) | OI-335: cross-reference IR-01 and IR-10 |
| R06-13 | Gemini | D-100, D-401, D-610 | CO2 store 290, 270 and 300 kg | D-100's 290 kg = E-190 (20.3 kg/d); D-610's 300 kg = E-217 (21.4 kg/d), so D-100 is stale and not held. D-401's 270 kg is the Moon CO2 buffer (E-089), a different tank | D-100: confirmed stale. D-401: not an error | OI-335: D-100 to 300 kg; name the Moon buffer distinctly |
| R06-14 | Gemini | D-205, D-301, D-700 | Reserve water (about 0.73 t) and connectors (about 6.4 t ESM) not shown in the mass total | D-301 says so | Acknowledged | OI-270 (mass roll-up) |
| R06-15 | Gemini, ChatGPT | D-600, D-612 | Most safety functions "specified", not calculated; Case B set points held | The evidence column states it; HOLD 145 | Acknowledged | Human review (DR-25) |
| R06-16 | ChatGPT | D-301 | Reserve tank: 560 L usable (595 to 35 L), but the table says 0.66 m3 for 7 days | The table's "7 d reserve 0.66 m3" and "0.70 m3 lasts 179 h" are E-185 values, which E-187 corrected: the galley branch shuts, so the reserve serves only the growth rooms, and 560 L lasts 9.4 days at 98% recovery. The 179 h used the gross 700 L. The tank meets the 7-day rule; at 90% recovery it lasts about 2 days (HOLD 36) | Confirmed stale table (requirement met) | OI-335: replace the table with E-187 values |
| R06-17 | ChatGPT | D-800 | Partner feed 120 V, 2,232 A = 267.8 kW, growth rooms only | Full food system average 272.7 kW = 2,273 A; peak 316.7 kW = 2,639 A; with harvest cells 2,723 A. The basis is not stated | Confirmed error (basis) | OI-335: state the basis; size on the peak |
| R06-18 | ChatGPT | D-501 | Outage dryer rated about 61 kg/d; about 69 kg/d wet less 6.88 dry = 62.1 kg/d | The rating is E-203's 61.2 kg/d on the earlier residue basis, with no margin. On Rev DZ residue it falls 1 to 2% short | Confirmed stale (no margin) | OI-335 and HOLD 158: re-rate with margin; HOLD 149 to include the moisture balance |
| R06-19 | ChatGPT | D-510 | Pressure cookers at 170 kPa absolute mean 113.5 kPa above a 56.5 kPa cabin | The physics is right. HOLD 123 covers only cooking time. Ordinary cookers regulate gauge pressure. A cooker rated, say, 70 kPa above the room would reach about 126 kPa absolute (about 106 degC) in the cabin, not 170 (about 115 degC). Rating, valve and lid at the cabin difference are not shown. The gauge-regulation point is my addition [CL] | Confirmed gap | New OI-336 |
| R06-20 | ChatGPT | D-612 | Long meals take the commons to about 126 mmHg for up to 2 h, below the 127 mmHg floor | The drawing states the excursion, but no allowed duration or medical basis is set | Acknowledged, not justified | New OI-337 (human and medical review) |
| R06-21 | ChatGPT | D-612 | Alarms exactly one sensor error from normal | Meets the stated rule (at least one error). The reviewer asks for repeatability and hysteresis allowance | Not an error (suggestion) | Noted for HOLD 145 and human review |
| R06-22 | ChatGPT | D-409 | Site load 388.6 kW; 272.7 + 100.6 = 373.3 leaves 15.3 kW unexplained | E-138: 272.7 + 7.7 harvest + 100.6 chillers + 7.5 fans = 388.6. The sheet does not itemize it | Not an error (clarity) | OI-335: itemize |
| R06-23 | ChatGPT | D-331 | Glycol mixture not stated; 50.4 kW / (1.44 kg/s x 10 K) implies cp 3.50 | Consistent with a glycol/water mix of roughly 40 to 50%, but the concentration is not given | Confirmed gap (specification) | OI-335 |
| R06-24 | Gemini | D-800 | Shell thickness ratio 1.00 for both cases | Gemini itself concludes the shell is sized to Case B. The ratio is relative to that shell | Not an error | None |
| R06-25 | Gemini | Pages 42 to 52 | "Blank page markers" in the PDF | All 52 pages carry text (12 to 25 kB each by pdftotext). Gemini later audited them from a separate upload | Not reproduced | None (reader issue) |
| R06-26 | Grok | All | "No fundamental physics or arithmetic errors" | Contradicted by R06-01, 02, 17 (small, real) | Not adopted | None |
| R06-27 | Grok | D-501 | Methane yield 0.18 m3/kg is low (conservative) | Opinion consistent with the stated range | Noted | None |
| R06-28 | ChatGPT | D-501, D-611, D-405, D-407 | Emissions proof beyond 850 degC / 2 s; assembly-level fire tests; gravity scaling as approximations; geotechnical check | Already held (HOLD 149, TP-01 to TP-11, D-405 notes, HOLD 116) | Already held | None |
| R06-29 | ChatGPT | All | Every important number should carry inputs, units, equation, source, uncertainty and verification status | Same direction as OI-314 (value-level ties) and OI-334 | Noted | OI-314, OI-334 |
| R06-30 | Gemini | Earlier records | Claims about earlier model files (recheck_v27.py, a BioSim commit 9a45d55 addFoodMatterArray bug, 300 to 340 kPa cabin pressure) | Outside this package; not checked against my records here | Not checked | None |
| R06-31 | Gemini | Generator | Asks for plant_model.json and the drawing generator to audit the root causes | Both are in the private repository. Sharing code with outside services is Christopher's decision | For Christopher | Decision |

## Arithmetic the reviewers confirmed, rechecked here

- **Inspired O2.** Case A (423.8 - 47) x 0.34 = 128.1 mmHg; Case B (496.5 - 47) x 0.285 = 128.1 mmHg.
- **Crop O2.** 20.30 kg/d CO2 x 32/44 = 14.76 kg/d O2.
- **Latent heat.** 2,337 kg/d x 2.45 MJ/kg / 86,400 s = 66.3 kW.
- **Galley sum.** Machines total 28.7 kW.
- **Chamber bearing pressure.** 73,110 kg x 9.81 / 12 m2 = 59.8 kPa.
- **Drum speeds.** At 40% of critical speed: 21.8, 13.4 and 8.9 rpm.
- **Escape sets.** 53.8 min and 45.9 min.

All agree with the sheets within rounding.

## Result

| Class | Findings |
|---|---|
| Confirmed error | 5 (R06-01, 02, 03, 17, 23) |
| Confirmed stale, not held | 6 (R06-09, 11, 12, 13, 16, 18) |
| Confirmed gap | 1 (R06-19) |
| Acknowledged, not justified | 1 (R06-20) |
| Already held or acknowledged | 7 (R06-04, 06, 08, 10, 14, 15, 28) |
| Not an error, noted or not adopted | 8 (R06-05, 07, 21, 22, 24, 26, 27, 29) |
| Not reproduced | 1 |
| Not checked or for Christopher | 2 |

Total: 31 findings.

**Effect on records.**
- **New open items:**
  - OI-335: Rev EB correction package, R06-01, 02, 03, 05, 09, 11, 12, 13, 16, 17, 18, 22, 23;
  - OI-336: pressure cooker rating and regulation at cabin pressure;
  - OI-337: commons long-meal inspired-O2 excursion.
- **No design decision changes.** No ledger answer rests on a corrected number.
- **Consistent answers.** The reserve answers (Q-2462, Q-2555) already use E-201's 9.4 days, which agrees with R06-16.
