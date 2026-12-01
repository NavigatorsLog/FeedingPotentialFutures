# E-220 preregistration: day-by-day food reserve with harvest lag (OI-265)

Written 2026-12-01 before any run. AI safety gate not passed; human review required (DR-25).

## Question
E-216 found the 2.0 t Moon reserve lasts 157 days with one reactor left, against a 171.2-day gap between crew flights, counting the full shortfall from day one. Crops already growing when the power drops still deliver part of their harvest. When each crop's harvest is computed from the light it actually got over its own growth period, how long does the reserve last, and does it cover the gap plus the 30-day margin (201.2 days)? Also: what does losing one whole crop to disease cost?

## Instrument (frozen, hashed in FROZEN_HASHES_E220.txt)
e220_sim.py and inputs_frozen.json. Daily steps over one gap, Moon and Mars light tiers from E-216 (robots paused and robots on 7.7 kW).

## Controls
- C1: with harvest lag switched off (every crop answers instantly), the sim must give E-216's reserve days (Moon paused: 849, 265, 157, 136) within 1 day.
- C2: with all four units and no loss, shortfall is zero every day.
- C3: P10 grown energy from the frozen inputs is 1,645.5 kcal per person-day (E-213) within 0.5%.
## Decoy
- D1: doubling every cycle length must lengthen the one-unit-left reserve (the lag effect must point the right way).

## Decision rules
- R1 one unit left (Moon, robots paused): covered without the extra flight if the reserve lasts at least 201.2 days; "gap only" if 171.2 to 201.2; otherwise the DR-52 extra flight is still needed. Also reported against the 72-day extra-flight lead (OI-199).
- R2 two out and none left: same yardsticks.
- R3 each crop lost alone at full power: covered if the reserve never runs out over the gap. Report the worst crop and the reserve used.
- R4 the worst crop lost together with one unit out: same rule.
- R5 sensitivity: 5% processing loss on everything grown; robots-on light tiers.
- Mars: no crew flight comes during a 500-sol stay, so there is no gap to compare against. Mars days are reported; the comparison basis is flagged, not invented.

## Predictions
- P1 harvest lag adds 40 to 70 days to the one-unit-left reserve.
- P2 one unit left then covers the 171.2-day gap but not the 30-day margin.
- P3 the worst single crop to lose is white potato or wheat, and it uses less than 1 t of the 2.0 t.

Report either way.
