# E-433 and E-434: main radiators in sunlight (OI-552), and the first scale-down tiers for NASA's near-term Moon Base (OI-553)

AI safety gate not yet passed; human review required (DR-25).

**Decision:** DR-160. Christopher, 2026-12-18 17:03: "run the sunlit case for the main heat rejection. Then start the scale-down design for NASA's near-term base"

**Instruments:**
- E-433: prereg_E433.md, inputs_E433.json and run_E433.py, frozen in FROZEN_E433.txt;
- E-434: prereg_E434.md, inputs_E434.json and run_E434.py, frozen in FROZEN_E434.txt.

DR-136 inputs rule: PASS. Both controls passed.

## Plain-language summary
- **Moon: sunlight does not change the main radiators. PASS.**
  - At the pole the Sun sits about 2 degrees above the horizon, so it barely reaches a flat radiator.
  - At the current peak of 329.3 kW, flat panels need about 796 m2 clean and 816 m2 dusty. That is below even the low end of the range the design already carries (850 to 1,539 m2).
  - Upright panels would face the Sun once each lunar day, and dusty ones would gain more heat than they shed. That is why radiators stay flat (DR-66).
- **Mars: sunlight matters, and the main radiators need cleaning. PASS WITH CLEANING.**
  - At summer noon, dusty flat panels need about 1,892 m2, 23% above the top of the carried range.
  - Cleaned panels need about 1,293 m2, inside it.
  - The emergency radiator already needs cleaning for the same reason (DR-66, the P5 cleaning robot). The main radiators belong to the habitat's loop, so this becomes something we must ask of the habitat: about 1,300 m2 kept clean, or about 1,900 m2 if never cleaned.
- **Sunlight through the shell blanket is negligible:** about 0.35 kW per room, 1.4 kW for the base, 0.4% of peak.
- **Scale-down, first pass: what fits NASA's published Moon power?**

| Tier | What it is | Lit area | Peak power | Fits | Lights-off energy through a 120 h / 354 h shadow, if the supply needs sunlight |
|---|---|---|---|---|---|
| T0 | Crop research payload (NASA DN-056, ULP-9) | 1 m2 | 0.9 kW | a NASA 3 to 5 kW node | 16 / 48 kWh |
| T1 | 10% of the diet for 4 crew | 9.5 m2 | 8.8 kW | NASA's central site (over 10 kW) | 153 / 450 kWh |
| T2 | 25% of the diet for 4 crew | 23.7 m2 | 22.0 kW | just over the 20 kW nuclear class: needs its own power | 382 / 1,126 kWh |
| T3 | Full diet for 4 crew | 94.7 m2 | 87.8 kW | needs its own power | 1,526 / 4,503 kWh |

- **What this means:**
  - NASA's published power supports our design at the research-payload and fresh-food-supplement scale (T0 and T1).
  - Feeding even a quarter of four people's diet needs about one NASA 20 kW nuclear unit to itself.
  - The T0 payload is also the step that would turn our crop tests from PARTIAL to DIRECT against NASA's crop gaps.
  - If NASA's power were solar, carrying even T1 through the longest shadow takes about 450 kWh of storage for the lights-off survival load alone.

## Limits
- **E-433:**
  - The sunlit method and its assumptions come from E-174 (the dust absorptances are assumed [CL]). The 300 K loop temperature and 0.9 emissivity are E-057's.
  - The main radiators are the habitat's, so this is an interface statement, not our design.
- **E-434:**
  - Scaling is in direct proportion to the full design, so lit area and power per crew are averages. A real T1 would grow fast salad crops rather than staples, and so would need less area for the same fresh-food share.
  - Peak power includes processing and galley loads that a small unit would not have, so the tiers err high.
  - Masses are not yet checked against NASA's 4 t pressurized cargo class.
- Maturity 1.

## Follow-up
- **OI-552:** closed by E-433. The Mars result becomes an interface requirement (habitat radiators kept clean, or sized for dust).
- **OI-553:** continues.
  - Choose which tier to develop first (T0 or T1 suggested [CL]).
  - Then size its crops, mass and volume against the 4 t cargo class, and its shadow strategy (storage, or lights off with TP-26's low-light survival).
