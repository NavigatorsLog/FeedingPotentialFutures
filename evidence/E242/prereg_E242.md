# E-242 preregistration: the drain-down nitrogen release as a hazard (DR-92, OI-303)

AI safety gate not passed; human review required (DR-25). Written by Claude [CL] on 2026-12-03, before e242_run.py was run.

Plain-language summary: since DR-92, each drain tank vents the nitrogen that pushed the water out straight into the growth room. E-239 showed the whole room's air barely changes. That is not the same as "safe": right at the vent the gas is nearly pure nitrogen, and the release happens when the room has lost power, so its fans are off and the gas does not mix. This step measures the release against NASA's own oxygen limits, sizes the zone around the vent where the air is unsafe to breathe, and writes the hazard-register entry with its controls.

What is already known (disclosed): E-239 found room O2 34.0% to 33.87% with full mixing. I also know before running that the gas leaving the vent is close to 100% nitrogen, so a person breathing at the outlet is in danger whatever the numbers say. The run measures how large that zone is and how the whole room compares with NASA's limits; it does not decide whether a local hazard exists.

Instrument (frozen in FROZEN_HASHES_E242.txt): e242_run.py, an ideal-gas dilution model. Inputs: E-196 (0.32 kg N2 per half loop, two half loops per room, all of it assumed to leave through the vent; push +50 kPa); E-239 (smallest room 251.4 m3); DR-20 (56.5 kPa, 34% O2). Assumptions fixed now [CL]: cabin 295 K; nitrogen leaves the tank at 275 K (it has just pushed 2 degC water); the vent puff spreads as a well-mixed half-sphere on the floor or a wall (a crude bound: a real minute-long release dilutes more, but a cold, slightly heavier gas with no fans can also pool, so the radius is a planning value, not a guarantee).

Yardsticks (inspired oxygen, PIO2 = (PB - 47 mmHg) x FIO2):
- 128.1 mmHg: the cabin as designed (56.5 kPa, 34%).
- 127 mmHg: NASA-STD-3001 Vol 2 mild-hypoxia lower limit (Rev B table; accepted for 1 week at publication; the 2023 brief says exploration durations at 127 mmHg need a health monitoring and mitigation plan). SRC to be added.
- 122 mmHg: NASA's current absolute lower limit of the minimum hypoxia range (1-hour time-weighted average), OCHMO-TB-003 (2023).
- 79 mmHg: this project's impairment planning value (ordinary air at cabin pressure, about 4,600 m; C-354, C-356).

Decision rules:
- R1 whole room: with both half loops of the smallest room vented and fully mixed (no air control), PIO2 stays at or above 122 mmHg. Also reported against 127 mmHg (reported, not pass or fail).
- R2 sensitivity (reported): the lowest habitat O2 fraction at which R1 still passes after the release.
- R3 vent zone (sizing, reported): for one half loop, the half-sphere radius inside which PIO2 is below 122 mmHg and below 79 mmHg. The control written into the register must keep every crew breathing position outside the 122 mmHg radius, or route the vent where no one breathes.
- R4 classification, fixed now: the entry is Critical [CL] (a person can be harmed at the outlet) unless R3's 79 mmHg radius is under 0.1 m, in which case Marginal. Whole-room failure of R1 would make it Catastrophic and stop the design (DR-92 reopened).
Controls (a failed control makes the run VOID):
- C1 decoy: the same release into 1 m3 must fail R1.
- C2 recomputing E-239 at 295 K must give its unrounded result, 33.866% O2, within 0.001 point.
- C3 known answer: sea-level air (760 mmHg, 20.95%) must give 149.4 to 149.8 mmHg (OCHMO-TB-003's example 149.7).
Reported either way.
