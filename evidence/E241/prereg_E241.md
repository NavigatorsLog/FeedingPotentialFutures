# E-241 preregistration: trace the last OI-308 slip (commons power) and restate

AI safety gate not passed; human review required (DR-25). Written by Claude [CL] on 2026-12-03 after reading the records named below and before e241_run.py was run.

Plain-language summary: E-240 carried one slip as a range because the record did not show whether 1.65 kW of commons load was charged anywhere. I traced it: the commons load (4.92 kW, E-049) is the galley (3.27 kW), the residue loop (1.29 kW) and the mushroom unit (0.36 kW). The galley power is charged in the kitchen line and the residue loop's power is charged in the biomass-loop line (E-021 case C nominal, 2.19 kW). So DR-61's removal was right for those, but the loop line still charges its other 0.90 kW at the power factor after the fixed fleet replaced power charges, and the mushroom unit's 0.36 kW is not found in any line.

Disclosure: I worked out the sign and rough size while tracing (a small reduction).

Correction (fixed now), replacing E-240's item 2 (0 to +1.65 kW):
- remove the loop line's power charge on (2.187 - 1.29) kW at 76 / 87 kg/kWe;
- add back 0 to 0.36 kW (mushroom unit, not traced) at 76 / 87 kg/kWe.

Rules: R1 the restated range = E-240's range with item 2 replaced as above (known errors fixed whatever their size). C1 the loop line's kW recomputed from E-021's results (power part / (P + T)) must be 2.187 kW within 0.01. C2 with item 2 set back to E-240's bracket the script must reproduce E-240's range within 0.001 t. If a control fails, the run is VOID. Reported either way.
