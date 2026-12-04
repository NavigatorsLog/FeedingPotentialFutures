# E-274 preregistration: BioSim plan step 3. P10 crops, pre-planting (DR-93 A2) against planting on arrival, 3 runs each

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04, before any verdict run. Christopher: "Proceed".

## Question
In BioSim with all known bugs fixed and CO2 held, does the design's P10 layout with A2 pre-planting (132 days, DR-93) raise the grown share of food and delay the first death? The comparison is against P10 planted on arrival (A1), with P9 A1 (E-273) as reference.

## Changes from E-273
1. **P10 crop areas (params_p10.json) [CL].**
   - Built from P9 by per-crop gram ratios (E-213 O1: wheat 245.75/224.08 g, white potato 495.6/469.4, sweet potato 397.38/416.39, mushroom 70.98/80).
   - Lit area 355.307 m2 and lighting 127.11 kW match E-213 O1 exactly.
   - Grown energy is 0.45% above E-213's 1,645.5 kcal per person per sol, because gram ratios approximate milled flour.
   - Earth food stays at the P9 nominal 3,324 kg in every arm, for a like-for-like test [CL]. A real A2 mission would carry less.
2. **Crew-arrival extension in BioSim (biosim_crew_arrival.patch) [CL].**
   - A JVM setting, m2t.crewArrivalTick. Before it the crew group does nothing (no eating, drinking, breathing or ageing). This is a model extension, not a bug fix.
   - Development check: crew eat 0 kg until the arrival hour, then normally. BioSim tests 5 of 5 pass.
   - With the setting at 0, behaviour is unchanged.
3. **Runner rewritten for lead time (run_e274.py).**
   - Mission days count from arrival; rules apply to the 513.75 mission days only.
   - Hourly calls are trimmed to the controller, crew and habitat. Water mechanisms were confirmed in E-267 to E-271 and are not re-logged hourly.

## Arms (3 runs each, two at a time on separate local servers, 127.0.0.1 computation only)
- **B:** P10, lead 132 days (A2 target in DR-93).
- **C:** P10, lead 0 (A1).
- **Reference A:** P9, lead 0, the three E-273 runs (reused, as declared).

## Pass rule (verdict), on every B run, over the mission days
- **R1:** all 15 alive.
- **R2:** grown food rises, then falls.
- **R3':** O2 16 to 23 kPa while crew alive.
- **R4:** potable never zero.
- **R5:** CO2 at most 1.0 kPa while crew alive.

## Comparisons (H1, decided by non-overlapping ranges only)
- **Primary measure:** grown share of food eaten, by mass, from arrival to mission day 200.
  - Pre-planting helps if every B run is above every C run.
  - The same test is applied to first-death day.
  - P10 against P9: C against A.
- **Reported, not deciding:**
  - grown share to first death;
  - the comparison with E-258's desk calorie share (52.5% for A2), which is on a different basis (calories, whole stay, desk model).

## Reported either way
- Precursor CO2 supply (CO2 store low point before arrival; OI-328 says precursor needs are unproven).
- CO2 in band before and after arrival.
- Grown food in store at arrival.
- Harvest by arrival and by mission day 200.
- Earth food and potable run-out days.
