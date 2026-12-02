# E-231: corrected P10 restatement of the mass totals (replaces E-230)

AI safety gate not passed; human review required (DR-25). 2026-12-02. Desk restatement, maturity 1.

**Plain-language summary.** E-230 got the new mass totals about 1 t too high, and a blind reviewer caught why. It started from an old version of the mass chain, and it kept charging for the extra crop power twice. Corrected, the Moon base on the current crop plan (P10) is about 204.8 t of launch-equivalent mass. That is up 3.6 t (1.8%) from the last published P9 total of 201.2 t (E-181). Mars is about 213.4 t, up 4.4 t (2.1%) from 209.1 t. All checks passed (PASS). E-230 is struck and points here.

**What was wrong in E-230 (from review P079, checked against the record).**
1. **Old starting point.** It started from E-157 (201.0 / 208.6 t). The chain had since been updated by E-158 through E-181: switchboards built from parts, converters, enclosures and panels. That chain ends at 201.2 / 209.1 t (Rev CX).
2. **Power charged twice.** DR-61 swaps the per-kilowatt power charge (76 kg/kW on the Moon, 87 on Mars) for the fixed 44 t reactor fleet. E-230 removed that charge only for the P9 design power (267.8 kW). The extra 15.7 kW of P10 was still charged on top of the fleet.

**Preregistration.** prereg_E231.md and e231_run.py, hashed in FROZEN_HASHES_E231.txt. Disclosed: I expected about 204 to 205 t from the review before running.

**Checks.**
- C1: the starting totals read from E-181's results are 201.2 and 209.1 t, as published (pass).
- C2: the same steps applied to E-230's old start, without the fix, give 205.8 and 214.4 t, against E-230's published 205.8 and 214.3 (pass, within 0.1 t).
- Decoy: the 50%-grown option comes out below the start, at 198.0 and 205.5 t (pass).

| Line (t) | Moon | Mars |
|---|---|---|
| Last published P9 total (E-181, Rev CX) | 201.17 | 209.07 |
| Base system on P10 minus P9 (E-213) | +4.83 | +5.72 |
| Old volume credit, scaled by growing area | -0.53 | -0.53 |
| Rooms lengthened 0.13 m (E-214) | +0.33 | +0.33 |
| Habitat and thermal losses, scaled by design power | +0.17 | +0.24 |
| DR-61 power-share removal on the extra kW (the fix) | -1.21 | -1.39 |
| **P10 total** | **204.8** | **213.4** |

**Verdict: PASS.**

**Still not counted [CL].** Hardware added after E-181 was never costed into the chain: the mill purge loop (E-189), the thermal oxidation step (E-194), the standby condensate pumps (DR-79), the residue dryer (E-203) and others. The true total is somewhat higher by an unknown amount. Listing those lines is part of OI-270's line-by-line register. DR-91's Earth food margin sits outside the ESM boundary (the reviewer confirmed this), at about 369 kg per Moon flight.

**Limits.**
- Converters and battery packs are still stand-ins (HOLD 135).
- Losses are scaled linearly with power, which slightly understates them.
- Desk restatement only.
