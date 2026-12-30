# E-521 amendment A1 (2026-12-29 15:33 PT)
AI safety gate not yet passed; human review required (DR-25). Written after the first run (kept as results_E521_first_run.json), before the runs named here.

**What the first run said**
- C1 passes by day in all four rooms. **C1 fails at night in G3 and G4**: the model gives 50 to 55% humidity where the sheet says 75%. The night case used the design load (53 and 61 kW), which is an upper bound for wiring. To carry that at night flow the air would have to leave the coil at about 7 degC, colder than the coolant (8 degC) and far under the sheet's own 13 degC limit. So the night line of D-311 cannot be true at the design load.
- C2, C3 and the decoy pass. J2 passes. J4 passes.
- **J1 fails**: temperature is fine (at most 24.1 degC), but humidity reaches 90 to 93%. With lights and loads gone, the one coil has almost nothing to cool, so it dries nothing either, and the heater that could help is not called.
- **J3 fails** with load shed for the same reason (85 to 91%); without load shed it is dry enough but too warm in G3 and G4.
- **J5 is not valid.** My CO2 line had a factor of 1,000 too many in the denominator. It does no harm in a steady room, which is why the control did not show it.

**Changes**
1. The CO2 line is corrected. New control C4: with the valve at its cap and no plants, the time to the crew limit must match D-311's own hand sum (E-188 K5) within 3%.
2. C1's night is run again with the measured-running load. Same limits. The failure at design load stands and is reported.
3. **The fix to test [CL]: the room heater HTR-Gn (12.5 kW, on the essential bus, DR-69) dries the air by warming it.** It comes on from 74% humidity and is full on at 78%. J1 and J3 are run again with it, same rules, same ten cases.
4. "The most light one loop could cool" is run with the heater too. In the first run it came out 0 everywhere because humidity never got under 80%.
