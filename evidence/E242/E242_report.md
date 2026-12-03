# E-242 report: the drain-down nitrogen release as a hazard (DR-92, OI-303)

AI safety gate not passed; human review required (DR-25). Desk analysis by Claude [CL], 2026-12-03. **Verdict: VOID** (one control set wrong; see below). The numbers were then confirmed by an independent blind recompute (E-243).

## Plain-language summary

Since DR-92, each drain tank vents its pushing nitrogen into the growth room. The question here: is that only a whole-room number, or a hazard to a person?

- **Whole room:** fine. With both half loops of the smallest room vented and no fans, the inspired oxygen falls from 128.1 to 127.6 mmHg. That is above NASA's absolute 122 mmHg floor and still just above its 127 mmHg mild-hypoxia line. In altitude terms, the room goes from about 1,190 m to about 1,220 m.
- **At the vent:** not fine. The release happens when the room has lost power, so the fans are off. The gas leaving the vent is close to pure nitrogen. If one half loop's puff stays in a half-sphere around the outlet, the air is:
  - below the project's 79 mmHg impairment value within about **0.8 m**;
  - below NASA's 122 mmHg floor within about **1.7 m**;
  - below 127 mmHg within about **2.9 m**.
- **So the register entry is Critical [CL]** (fixed in advance: Critical unless the 79 mmHg zone is under 0.1 m). It is controllable: put the vent outlet where nobody breathes, and give the room a rule for entry after a power loss.
- **Something bigger, noted for the habitat:** the cabin as designed (56.5 kPa, 34%) sits only 1.1 mmHg above NASA's mild-hypoxia line. Any gas the food system adds or any oxygen it draws counts against that sliver. Logged as new open item OI-309.

## What was frozen

prereg_E242.md and e242_run.py (FROZEN_HASHES_E242.txt). Inputs: E-196 (0.32 kg N2 per half loop, two per room), E-239 (smallest room 251.4 m3), DR-20 (56.5 kPa, 34%). My assumptions: cabin 295 K; gas leaves at 275 K; the puff mixes as a half-sphere. Yardsticks: NASA-STD-3001 Vol 2 (127 mmHg mild-hypoxia lower limit, Rev B table, SRC-173; 122 mmHg absolute 1-hour floor, OCHMO-TB-003 2023, SRC-172) and this project's 79 mmHg impairment value (C-354, C-356).

## Results

| Rule | Result |
|---|---|
| R1 whole room at or above 122 mmHg | PASS: 127.60 mmHg (O2 33.866%); also above 127 |
| R2 lowest starting O2 that still passes R1 | 32.51% |
| R3 vent zone, one half loop (0.462 m3 of N2) | below 127 mmHg within 2.95 m; below 122 within 1.67 m; below 79 within 0.83 m |
| R4 class | Critical [CL] |
| C1 decoy (1 m3) must fail | fails, as it should |
| C2 reproduce E-239's unrounded 33.866% | 33.8663, pass |
| C3 sea-level known answer 149.4 to 149.8 mmHg | **149.37, FAIL** |

**Why VOID:** C3 was my own setting error. NASA's sea-level example (149.7 mmHg) uses 21% oxygen; I wrote the check with 20.95%, which gives 149.37. The physics is unaffected, but the rule says a failed control voids the run, so every number above is post hoc until checked again. E-243 did that check.

Lesson (third control slip after E-234 and E-238): when a control copies a published known answer, copy the published inputs too.

## The hazard entry (draft G216, Addendum A1)

- **Hazard:** a person breathes near-pure nitrogen at a drain-tank vent during or just after a drain-down.
- **Cause:** a room power loss lets the coolant cool to 2 degC, so FPV-CW-Gn opens and CYL-N2-Gn pushes the water into TK-DB-Gn. About 0.46 m3 of cold nitrogen per half loop then leaves the open tank vent. The fans are off, so it does not mix. Crew are likely to enter that room to recover it.
- **Proposed controls [CL]:**
  1. Route each tank vent to an outlet at least 1.7 m from any work or walk position, preferably at the room's return-air inlet above the canopy. Never at head height in an aisle. Not yet drawn (D-321 Detail A).
  2. Entry rule after a room power loss or drain-down: carry a portable O2 monitor, don't work at the drain tanks alone, and restore ventilation before working there.
  3. Label each tank and vent.
  4. TP-13 adds oxygen readings at 0.5, 1 and 2 m from the vent during blow-through. It also watches for coolant spray from the open tank when the gas follows the water out.
  5. Open question: do the room O2 analyzers (AT-Gn-108, -143, -144) stay powered through a room power loss?
- **G210 corrected:** its line "asphyxiation negligible" holds for the whole room only, not at the vent.

## Limits

- The half-sphere puff is a crude planning model. A real release lasts about a minute and dilutes more. But cold nitrogen (about 2% denser than cabin air at these temperatures) can pool near the floor with no fans. Only a test can settle the zone (TP-13).
- I assumed all 0.32 kg leaves through the vent; some stays in the bottle and loop.
- PIO2 is taken at constant cabin pressure. In a sealed room the pressure rises 0.4%, which slightly offsets the dip. Constant pressure is the conservative reading.
- How long the nitrogen lingers with no fans is not computed.
- These are desk values only, with no test and no human review.
