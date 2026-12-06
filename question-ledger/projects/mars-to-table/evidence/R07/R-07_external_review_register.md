# R-07 external review register: DeepSeek audit of Rev EA sheets D-501 to D-800

AI safety gate not passed; human review required (DR-25). Register kept by Claude [CL], 2026-12-05.

**What came in.** Christopher gave the Rev EA drawings to DeepSeek and passed on its audit of D-501 to D-800: 98 numbered findings and 11 cross-sheet items; it marks 21 of the findings and 9 of the cross-sheet items critical (30 in all). It was pasted twice. The first copy stops at finding 88; the second is complete and is the one checked. Both are in R07/inputs. DeepSeek says it worked from text read off images (OCR), and that some findings may be reading errors.

**How it was checked (preregistered before any sheet text was read).**
- Before extracting anything, I copied the values each finding quotes from the sheet into a frozen list (quoted_values_R07.json, be0996e228f0).
- A frozen script (match_R07.py, bf48a69b6aae) searched the text of the named Rev EA sheet for each value.
- Where a value was missing, I read the sheet by hand to see whether it was there in another form.
- Rule (prereg_R07.md, 83a16280c709): a finding whose quoted values are not on the sheet is classed **not on sheet**, whatever its severity. Otherwise it is judged by hand.
- **Controls:**
  - all 22 sheet numbers and title words were found (positive control);
  - none of 10 made-up values matched (negative control);
  - the same run on Rev EB gave identical matches (calibration).
- **Fair comparison:** R-06 confirmed 4 real problems on these same sheets:
  - D-512 inverter loss left out;
  - D-800 partner current basis;
  - D-800 vessel length out of date;
  - D-501 outage dryer rating out of date.

  The question was whether DeepSeek would find any of them.

## Plain-language summary

- **This audit describes a different design.** For 92 of the 98 findings, the numbers it quotes are not on the sheets it names. For example, it describes:
  - a crew of about 4 and an Earth-pressure cabin (14.7 psia), where this design has 15 crew at 56.5 kPa;
  - a urine processor on the residue sheet;
  - a walk-in chiller in the galley;
  - CO2 fire suppression and radiation alarms.

  None of these is in the package.
- **The other 6 are correct as drawn.** In those, either DeepSeek agreed with the sheet, or it misread a real statement:
  - D-600 does not contradict itself about SIS-01;
  - the galley runs on ac behind an inverter.
- **No confirmed errors.** DeepSeek found none of the 4 real problems R-06 had already found on these sheets, so this audit adds no corrections. None of its 30 "critical" items holds up.
- **Two of its worries were already covered:**
  - the cooker pressure is stated on D-510 (170 kPa absolute);
  - cooking times at cabin pressure are an open trial (HOLD 123).
- **One new question came out of my own checking, not DeepSeek's (SC-1).** The D-611 table of minutes until a leaking volume reaches the low-oxygen pressure floor never says what that floor is. A rough estimate with the obvious floor gives much shorter times than the table: about 14 minutes instead of 440 for a 10 mm hole in a module, and about 1 minute instead of 34 for a spine segment. This may only be a different floor definition, but it touches crew escape timing, so it is logged as OI-338 for human review. It is not a confirmed error.
- **Lesson for future outside audits:** ask the reviewer to quote the exact line it is checking. Then check the quotes first: the matcher here is reusable and took minutes.

## Checks I re-ran on the real sheets [CL]

Where DeepSeek's quoted value was absent, I checked what the sheet actually says. Each check below passed:

| Sheet | Check | Result |
|---|---|---|
| D-512 | kW column sum against "every machine on at once 28.7 kW" | 28.705 kW; agrees |
| D-511 / D-512 | galley energy per sol | 11.8 kWh per sol (D-511) and 0.48 kW over a 24.66 h sol (11.8 kWh, D-512); agree |
| D-610 | escape gas inspired O2 and margins | (56.5 kPa as mmHg minus 47) x O2 fraction gives 79.1, 135.6 and 150.7; case B gives 94.4, 161.8 and 179.8; margin = minutes / 24.0 min route gives 0.96 to 2.24; all rows agree |
| D-611 | time-to-floor table scaling | times scale with volume (about 0.44 min per m3) and inversely with hole area (6.25 for 25 mm, 100 for 100 mm); consistent |
| D-800 | section geometry | A: 6.94 m floor and 5.09 m crown give about 7.46 m inside diameter; B: 4.98 m and 4.07 m give about 5.59 m; consistent with the 7.70 m and 5.90 m outside |

