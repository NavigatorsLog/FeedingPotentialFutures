# TP-35: tank wall soak test (silver, leaching, growth)

AI safety gate not yet passed; human review required (DR-25).

**Decision:** DR-154. Christopher, 2026-12-18 13:28: "no silver, with HDPE panels as the main wall and film bags as the lighter fallback - but running the soak test would provide more considerable rigor so it may be worth it to run it"

**Status:** written and frozen (FROZEN_E424.txt). Not run. Spending is not approved, so the coupons, the outside lab analyses and the supplies need Christopher's approval first.

## What it settles
1. **Silver (arm S):** does HDPE or the film keep silver as well as stainless steel? This replaces E-423's "not known" with a measurement, and tells us whether silver could ever be added back with these walls.
2. **Leaching (arm L):** does either plastic shed anything into still, dark water: dissolved organics or particles? This is the foam lesson, checked on the chosen walls.
3. **Growth (arm B):** do microbes grow on either plastic faster than on stainless steel in still, dark water? This tests the chosen no-silver path directly.

## Fair comparison
Every jar holds the same water, the same volume and the same wall area per litre as a real panel: 0.571 cm2 per mL, or 285 cm2 of coupon in 500 mL. The jars are kept in the same dark at the same temperature.

| Jar contents | Role |
|---|---|
| M1 rotomolded HDPE, same resin grade as the panels | Candidate (main wall) |
| M2 film-bag material, the actual film | Candidate (fallback) |
| R+ electropolished 316L stainless | Known reference: NASA measured under 5% silver loss |
| R- grade 2 titanium | Known loser (arm S only): NASA measured over 95% loss; the test must see it |
| Blank: jar with no coupon | Measures what the jar, cap and water do on their own; subtracted from every result |

Three jars of each (independent unit = the jar) [CL]. Coupons are cut into strips to fit the jar, cleaned the same way and rinsed in deionized water.

## Arms
| Arm | Water | Jars | Readings |
|---|---|---|---|
| S silver | deionized, spiked to 400 ug/L silver | M1, M2, R+, R-, blank x 3 = 15 | silver by outside lab (ICP-MS) at days 0, 1, 7, 28, 90 = 75 analyses |
| L leaching | deionized, no silver, at 22 and 35 degC | M1, M2, blank x 2 temperatures x 3 = 18 | total organic carbon and particles over 2 um at days 28 and 90 = 36 each |
| B growth | dechlorinated tap water (its own native microbes; no lab strains) | M1, M2, R+, blank x 3 = 12 | water plate count at days 0, 28, 90 = 36; coupon swabs at day 90 = 9 |

All jars are sealed, dark and still, at 22 degC unless stated otherwise. The 35 degC jars speed leaching up. Their result is reported, but only the 22 degC jars feed the rule.

## Rules (fixed before any jar is filled)
- **Arm S, per material:** PASS if the blank-corrected silver loss at day 28 is at most 5% (upper end of the 3-jar mean, 90% t-interval). Day 90 is reported too.
- **Arm L, per material at 22 degC:** PASS if total organic carbon rises no more than 0.5 mg/L over the blank by day 90 [CL], and the particle count is no more than 2 times the blank's [CL].
- **Arm B, per material:** PASS if the coupon swab count per cm2 is no more than 10 times stainless steel's [CL]. The water plate count is reported against 50 CFU/mL. If even the stainless and blank jars pass 50 CFU/mL by day 28, that confirms the UV loop is needed.
- **Controls and decoy:**
  - Titanium must lose more than 50% of its silver [CL]. If it doesn't, arm S cannot detect loss and its result is NOT SHOWN.
  - Stainless steel should lose 5% or less. If it loses more, the conditions are harsher than NASA's: plastics are then judged against stainless itself (no more than stainless + 5 points), and that switch is reported.
  - The blank's reading must be stable. A blank silver loss over 20% means the jar or cap is taking up silver: the jars are changed and the arm rerun.

## What each outcome does (fixed now)
| Outcome | Consequence |
|---|---|
| M1 passes L and B | DR-154 stands: HDPE panels, no silver |
| M1 fails L or B, M2 passes both | Move to the film-bag fallback (Christopher confirms) |
| Both fail L or B | Reopen the shell choice: titanium (E-423 S2) under no silver is the remaining pass |
| M1 or M2 passes S | Silver becomes a measured option with that wall; recorded, and DR-154 stands unless Christopher reopens it |
| Both fail S | Silver stays ruled out with plastic walls |

## Parts (quantities only)
- 45 borosilicate glass jars, 500 mL, with lined caps (the same lot for all).
- Coupons:
  - M1 HDPE and M2 film, 14 x 285 cm2 of each: 3 for arm S, 3 for arm B, 6 for arm L, plus 2 spares;
  - electropolished 316L, 6 x 285 cm2: 3 for arm S, 3 for arm B;
  - grade 2 titanium, 3 x 285 cm2: arm S.
- Silver nitrate standard solution, 1000 mg/L, enough for 15 x 500 mL at 400 ug/L (3 mL, plus a calibration allowance).
- Deionized water, about 20 L.
- 1 dark cabinet or box at 22 degC with a logging thermometer; 1 warm box held at 35 degC with a logging thermometer.
- 36 total organic carbon analyses, 36 particle counts and 75 silver analyses by an outside lab. The cost is not known; approval is needed.
- 36 plate-count tests (dip slides or count plates) and 9 surface swab kits.
- Gloves, eye protection, and bleach for disposing of arm B jars.

## Safety
- Silver nitrate stains skin and irritates eyes, so gloves and eye protection are required.
- Arm B uses only tap water's own microbes, no lab cultures, and is bleached before disposal.

## Time
90 days from filling, plus lab turnaround.

## Limits
- One resin grade and one film. A different supplier's material would need its own test.
- Jars are not panels: there are no welds or seams, and the plastic isn't flexed.
- The tap water's microbes are not the base's microbes. Arm B ranks the walls; it does not predict counts on the base.
- The thresholds marked [CL] are Claude's.
