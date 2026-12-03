# E-239 preregistration: vented drain tanks (DR-92), room atmosphere check and new M-13 range

AI safety gate not passed; human review required (DR-25). Written by Claude [CL] on 2026-12-03 after Christopher chose venting (DR-92) and before e239_run.py was run.

Plain-language summary: Christopher chose open drain tanks that vent the pushing nitrogen into the growth room. This step checks that the nitrogen does not upset the room's air, and re-weighs the freeze-protection line with open tanks.

Instrument (frozen in FROZEN_HASHES_E239.txt): e239_run.py; inputs from E-196 (0.32 kg N2 per half loop, two half loops per room, 2.6 L bottles, drain tanks 159 L G1 and G2, 246 L G3 and G4), DR-20 (56.5 kPa, 34% O2), E-213 P10 growth volume 1,280.5 m3, E-238 vendor data (open stainless tanks 0.20 to 0.33 kg/L, SRC-168 and SRC-167; composite bottles 0.5 to 0.7 kg/L).

Assumptions fixed now [CL]: room air at 295 K; the smallest room gets its share of the growth volume in proportion to its drain-tank size (251 m3); both half loops of that room drain at once; no gas is removed by the room's air control during the event.

Decision rules:
- R1 after both half loops drain, room O2 stays at or above 33.0% and total pressure rises by less than 1%.
- R2 report the new M-13 range with open tanks and the new added-after-E-181 range and totals (E-238 brackets for everything else).
- R3 the published range is updated only if either end moves more than 0.5 t from E-233's (the same rule as E-238).
Controls:
- C1 decoy: the same release into a 1 m3 space must fail R1.
- C2 the M-13 range recomputed with E-238's pressure-vessel factor (0.9 kg/L) must reproduce E-238's M-13 high end (1,515.1 kg) within 0.1 kg.
If a control fails, the run is VOID. Reported either way.
