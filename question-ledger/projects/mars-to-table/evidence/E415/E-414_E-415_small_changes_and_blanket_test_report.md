# E-414 and E-415: grow tests for four small changes (TP-32), the blanket workmanship test (TP-33), and the OI-534 choices

AI safety gate not yet passed; human review required (DR-25).

Date 2026-12-17. Decision DR-144. Open items OI-544, OI-534 (HOLD 167). Release 2026-12-17-RevFM-E-415 (drawings unchanged at Rev FM).

## Plain-language summary
- **TP-32 is written.** It is one procedure with four grow tests:
  - wheat on seed mats;
  - kale harvested once;
  - pepper not pruned;
  - sweet potato cuttings stuck straight into the growing tray.

  Each test uses 12 pairs of trays. One tray of each pair gets the change and the other is grown the way the design does it now. Yield is weighed blind and every task is timed, with the same adopt and reject rule as TP-31. Together the four changes would save about 7.0 hours a week if they hold up.
- **Two things set the order:**
  - Sweet potato is 57% of the "skip the nursery" saving, because its slips take 3.5 minutes each to move, so it is the crop tested.
  - The kale test runs only if TP-31 does not already replace kale with sweet potato tips.
- **TP-33 is written** (the blanket test for OI-534). It measures the same insulation blanket laid as in the lab and fitted the way the base would fit it, on the same instrument. The result is their ratio: the design assumes 3 times the lab leak and hopes for 2. A decoy with a known extra leak checks that the instrument can see the difference.
- **Two choices remain under OI-534 and are Christopher's:** where the thermal-mass water sits, and how thick the Mars aerogel is. The options are below.

## TP-32 (E-414)
| Module | Change vs the design | Primary yield | Extra |
|---|---|---|---|
| W | Pre-seeded cellulose mat (264 seeds) vs hand sowing | Grain dry mass per tray, 90-day cycle | Day-14 stand count (decoy tray of 200 seeds); sowing must be 5 min a tray or less; mat mass reported for the stay; solution flow under the mat checked |
| K | One whole harvest at day 85 vs 4 leaf cuts | Edible leaf fresh mass per tray | Runs only if TP-31 does not reach ADOPT |
| P | No pruning vs 2 prunings | Ripe fruit fresh mass per tray | Plant size against the tier clearance (OI-533) |
| D | Sweet potato cuttings stuck into the growing tray vs 21 days in a nursery first | Root dry mass after 85 days in the growing tray, so food per tray-day | Losses, crew minutes |

The common rule, with ratio = changed / design per pair:
- **ADOPT:** mean ratio at least 0.95 and its lower bound at least 0.90.
- **ADOPT WITH OFFSET:** lower bound 0.80 to 0.90, where the time saved is weighed against the food lost.
- **REJECT:** mean ratio below 0.85.
- **NOT SHOWN:** anything else; 6 more pairs once.

The arithmetic check reproduces E-408's 1.39 h a week of transplanting, and sweet potato's 57% share of it.

## TP-33 (E-415)
- **Instrument:** liquid-nitrogen boil-off calorimetry by ASTM C1774. That guide reports heat flow directly from the boil-off rate and the heat of vaporization, and notes that multilayer insulation varies from specimen to specimen with how it is built.
- **Units and checks:**
  - 3 fittings or more by 2 or more fitters, against a lab-laid reference measured at the start and the end (they must agree within 10%);
  - a decoy strut penetration that must raise the leak by at least 0.3 W;
  - blind reading of the boil-off logs.
- **Rule** (ratio upper bound):
  - 2.0 or less: the 2x target is met;
  - mean 2.0 to 3.0: the 3x basis is confirmed;
  - mean above 3.0: worse than the basis, which reopens OI-530;
  - anything else, or a failed decoy: NOT SHOWN.
- **Gate:** the calorimeter. Option A is to build or buy one. Option B is a partner cryogenic laboratory; NASA Kennedy's Cryogenics Test Laboratory runs this kind of test on its CS-100 calorimeter. Contacting a lab is outreach, which is on hold (DR-108).

## OI-534: the two remaining choices
**Where the thermal-mass water sits (Moon; on Mars neither placement couples, E-401):**

| Option | What it means | For | Against |
|---|---|---|---|
| P1 under the floor | Panels under the floor plate | Simplest; uses 2.1% of the space under the floor | Couples on the Moon only if TP-33 meets 2x (2.4 K, inside the 3 K limit; 3.6 K at 3x fails) |
| P2 wall jacket | Jacket on the inner wall | Couples on the Moon either way (0.75 K and 0.5 K) | A bigger change to the vessel |
| P1 with P2 as fallback [CL] | Draw P1 now; switch to P2 only if TP-33 does not meet 2x | Keeps the vessel simple if the blanket test passes | A late redesign if it fails |

**Mars aerogel (the power-free heater stays the Mars answer either way, E-401):**

| Option | Unpowered hold | Net added mass per base |
|---|---|---|
| 50 mm (now) [CL] | 6.7 to 7.7 h | 0 |
| 75 mm | 10.1 to 11.5 h | 4.6 to 5.0 t |
| 100 mm | 13.5 to 15.3 h | 9.8 to 10.4 t |

My recommendation [CL]: P1 with P2 as fallback, and keep 50 mm unless the power-free heater's own proof (OI-138, OI-143) fails.

## Limits
- Both are procedures, not results.
- Thresholds, pair counts and boundary temperature are Claude's choices [CL] (inputs_E414.json, inputs_E415.json).
- TP-33's ratio is assumed to carry over to the lunar night sink.

## Sources
- E-068, E-401, E-407, E-408; SRC-193; SRC-206.
- New: SRC-212 ASTM C1774-24 (store.astm.org/c1774-24.html); SRC-213 NASA KSC CS-100 boil-off calorimeter note (NTRS 20250005690).
