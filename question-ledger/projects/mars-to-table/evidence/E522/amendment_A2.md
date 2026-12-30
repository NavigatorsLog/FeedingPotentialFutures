# E-522 amendment A2 (2026-12-29 15:39 PT)
AI safety gate not yet passed; human review required (DR-25). Written after the first run (kept as results_room_o2_E522_first_run.json).

**The control failed as frozen.** A steady day gave a rise of 0.33 point, not 0.50. Cause: my balance counts the room air that new oxygen pushes out (each mole made leaves as a mole of room air, because the CO2 used is topped up by the valve); E-166 left that out. 0.50 x (1 - 0.342) = 0.329, exactly the gap.
- The tool now runs both ways. With E-166's simpler balance the control must give 0.50 within 0.02.
- Both are reported. A flow is accepted only if it passes on the simpler, harder balance; limits and cases are unchanged.
- One more thing seen in the first run: G1 and G2, which grow no wheat, go past 34.7% too, because E-166 used the day's average and the crops make all their oxygen in 12 to 18 lit hours. That is a fault in the present design whichever wheat rate is right.
- Added check: the corridor duct carries 1,164 m3/h. Meals take 670 and the night boost 450 (never both, D-310). Room flows must fit in 1,164 - 670 = 494 m3/h.