## Side check SC-1: D-611 time to the low-oxygen pressure floor (OI-338)

- **The gap:** the table (sources E-074, E-079, E-081) gives minutes, but neither the sheet nor those reports, as far as I searched, states the floor pressure.
- **Estimate:** floor_check_R07.py assumes:
  - choked flow, discharge coefficient 0.6, 295 K;
  - no make-up gas, fixed oxygen fraction.

  It takes the 127 mmHg inspired-O2 floor named on D-612:

  | O2 fraction | Floor pressure | 10 mm hole, module | Whole system | Spine segment |
  |---|---|---|---|---|
  | 34% | 56.07 kPa | 13.7 min | 68.5 min | 1.1 min |
  | 36% | 53.3 kPa | 104 min | 518 min | 8.1 min |

- **What would reproduce the sheet:** the table's 440 min corresponds to a floor near 44.1 kPa.
- **Why it matters:** case A sits only 1 mmHg above the 127 mmHg floor, so with a fixed fraction almost any leak reaches it quickly. The egress decisions (leak search, the 24.0 min route) may rest on times that are too long.
- **Status:** not confirmed. The table may use a different, unstated floor. The action is to state the floor and its basis on D-611 and reproduce the times (OI-338, human review).

## Findings

Classes: **Not on sheet** (the quoted values are not on the named sheet: a reading error, nothing to fix); **Correct as drawn**. No finding fell in confirmed error, already held or design question.

