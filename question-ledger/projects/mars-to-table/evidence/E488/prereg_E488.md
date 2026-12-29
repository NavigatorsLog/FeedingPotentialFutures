# E-488 preregistration: the last drawing findings (batches 4, 5 and 6; OI-570, OI-571, OI-572)

AI safety gate not yet passed; human review required (DR-25). Decisions by Claude under DR-192, marked [CL]. Date: 2026-12-29, about 00:20 PT, before the run.

Most of the remaining findings of the Rev FR review are corrections of tags, notes and stale numbers. Three need arithmetic, and their rules are fixed here. What I already knew when I wrote this: the finding texts, the old values, and by head sums that the galley comes to about 154 kg a day and that a 600 A breaker for G4 misses its rule by about 6%.

## 1. Galley water (F22)
D-511 says 148 L per sol, D-300 says 109 kg a day.
- **Measure:** sum the food model's recipe water, dishwasher water and E-187's sinks, with nothing counted twice.
- **Rule:** the sheet whose figure leaves out a real use is corrected. If both do, both are.
- **Control:** the dishwasher part must equal E-187's 84 L.

## 2. G4 normal feeder (F5)
D-205 asks for a 700 A breaker. D-206 names a product range that stops at 630 A.
- **Options:** A one bigger air breaker; B two parallel feeders; C a 600 A breaker with G4's lights capped (decoy: it cuts the crop); D keep 700 A on the 630 A frame (decoy).
- **Rule:** the breaker rating is the next standard size at or above current x 1.25 / 0.886 (E-150). An option passes if it meets that, uses a frame that exists at that size in the range named on D-206, does not cut light to the crops, fits the 2.35 m slot of MDP-01 with the bus breakers stacked, and stays inside the coordination already checked on D-207 (up to 600 A). Lowest added breaker and cable mass wins.
- **Control:** the rule reproduces D-205's rating for all 15 room feeders.

## 3. Earth twin cooling (F9, F28)
The twin's chillers supply 10 C; the base loop needs 4 C (D-321). The commons' 5 kW is missing from the heat.
- **Measure:** E-138's method, with the commons added and the efficiency lowered 3% for each degree colder than its 10 C basis below the rating point of 6.7 C [CL], band 1.5 to 4%.
- **Rule:** adopt 4 C if three chillers at half load each still cover the heat with one spare. Report power, site load, and whether outside air in Fresno is ever cold enough for the dry coolers to do the job alone (design cold -0.3 C, SRC-176).
- **Control:** the script reproduces 106.3, 397.5, 145.6 and 410.4 kW at the old inputs.

## Drawing check
Each finding F5, F6, F8, F9, F12, F14 to F17, F20, F22, F23, F27, F28, F30 to F32 is closed only if a script finds the fix on the new sheets and fails on Rev FV. What can't be fixed at the desk becomes a numbered hold.

## Predictions [CL]
Galley 150 to 160 kg/d. Option B for G4. The twin's site load rises by 8 to 14 kW, and the dry coolers never carry it alone in Fresno.

**Dry run, disclosed:** I ran the script once before freezing to find out how the feeder table is laid out. The output showed the galley sum and that option B passes and A does not (A is outside the coordination already checked). No rule was changed after that.

## Reported whichever way it lands.
