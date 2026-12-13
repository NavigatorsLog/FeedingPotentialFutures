# E-400 report: tray root-zone specification (OI-529)

AI safety gate not yet passed; human review required (DR-25).

Date: 2026-12-13. Decision: DR-133. Preregistration: prereg_E400.md, frozen with inputs_E400.json and run_E400.py in FROZEN_E400.txt before the run. Deliverable: Tray_root_zone_spec_v1.md.

## In plain language
- Every crop now has a written root zone for the 0.55 × 0.60 m tray. Five follow a method someone grew to harvest; dry bean, kale and pepper need a grow test or a better source.
- The potato tray is at least 18 kg loaded before its stems and roots, so it probably breaks the 20 kg limit.
- Thin-film trays hold little water: 9 to 13 L per lit m2 counting the tank, against the 50 L the freeze models assumed. With the real water a dark Moon module reaches 5 °C in 22 to 90 hours (target 100), and a Mars module in under 2 hours. That turned a pass into a fail, so the drawings were redone (Rev FJ) and a hold opened (HOLD 166, OI-530).

## Results against the rules
| Rule | Outcome |
|---|---|
| R1 fit | PASS: every layout fits 0.55 m; depths 0.10 m (flat trays) and 0.15 m (channels). Tier clearance not on record (OI-533) |
| R2 mass | PASS on the lower bound, but white potato is 18.1 kg (19.1 kg with a 3 kg tray body), flagged over 16 kg (OI-531) |
| R3 backing | FAIL: dry bean, kale and pepper are partial; kale's 18 plants/m2 is outside its source band (OI-532) |
| R4 area | PASS: 1,080 trays cover 355.3 m2 with 1.1 m2 spare |
| R5 flow | PASS: 5.2 to 5.9 L/s per room needs 0.5 to 0.6 kW at 50 kPa (1.0 to 1.2 kW at 100 kPa), within the 2.14 kW duty |
| R6 water | FAIL: 2.6 to 5.5 L/m2 in the trays, 9.3 to 13.2 L per lit m2 per room with the full tank, against 50 |
| R7 rerun | Moon hold 105 to 316 h becomes 22 to 90 h (pass to fail); Mars 50 mm aerogel 6.7 h becomes 1.4 to 1.9 h; shell loss allowed for 100 h falls from 1.6 to 0.3 to 0.5 W/m2; E-064's tray-water bridge 2.5 h becomes 0.5 to 0.7 h |
| R8 gravity | Film depth 0.8 mm (Earth, flat tray) to 2.1 mm (Moon, channel) at 2%; about a quarter deeper at 1% |

Controls: C1 density identity, C2 film mass balance, C3 laminar films, C4 the sandbox freeze model reproduces E-376 exactly at 50 L/m2. All pass. Decoy: potato in 5 cm of standing solution was rejected by R3 (SRC-182), though its water alone would have passed R6.

## What changed elsewhere
- **Drawings Rev FJ (DR-116):** D-400's freeze note and D-330's heat-sink note carry the new values; HOLD 166 added. Checker D1 to D20 all 0.
- **Catalog:** OI-88 answered (the hold-up question it asked in November); OI-529 closed; OI-138 and OI-519 updated; OI-530 to OI-533 opened; C-335 annotated; C-381 added; SRC-181 to SRC-192 added.
- **Not changed:** E-064, E-068, E-376 and E-380 keep their records; their 50 L/m2 results are superseded by this report where they concern hold times.

## Limits
Mass is a lower bound. The tray body mass is a planning value with no source. Plants per tray, the flow per flat tray, the pump head and efficiency are Claude's choices [CL]. Film depth is the smooth laminar value; a root mat holds more water, but not the 35 to 40 L/m2 needed to close the gap. The tank is counted full, the best case.

## Note on how this was missed
OI-88 had asked since November whether the system holds 50 L/m2, and C-268 flagged the BioSim figure as a simulation setting, not a design value. E-064 and E-068 used it anyway as a lower bound on heat capacity. It was a lower bound only for BioSim's trays.