| ID | Sheet | Class | What the sheet says |
|---|---|---|---|
| R07-01 | D-501 | Not on sheet | D-501 is the digester and residue-oxidation sheet (BR-C1, PR-C1, TOX-C1, NIT-C1): no oxygen stream, urine, UPPA, BCR, HTC-C1 or WC-C1 rows exist |
| R07-02 | D-501 | Not on sheet | D-501 is the digester and residue-oxidation sheet (BR-C1, PR-C1, TOX-C1, NIT-C1): no oxygen stream, urine, UPPA, BCR, HTC-C1 or WC-C1 rows exist |
| R07-03 | D-501 | Not on sheet | D-501 is the digester and residue-oxidation sheet (BR-C1, PR-C1, TOX-C1, NIT-C1): no oxygen stream, urine, UPPA, BCR, HTC-C1 or WC-C1 rows exist |
| R07-04 | D-501 | Not on sheet | D-501 is the digester and residue-oxidation sheet (BR-C1, PR-C1, TOX-C1, NIT-C1): no oxygen stream, urine, UPPA, BCR, HTC-C1 or WC-C1 rows exist |
| R07-05 | D-501 | Not on sheet | D-501 is the digester and residue-oxidation sheet (BR-C1, PR-C1, TOX-C1, NIT-C1): no oxygen stream, urine, UPPA, BCR, HTC-C1 or WC-C1 rows exist |
| R07-06 | D-501 | Not on sheet | D-501 is the digester and residue-oxidation sheet (BR-C1, PR-C1, TOX-C1, NIT-C1): no oxygen stream, urine, UPPA, BCR, HTC-C1 or WC-C1 rows exist |
| R07-07 | D-501 | Not on sheet | D-501 is the digester and residue-oxidation sheet (BR-C1, PR-C1, TOX-C1, NIT-C1): no oxygen stream, urine, UPPA, BCR, HTC-C1 or WC-C1 rows exist |
| R07-08 | D-501 | Not on sheet | D-501 is the digester and residue-oxidation sheet (BR-C1, PR-C1, TOX-C1, NIT-C1): no oxygen stream, urine, UPPA, BCR, HTC-C1 or WC-C1 rows exist |
| R07-09 | D-501 | Not on sheet | D-501 is the digester and residue-oxidation sheet (BR-C1, PR-C1, TOX-C1, NIT-C1): no oxygen stream, urine, UPPA, BCR, HTC-C1 or WC-C1 rows exist |
| R07-10 | D-501 | Not on sheet | D-501 is the digester and residue-oxidation sheet (BR-C1, PR-C1, TOX-C1, NIT-C1): no oxygen stream, urine, UPPA, BCR, HTC-C1 or WC-C1 rows exist |
| R07-11 | D-501 | Not on sheet | D-501 is the digester and residue-oxidation sheet (BR-C1, PR-C1, TOX-C1, NIT-C1): no oxygen stream, urine, UPPA, BCR, HTC-C1 or WC-C1 rows exist |
| R07-12 | D-501 | Not on sheet | D-501 is the digester and residue-oxidation sheet (BR-C1, PR-C1, TOX-C1, NIT-C1): no oxygen stream, urine, UPPA, BCR, HTC-C1 or WC-C1 rows exist; the real dryer figures are 0.35 kW (normal) and about 1.7 kW (outage) |
| R07-13 | D-501 | Not on sheet | D-501 is the digester and residue-oxidation sheet (BR-C1, PR-C1, TOX-C1, NIT-C1): no oxygen stream, urine, UPPA, BCR, HTC-C1 or WC-C1 rows exist |
| R07-14 | D-501 | Not on sheet | D-501 is the digester and residue-oxidation sheet (BR-C1, PR-C1, TOX-C1, NIT-C1): no oxygen stream, urine, UPPA, BCR, HTC-C1 or WC-C1 rows exist |
| R07-15 | D-510 | Correct as drawn | Counter 0.9 m and hood 2.0 m are on the sheet; 1.18 m is not (aisle 1.58 m). No error claimed |
| R07-16 | D-510 | Not on sheet | D-510 has no walk-in chiller, batch freezer, oven element pair, WB-C1 or refrigerator/freezer powers; the cold store CS-C1 is 0.7 x 0.8 m on D-512 |
| R07-17 | D-510 | Not on sheet | D-510 has no walk-in chiller, batch freezer, oven element pair, WB-C1 or refrigerator/freezer powers; the cold store CS-C1 is 0.7 x 0.8 m on D-512 |
| R07-18 | D-510 | Not on sheet | Cookers are PC-C1-1 and PC-C1-2, 15 L, 2.0 kW each; no PC-C2 or 12 L |
| R07-19 | D-510 | Not on sheet | D-510 has no walk-in chiller, batch freezer, oven element pair, WB-C1 or refrigerator/freezer powers; the cold store CS-C1 is 0.7 x 0.8 m on D-512 |
| R07-20 | D-510 | Not on sheet | 84.5 degC is on the sheet; 124 degC is not. Note 2 does state the pressure: held at 170 kPa absolute (water then boils near 115 degC) |
| R07-21 | D-510 | Not on sheet | No 18 min rice time on the sheet. The concern (cooking times at cabin pressure) is already open as HOLD 123, a timed cooking trial of all dishes |
| R07-22 | D-510 | Not on sheet | D-510 has no walk-in chiller, batch freezer, oven element pair, WB-C1 or refrigerator/freezer powers; the cold store CS-C1 is 0.7 x 0.8 m on D-512 |
| R07-23 | D-510 | Not on sheet | D-510 has no walk-in chiller, batch freezer, oven element pair, WB-C1 or refrigerator/freezer powers; the cold store CS-C1 is 0.7 x 0.8 m on D-512 |
| R07-24 | D-511 | Not on sheet | D-511 has a machine-use table (dishes using each machine, busy hours per sol) and 11.8 kWh per sol of galley energy; no yield ratios and no kWh-per-meal table |
| R07-25 | D-511 | Not on sheet | D-511 has a machine-use table (dishes using each machine, busy hours per sol) and 11.8 kWh per sol of galley energy; no yield ratios and no kWh-per-meal table |
| R07-26 | D-511 | Not on sheet | D-511 has a machine-use table (dishes using each machine, busy hours per sol) and 11.8 kWh per sol of galley energy; no yield ratios and no kWh-per-meal table |
| R07-27 | D-511 | Not on sheet | D-511 has a machine-use table (dishes using each machine, busy hours per sol) and 11.8 kWh per sol of galley energy; no yield ratios and no kWh-per-meal table |
| R07-28 | D-511 | Not on sheet | D-511 has a machine-use table (dishes using each machine, busy hours per sol) and 11.8 kWh per sol of galley energy; no yield ratios and no kWh-per-meal table |
| R07-29 | D-511 | Not on sheet | D-511 has a machine-use table (dishes using each machine, busy hours per sol) and 11.8 kWh per sol of galley energy; no yield ratios and no kWh-per-meal table |
| R07-30 | D-511 | Not on sheet | D-511 has a machine-use table (dishes using each machine, busy hours per sol) and 11.8 kWh per sol of galley energy; no yield ratios and no kWh-per-meal table |
| R07-31 | D-511 | Not on sheet | D-511 has a machine-use table (dishes using each machine, busy hours per sol) and 11.8 kWh per sol of galley energy; no yield ratios and no kWh-per-meal table |
| R07-32 | D-512 | Not on sheet | D-512 lists 17 machines by kW (no kVA or power factor); every machine on at once 28.7 kW, 13.5 kW with power manager PM-GAL-C1, average over a sol 0.48 kW; rechecked: the kW column sums to 28.705 kW |
| R07-33 | D-512 | Not on sheet | D-512 lists 17 machines by kW (no kVA or power factor); every machine on at once 28.7 kW, 13.5 kW with power manager PM-GAL-C1, average over a sol 0.48 kW; rechecked: the kW column sums to 28.705 kW |
| R07-34 | D-512 | Not on sheet | D-512 lists 17 machines by kW (no kVA or power factor); every machine on at once 28.7 kW, 13.5 kW with power manager PM-GAL-C1, average over a sol 0.48 kW; rechecked: the kW column sums to 28.705 kW |
| R07-35 | D-512 | Not on sheet | D-512 lists 17 machines by kW (no kVA or power factor); every machine on at once 28.7 kW, 13.5 kW with power manager PM-GAL-C1, average over a sol 0.48 kW; rechecked: the kW column sums to 28.705 kW |
| R07-36 | D-512 | Correct as drawn | 120 V dc is on the sheet, but the galley runs on 230/400 V ac behind inverter INV-GAL-C1, so the kVA concern does not arise |
| R07-37 | D-512 | Not on sheet | D-512 lists 17 machines by kW (no kVA or power factor); every machine on at once 28.7 kW, 13.5 kW with power manager PM-GAL-C1, average over a sol 0.48 kW; rechecked: the kW column sums to 28.705 kW |
| R07-38 | D-512 | Not on sheet | D-512 lists 17 machines by kW (no kVA or power factor); every machine on at once 28.7 kW, 13.5 kW with power manager PM-GAL-C1, average over a sol 0.48 kW; rechecked: the kW column sums to 28.705 kW |
| R07-39 | D-512 | Not on sheet | D-512 lists 17 machines by kW (no kVA or power factor); every machine on at once 28.7 kW, 13.5 kW with power manager PM-GAL-C1, average over a sol 0.48 kW; rechecked: the kW column sums to 28.705 kW |
| R07-40 | D-600 | Correct as drawn | CM-C2 is not on the sheet. D-600 says SIS-01 is independent of CTL-GN software, not of D-600; no self-reference |
| R07-41 | D-600 | Correct as drawn | The relay path is real (Rev AC, E-081, not E-085 or S-95). It backs up SIS-01 against its own common-cause failure; it does not contradict SIS-01's independence from control software |
| R07-42 | D-600 | Not on sheet | No MP-C1 or CV-C1 relief settings on D-600 |
| R07-43 | D-610 | Not on sheet | D-610's escape table is in mmHg and minutes: inspired O2 79.1 to 179.8 mmHg, 23.0 to 53.8 min, margins 0.96 to 2.24 (rechecked: margin = duration / 24.0 min route, all rows agree) |
| R07-44 | D-610 | Not on sheet | D-610's escape table is in mmHg and minutes: inspired O2 79.1 to 179.8 mmHg, 23.0 to 53.8 min, margins 0.96 to 2.24 (rechecked: margin = duration / 24.0 min route, all rows agree) |
| R07-45 | D-610 | Not on sheet | D-610's escape table is in mmHg and minutes: inspired O2 79.1 to 179.8 mmHg, 23.0 to 53.8 min, margins 0.96 to 2.24 (rechecked: margin = duration / 24.0 min route, all rows agree) |
| R07-46 | D-610 | Not on sheet | D-610's escape table is in mmHg and minutes: inspired O2 79.1 to 179.8 mmHg, 23.0 to 53.8 min, margins 0.96 to 2.24 (rechecked: margin = duration / 24.0 min route, all rows agree) |
| R07-47 | D-610 | Not on sheet | No duct differential in mm H2O, psi decay rate or 30%-at-1-atm row on D-610 |
| R07-48 | D-610 | Not on sheet | No 20.9% O2 or 0.4% CO2 set points on D-610; case A runs at 34% O2 and 56.5 kPa |
| R07-49 | D-610 | Not on sheet | No duct differential in mm H2O, psi decay rate or 30%-at-1-atm row on D-610 |
| R07-50 | D-610 | Not on sheet | No 12 V, 100 Ah battery on D-610; batteries appear only as essential-bus isolators |
| R07-51 | D-610 | Not on sheet | No HOL 124 with a 2 mm hole; the design hole is 10 mm (OH-06, D-611 and D-700) |
| R07-52 | D-610 | Not on sheet | No duct differential in mm H2O, psi decay rate or 30%-at-1-atm row on D-610 |
| R07-53 | D-611 | Not on sheet | D-611's design point is 36% O2 at 56.5 kPa (design 75.0 kPa max, proof 112.5, ultimate 150.0); no 14.7 psia, 8.0 psia or 38% values |
| R07-54 | D-611 | Not on sheet | D-611's design point is 36% O2 at 56.5 kPa (design 75.0 kPa max, proof 112.5, ultimate 150.0); no 14.7 psia, 8.0 psia or 38% values |
| R07-55 | D-611 | Not on sheet | D-611's design point is 36% O2 at 56.5 kPa (design 75.0 kPa max, proof 112.5, ultimate 150.0); no 14.7 psia, 8.0 psia or 38% values |
| R07-56 | D-611 | Not on sheet | D-611's design point is 36% O2 at 56.5 kPa (design 75.0 kPa max, proof 112.5, ultimate 150.0); no 14.7 psia, 8.0 psia or 38% values |
| R07-57 | D-611 | Not on sheet | D-611's design point is 36% O2 at 56.5 kPa (design 75.0 kPa max, proof 112.5, ultimate 150.0); no 14.7 psia, 8.0 psia or 38% values |
| R07-58 | D-611 | Not on sheet | D-611's time-to-floor table is real but its values are 10 mm hole: about 440 / 2,250 / 34 min; 25 mm: 70 / 360 / 5.5; 100 mm: 4.5 / 22 / 0.35. Rows scale with volume and hole area as they should. The audit's 0.04 h, 0.5 h and 6.0 h are not on the sheet. See side check SC-1 for a separate question about this table |
| R07-59 | D-611 | Not on sheet | D-611's time-to-floor table is real but its values are 10 mm hole: about 440 / 2,250 / 34 min; 25 mm: 70 / 360 / 5.5; 100 mm: 4.5 / 22 / 0.35. Rows scale with volume and hole area as they should. The audit's 0.04 h, 0.5 h and 6.0 h are not on the sheet. See side check SC-1 for a separate question about this table |
| R07-60 | D-611 | Not on sheet | D-611's time-to-floor table is real but its values are 10 mm hole: about 440 / 2,250 / 34 min; 25 mm: 70 / 360 / 5.5; 100 mm: 4.5 / 22 / 0.35. Rows scale with volume and hole area as they should. The audit's 0.04 h, 0.5 h and 6.0 h are not on the sheet. See side check SC-1 for a separate question about this table |
| R07-61 | D-611 | Not on sheet | D-611 tests are TP-01 to TP-10 (for example TP-01 material flammability at 56.5 kPa and 37% O2); no E-043, E-044, E-046 or E-049 test rows |
| R07-62 | D-611 | Not on sheet | D-611 tests are TP-01 to TP-10 (for example TP-01 material flammability at 56.5 kPa and 37% O2); no E-043, E-044, E-046 or E-049 test rows |
| R07-63 | D-611 | Not on sheet | D-611 tests are TP-01 to TP-10 (for example TP-01 material flammability at 56.5 kPa and 37% O2); no E-043, E-044, E-046 or E-049 test rows |
| R07-64 | D-611 | Not on sheet | D-611 tests are TP-01 to TP-10 (for example TP-01 material flammability at 56.5 kPa and 37% O2); no E-043, E-044, E-046 or E-049 test rows |
| R07-65 | D-612 | Not on sheet | D-612 is for case A, 56.5 kPa and 34% O2: O2 alarms near 33.4 to 34.8%, CO2 in mmHg (alarm 2.00 to 2.35, trip 2.50 to 2.85, limit 3 mmHg for 1 h), no humidity, trace-contaminant, radiation or obscuration rows |
| R07-66 | D-612 | Not on sheet | D-612 is for case A, 56.5 kPa and 34% O2: O2 alarms near 33.4 to 34.8%, CO2 in mmHg (alarm 2.00 to 2.35, trip 2.50 to 2.85, limit 3 mmHg for 1 h), no humidity, trace-contaminant, radiation or obscuration rows |
| R07-67 | D-612 | Not on sheet | D-612 is for case A, 56.5 kPa and 34% O2: O2 alarms near 33.4 to 34.8%, CO2 in mmHg (alarm 2.00 to 2.35, trip 2.50 to 2.85, limit 3 mmHg for 1 h), no humidity, trace-contaminant, radiation or obscuration rows |
| R07-68 | D-612 | Not on sheet | D-612 is for case A, 56.5 kPa and 34% O2: O2 alarms near 33.4 to 34.8%, CO2 in mmHg (alarm 2.00 to 2.35, trip 2.50 to 2.85, limit 3 mmHg for 1 h), no humidity, trace-contaminant, radiation or obscuration rows |
| R07-69 | D-612 | Not on sheet | D-612 is for case A, 56.5 kPa and 34% O2: O2 alarms near 33.4 to 34.8%, CO2 in mmHg (alarm 2.00 to 2.35, trip 2.50 to 2.85, limit 3 mmHg for 1 h), no humidity, trace-contaminant, radiation or obscuration rows |
| R07-70 | D-612 | Not on sheet | D-612 is for case A, 56.5 kPa and 34% O2: O2 alarms near 33.4 to 34.8%, CO2 in mmHg (alarm 2.00 to 2.35, trip 2.50 to 2.85, limit 3 mmHg for 1 h), no humidity, trace-contaminant, radiation or obscuration rows |
| R07-71 | D-612 | Not on sheet | D-612 is for case A, 56.5 kPa and 34% O2: O2 alarms near 33.4 to 34.8%, CO2 in mmHg (alarm 2.00 to 2.35, trip 2.50 to 2.85, limit 3 mmHg for 1 h), no humidity, trace-contaminant, radiation or obscuration rows |
| R07-72 | D-612 | Not on sheet | D-612 is for case A, 56.5 kPa and 34% O2: O2 alarms near 33.4 to 34.8%, CO2 in mmHg (alarm 2.00 to 2.35, trip 2.50 to 2.85, limit 3 mmHg for 1 h), no humidity, trace-contaminant, radiation or obscuration rows |
| R07-73 | D-612 | Not on sheet | D-612 is for case A, 56.5 kPa and 34% O2: O2 alarms near 33.4 to 34.8%, CO2 in mmHg (alarm 2.00 to 2.35, trip 2.50 to 2.85, limit 3 mmHg for 1 h), no humidity, trace-contaminant, radiation or obscuration rows |
| R07-74 | D-620 | Not on sheet | D-620 uses fixed fine water mist with de-energize; D-611 bars CO2 or inert-gas discharge where crew wear filtering masks; no CO2 flooding, FC-C1, N2 or battery-agent quantities |
| R07-75 | D-620 | Not on sheet | D-620 uses fixed fine water mist with de-energize; D-611 bars CO2 or inert-gas discharge where crew wear filtering masks; no CO2 flooding, FC-C1, N2 or battery-agent quantities |
| R07-76 | D-620 | Not on sheet | D-620 uses fixed fine water mist with de-energize; D-611 bars CO2 or inert-gas discharge where crew wear filtering masks; no CO2 flooding, FC-C1, N2 or battery-agent quantities |
| R07-77 | D-620 | Not on sheet | D-620 uses fixed fine water mist with de-energize; D-611 bars CO2 or inert-gas discharge where crew wear filtering masks; no CO2 flooding, FC-C1, N2 or battery-agent quantities |
| R07-78 | D-620 | Not on sheet | D-620 uses fixed fine water mist with de-energize; D-611 bars CO2 or inert-gas discharge where crew wear filtering masks; no CO2 flooding, FC-C1, N2 or battery-agent quantities |
| R07-79 | D-620 | Not on sheet | D-620 uses fixed fine water mist with de-energize; D-611 bars CO2 or inert-gas discharge where crew wear filtering masks; no CO2 flooding, FC-C1, N2 or battery-agent quantities |
| R07-80 | D-620 | Not on sheet | D-620 uses fixed fine water mist with de-energize; D-611 bars CO2 or inert-gas discharge where crew wear filtering masks; no CO2 flooding, FC-C1, N2 or battery-agent quantities |
| R07-81 | D-620 | Correct as drawn | No claim to check |
| R07-82 | D-620 | Not on sheet | D-620 uses fixed fine water mist with de-energize; D-611 bars CO2 or inert-gas discharge where crew wear filtering masks; no CO2 flooding, FC-C1, N2 or battery-agent quantities |
| R07-83 | D-700 | Not on sheet | The 16 and 30 min limits are quoted correctly; the rows are not. D-700's egress table lists paths of 51.6 to 75.3 m and times of 9.2 to 10.0 min nominal, 19.7 to 20.5 min conservative, within the 16 and 30 min limits; note 1 says times include open-bay latency, safing and three hatch passages. No fire-size table |
| R07-84 | D-700 | Not on sheet | D-700's egress table lists paths of 51.6 to 75.3 m and times of 9.2 to 10.0 min nominal, 19.7 to 20.5 min conservative, within the 16 and 30 min limits; note 1 says times include open-bay latency, safing and three hatch passages. No fire-size table |
| R07-85 | D-700 | Not on sheet | D-700's egress table lists paths of 51.6 to 75.3 m and times of 9.2 to 10.0 min nominal, 19.7 to 20.5 min conservative, within the 16 and 30 min limits; note 1 says times include open-bay latency, safing and three hatch passages. No fire-size table |
| R07-86 | D-700 | Not on sheet | D-700's egress table lists paths of 51.6 to 75.3 m and times of 9.2 to 10.0 min nominal, 19.7 to 20.5 min conservative, within the 16 and 30 min limits; note 1 says times include open-bay latency, safing and three hatch passages. No fire-size table |
| R07-87 | D-700 | Not on sheet | D-700's egress table lists paths of 51.6 to 75.3 m and times of 9.2 to 10.0 min nominal, 19.7 to 20.5 min conservative, within the 16 and 30 min limits; note 1 says times include open-bay latency, safing and three hatch passages. No fire-size table |
| R07-88 | D-700 | Not on sheet | D-700's egress table lists paths of 51.6 to 75.3 m and times of 9.2 to 10.0 min nominal, 19.7 to 20.5 min conservative, within the 16 and 30 min limits; note 1 says times include open-bay latency, safing and three hatch passages. No fire-size table |
| R07-89 | D-700 | Not on sheet | D-700's egress table lists paths of 51.6 to 75.3 m and times of 9.2 to 10.0 min nominal, 19.7 to 20.5 min conservative, within the 16 and 30 min limits; note 1 says times include open-bay latency, safing and three hatch passages. No fire-size table |
| R07-90 | D-700 | Not on sheet | D-700's egress table lists paths of 51.6 to 75.3 m and times of 9.2 to 10.0 min nominal, 19.7 to 20.5 min conservative, within the 16 and 30 min limits; note 1 says times include open-bay latency, safing and three hatch passages. No fire-size table |
| R07-91 | D-700 | Not on sheet | D-700's egress table lists paths of 51.6 to 75.3 m and times of 9.2 to 10.0 min nominal, 19.7 to 20.5 min conservative, within the 16 and 30 min limits; note 1 says times include open-bay latency, safing and three hatch passages. No fire-size table |
| R07-92 | D-700 | Not on sheet | No HOL 125 spine air line value on D-700 |
| R07-93 | D-800 | Correct as drawn | Section A values 7.70, 6.94 and 5.09 m are on the sheet; rechecked, they imply an inside diameter of about 7.46 m, consistent with the shell |
| R07-94 | D-800 | Not on sheet | Section B vessel is 5.90 m (not 5.98) and the sheet says no upper tier: crown 4.07 m above floor, a tier needs 4.57 m. The audit's 4.97 m berth is not on the sheet |
| R07-95 | D-800 | Not on sheet | No 3.00 x 2.40 m section, 6-crew 78 m3 volume, 3.0 to 12.0 kW range or HOL 125 on D-800 (78 m3 is a spine segment on D-611) |
| R07-96 | D-800 | Not on sheet | No 3.00 x 2.40 m section, 6-crew 78 m3 volume, 3.0 to 12.0 kW range or HOL 125 on D-800 (78 m3 is a spine segment on D-611) |
| R07-97 | D-800 | Not on sheet | No 3.00 x 2.40 m section, 6-crew 78 m3 volume, 3.0 to 12.0 kW range or HOL 125 on D-800 (78 m3 is a spine segment on D-611) |
| R07-98 | D-800 | Not on sheet | No 3.00 x 2.40 m section, 6-crew 78 m3 volume, 3.0 to 12.0 kW range or HOL 125 on D-800 (78 m3 is a spine segment on D-611) |

