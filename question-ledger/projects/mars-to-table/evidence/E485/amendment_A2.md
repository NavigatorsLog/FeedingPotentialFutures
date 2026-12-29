# E-485 amendment A2: repairs after the first held-out test
AI safety gate not yet passed; human review required (DR-25). 2026-12-28. First run kept as results_A2_first_run.json.

First held-out run: 1,080 values, 8 differ. Clean at the first try: E-188, its knock-on, E-150, E-151, E-161, E-179, E-141.

| Script | Differs | Cause | Action |
|---|---|---|---|
| E-195 | habitat flow 12.4 against 12.41 | the original rounds to 0.01, not 0.1; the bigger plan's 13.10 hid it | **script repaired** |
| E-166 | G3 share 0.304 against 0.305; G4 CO2 0.924 against 0.923 | the original uses 44.0 for CO2's molar mass, not 44.01, and divides the rounded values | **script repaired** |
| E-180 | 27.4 and 26.4 (three places) against 27.5 and 26.5 | the values are 27.45 and 26.45; the report rounds a half up | test only: halves rounded up |
| E-178 | heater step 24.7 against 25.6 | I compared the step at the loads with the report's step at the plant, which matches (25.6) | test only: right field |
| E-205 | drop 19.2 "not printed" | the report says "about 19 kW (6%)" | test only: compared as printed |

- E-195 and E-166 have now used their one repair. For them the held-out test is no longer blind. Neither repaired value changes a size or a verdict: one is a printed habitat flow, the other a share that no rule uses.
- Everything is rerun: building leg, decoys, held-out leg.
