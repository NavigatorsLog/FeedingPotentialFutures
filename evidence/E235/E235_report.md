# E-235 report: independent second look at the M-01 subsystem split (OI-270)

AI safety gate not passed; human review required (DR-25). Desk bookkeeping, two independent AI analysts. Maturity 2 (second independent look).

## Plain-language summary

A second analyst who had not seen E-234's numbers rebuilt the 201 t (Moon) and 209 t (Mars) base line from the original records. **The two splits agree**: no subsystem differs by more than 0.08 t, against a 0.5 t limit set in advance, and both add back to the base line. The second analyst also showed the chain really does round to the published 201.0 t on the Moon, which is the check E-234 got wrong. So the split now has two independent looks and moves up one maturity step. The second analyst also found three small bookkeeping slips in the older mass chain, each well under half a tonne; they are logged as a new open item, not fixed here.

## How it was kept honest

- Frozen before the second analyst started (FROZEN_HASHES_E235.txt): the preregistration, the analyst's brief (subsystem names and definitions only, no values), the comparison script and a copy of E-234's results.
- The analyst was told not to open E-234's folder, report, catalog row, register v1.3 or this folder, and reported that it did not.
- Decoy (C3): a copy of E-234 with the reactor power charge put back in, so power is counted twice, must disagree. It did (by more than 23 t).

## Result (preregistered)

| Check | Result |
|---|---|
| R1 independent split adds to M-01 | Pass (0.0001 t off on both bodies) |
| R2 every subsystem within 0.5 t of E-234 | **Agree**: largest gaps thermal -0.07 t (Moon), -0.08 t (Mars) and power generation +0.06 t |
| C1 base reproduces E-046 | Pass (117.1188 t, 126.4959 t) |
| C2 chain through DR-61 rounds to the published 201.0 / 208.6 t | Pass (200.956, 208.588 t) |
| C3 decoy disagrees | Pass |
| Verdict | **AGREE; maturity raised to 2** |

Why the small gaps: E-234 counted E-168's 0.016 t fan-coil step, which never entered the published totals (it was under the 0.05 t update gate); the second analyst left it out. The second analyst also split the fan-coil power charges between power generation and thermal, where E-234 put them all in thermal.

## Findings logged as OI-308 (not fixed here)

1. The DR-44 vessel step removes a room-volume charge for 1,270 m3 (11.64 t), but the base only charged 1,226 m3 (11.23 t): 0.41 t too much removed, so the total is understated by about 0.41 t.
2. DR-61 removed the power charge on 272.7 kW, which includes 4.9 kW of commons load the base power line never carried (about 0.37 t Moon), while the galley's own power charge is still inside the kitchen line.
3. E-167 and E-169 still charge fan power at the power factor after DR-61 replaced power charges with the fixed reactor fleet: a possible double count of 0.05 t (Moon) and 0.06 t (Mars).

Taken together these move the total by well under 0.5 t, below the 0.5% the project treats as worth correcting, but they are real and are now on the open-items list.

## Limits

- Both looks are AI desk work from the same records; human review has not happened (DR-25).
- The P10 change lines (M-02 to M-06) are still not split.
- Kitchen, automation and biomass-loop lines keep their own embedded power and volume charges (the second analyst counted 0.58 t Moon, 0.76 t Mars of galley power inside the kitchen line).
