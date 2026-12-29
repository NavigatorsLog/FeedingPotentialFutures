# E-486 preregistration: freeze-protection water per room on the refitted crop plan (OI-592)

AI safety gate not yet passed; human review required (DR-25). Decision by Claude under DR-192, marked [CL] where it is a choice.

Date: 2026-12-28, late evening PT. Written before the run.

## Why
E-485 moved the crops into the rooms as they are now drawn. The water added to keep a room from freezing (E-401, DR-134) is still sized on the first plan's lit areas.

While preparing this I saw a second problem, disclosed here because it is known before the run: E-401 gave every room the same tray water, the average over the whole base. All the white potatoes, whose trays hold the most water, are in G1. A wheat-only room holds much less than the average, on the first plan as well as the refitted one.

I also did one sum in my head before writing this: G4 on its new area with the old average tray water needs about 3,650 L. The per-room answer has not been computed.

## Question
How much water must be added to each room so that it holds 50 L per lit m2 counting its own trays and its nutrient tank, and does the water now on the record still protect each refitted room?

## What we measure with (fixed before running)
- Lit area of each crop in each room: the refitted rooms' growth floor per crop, scaled so each crop's total equals its lit area in E-400. Each room must then equal the lit area E-485 gives.
- Tray water per crop: E-400's low case for sizing, high case reported.
- Nutrient tank full (595 L), as E-400 and E-401. A tank-empty line is reported, not judged [CL].
- Freeze formula: E-401's, on the current room (E-376).

## Decision rules
- **R1:** PASS if the water now on the record (3,461 / 3,597 / 3,597 / 3,077 L) still holds every refitted room above 5 C for at least 100 h on the Moon at three times the lab blanket flux, each room counted with its own low-case trays.
- **R2:** PASS if the resized water does the same. It should by design; a FAIL means the 50 L/m2 rule itself is not enough.
- **R3:** PASS if the resized water takes at most 10% of the space under any room's floor.
- **Adoption [CL]:** if R2 and R3 pass and every control passes, the resized numbers replace E-401's per-room water on the record, whether R1 passes or fails. If R1 fails, the old numbers are struck as wrong, not as out of date.
- **Report:** what the first plan's rooms really held with their own trays; total water and tank mass; Mars hold at 50 mm; the tank-empty line.

## Controls
- **C1:** the formula reproduces E-401's holds for all four first-plan rooms, Moon and Mars, to 0.05 h.
- **C2:** the crop areas reproduce E-400's base-wide tray water, low and high, to 0.001 L/m2.
- **C3:** room lit areas from the crops equal E-485's to 0.01 m2, and the tray water of the rooms adds up to the base total.
- **Decoy:** the potato trays credited to G4 instead of G1. C3's room check must reject it.

If a control fails the results are reported and not used.

## Predictions [CL]
- R1 fails nowhere: G4 grew by 12 lit m2, but its fixed water still gives more than 100 h. Confidence 55%.
- G4 needs the most added water of the four rooms.
- Total added water ends between 14.0 and 15.0 t (E-401: 13.7 t).

## Reported whichever way it lands.
