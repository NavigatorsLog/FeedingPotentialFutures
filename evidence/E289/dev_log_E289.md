# E-289 development log

AI safety gate not passed; human review required (DR-25).

1. Bug found in E-288 dev log item 7. Patch (biomass_store_water.patch): reduce the leftover's edibleWaterContent and inedibleWaterContent by the handed-over amounts. fix10 jar.
2. Runner from E-288: adds processor water to the hourly ledger; post-run inedible water and dry from logs after arrival (x 0.9 and x 0.1; BioSim inedible fresh-basis water 0.90 for all crops); T18.
3. No dev run (one-line accounting fix; build verified).
4. Preregistration frozen; six runs launched.
5. D1 r1 death: server log 'Crew_03 has died from starvation on tick 7948 (risk was 9.9999896E-5%)'. Intake that day 47,014 kcal (full need for 15), Earth food 1,950 kg. MathUtils.calculateSCurve(0, p) = 1/(1+10^6), about 1e-6 per person per hour per hazard: about 0.18 expected calorie-risk deaths per 514-day run of 15. The rule stands as preregistered (FAIL).
