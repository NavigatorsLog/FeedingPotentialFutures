# E-286 development log

AI safety gate not passed; human review required (DR-25).

1. Runner built from E-285 (same functions); arms H (scale 1.0) and M (scale 0.9123), both A1 (no lead). Nothing else changed; no dev run needed, because the scale path was already checked in E-285 (3,617.16 and 3,134.27 against need).
2. Prediction computed from E-285 D1 r1 (533 kg x 3,300 kcal/kg = 1.76 million kcal; / (15 x 514) = 228 kcal; break-even about 3,362).
3. Preregistration frozen; six runs launched.
4. The parent runner process was stopped after 4 of 6 runs (H r1 to r3 and M r1 complete; M r2 and M r3 logs stopped at 17:56). Reran M r2 and M r3 with the frozen script in worker mode (same ports and arguments the parent would have used), then ran analyse_e286.py: the analysis section of run_e286.py copied verbatim, with the jobs list without the scale column. No rule, input or code path changed.
