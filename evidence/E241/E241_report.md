# E-241 report: tracing the last commons-power slip (OI-308) and restating

AI safety gate not passed; human review required (DR-25). Desk trace by Claude [CL], 2026-12-03. Maturity 1.

## Plain-language summary

E-240 carried one slip as a range because it was unclear whether 1.65 kW of commons load was charged anywhere. I traced it through the records:
- The commons load (4.92 kW) is the galley (3.27 kW), the residue loop (1.29 kW) and the mushroom unit (0.36 kW) (E-049).
- The galley is charged in the kitchen line, and the residue loop in the biomass-loop line. The loop line actually charges 2.19 kW, because it also includes the oxygen make-up unit.
- So the reactor-fleet step was right to remove those charges. But the loop line still carries about 0.9 kW at the per-kW power rate, which the fixed fleet already covers. That is a small overcount.
- Only the mushroom unit (0.36 kW) is not found in any line.

The fix takes 0.04 to 0.07 t off on the Moon (0.05 to 0.08 t on Mars) instead of E-240's 0 to +0.13 t. **Restated range: Moon 207.0 to 208.6 t, Mars 215.7 to 217.3 t** (E-240: 207.1 to 208.7 / 215.8 to 217.4). OI-308 is closed. The mushroom unit's 0 to 0.03 t stays inside the range.

## Checks

- C1: the loop line's charged power, recomputed from E-021's own results, is 2.187 kW as the preregistration said. Pass.
- C2: with the old bracket put back, the script returns E-240's range. Pass, but this is only an arithmetic consistency check, not an independent test.
- Disclosed: I knew the sign and rough size of the fix while tracing.

## Limits

- The mushroom unit's power is not traced to any line. It is carried as 0 to 0.36 kW (0 to 0.03 t).
- These are desk values. The range still rests on E-233, E-238 and E-239 brackets, and spares are still on Rev P.
