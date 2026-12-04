# E-262 development log

- **Iteration 1 (2026-12-04):** 48-hour smoke test of v0.3.0.
  - The configuration loads and runs. Habitat CO2 is 68 mol at 48 hours (E-261: 325), so the CO2 removal change works.
  - Both dehumidifiers show zero actual flow. BioSim's Dehumidifier is hard-coded to act only when water vapour is above 52% of the moles in the air (OPTIMAL_MOISTURE_CONCENTRATION = 0.52f). Below that it removes nothing.
  - Not changed: altering BioSim's code would break compatibility with the standard library, which the rules require. Water is therefore recovered only once the air is very humid. That is a modelling limit, reported with the result.
- **Measurement note (fixed before the verdict run):** "grown food is eaten" in R2 means the Grown_Food_Store level falls on some day after it has risen. Crew calories consumed (caloriesConsumed) are also recorded.
- **Configuration frozen.**
- **Iteration 2 (2026-12-04, during the verdict run):** the verdict run completed B0 and D2, then crashed at D3. The runner's call to switch off the dehumidifiers passed environment names as store connections, and the BioSim server returned HTTP 500. Fix in the runner only: set the dehumidifiers' desired air flow to zero without changing their connections. The configuration is unchanged. The runner is re-frozen and all three cases are rerun. BioSim gave identical results on repeated runs (E-260), so B0 and D2 should repeat exactly; any difference is reported.