## Cross-sheet items

| ID | Check |
|---|---|
| R07-XA | CO2 0.4% vs 2.5 to 3.5%: neither value is on D-610 or D-612 |
| R07-XB | O2 20.9%, 19.5%, 15%, 30 to 38%: none on the sheets; case A is 34% O2, design point 36% |
| R07-XC | 14.7 to 15.2 psia and 0.5 mmHg: not on the sheets; cabin is 56.5 kPa |
| R07-XD | Galley energy: the real sheets agree, D-511 11.8 kWh per sol and D-512 0.48 kW average over a 24.66 h sol (11.8 kWh) |
| R07-XE | Egress speeds: the 9 m and fire-size rows are not on D-700; its real paths are 51.6 to 75.3 m with stated hatch and safing time |
| R07-XF | Leak rate vs hole: the audit's values are not on D-610 or D-611; see SC-1 |
| R07-XG | No radiation set points on D-612 |
| R07-XH | No CO2 suppression on D-620 |
| R07-XI | D-501 has no urine, BR-C1 wet/dry or HTC-C1 rows |
| R07-XJ | No walk-in chiller on D-510 |
| R07-XK | No kVA totals on D-512; its kW total checks (28.7) |

## Maturity

- The count of findings whose quoted values are not on the sheet is scripted, controlled and rerun on Rev EB: level 3, recomputed.
- Each hand classification is my judgement: level 2, sourced to the sheet text. It is open to human review.
- No level is called validated.

## Files

- **R07/inputs:** both pasted copies.
- **Preregistration and frozen inputs:** prereg_R07.md, quoted_values_R07.json, match_R07.py, FROZEN_HASHES_R07.txt.
- **Matcher results:** match_EA.json, match_EB.json.
- **Extracted sheet text:** text_revEA_*.txt.
- **Register:** build_register_R07.py, register_R07.json, register_R07.csv.
- **SC-1 estimate:** floor_check_R07.py, floor_check_R07.json.
