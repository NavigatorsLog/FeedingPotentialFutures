# E-273 report: CO2 injector at the design supply rate

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04. Preregistration prereg_E273.md (9c8e3957), frozen before the runs with the runner, model and control results (FROZEN_HASHES_E273.txt).

**Verdict: FAIL, as preregistered** (every run). **Mechanism test T7: CONFIRMED.**
- **CO2 is now held:** growth-room CO2 stayed in band 100% of hours in all three runs, at 1,123 to 1,224 umol/mol.
- **The crew still starve, on days 232 to 233.** The crops yield too little edible food before the Earth food runs out (day 204).

## In plain words
- **The supply limit was the problem.** At the design CO2 supply rate (46.9 mol/h), my controller holds CO2 at the target the whole time.
- **The crops harvest a lot of mass**, about 15 tonnes wet by day 200. But most of it is inedible straw and stems. The crew had eaten only about 529 kg of grown food by day 200, about 14% of what they ate. The design expects about half from crops at full production.
- **This is the start-up the design no longer uses** (A1, planting on arrival) and the older P9 layout. The planned next step tests P10 with pre-planting.
- **The "grown share over the whole stay" swings wildly between runs** (18 to 56%), because it is dominated by how long the last survivors live. I will measure grown share up to a fixed day instead.

## Runs (46.9 mol/h, controller v2)
| Run | In band, days 0 to 120 | CO2 range | First death | Cause |
|---|---|---|---|---|
| r1 | 100% | 1,123 to 1,224 | 232 | starvation (all 15) |
| r2 | 100% | 1,123 to 1,224 | 232 | starvation (all 15) |
| r3 | 100% | 1,123 to 1,224 | 233 | starvation (all 15) |

- **Control** (E-272 v2 runs, 19.2 mol/h): 69.3% in band; first death on days 228 to 241. The first-death ranges overlap, so no survival difference is claimed.
- **Rules:** R2 passed in r1 and r2 and failed in r3; R5 passed everywhere (CO2 at most 0.26 kPa while alive). R1, R3' (O2 low point 15.8 kPa) and R4 failed in every run.

## Food, run 1 (r2 identical to day 240)
| Day | Harvested (kg wet, cumulative) | Earth food left (kg) | Total eaten (kg) | Grown eaten (kg, est.) |
|---|---|---|---|---|
| 100 | 2,011 | 1,687 | 1,776 | 139 |
| 150 | 8,026 | 877 | 2,774 | 327 |
| 200 | 14,929 | 68 | 3,784 | 529 |
| 230 | 19,213 | 0 | 3,966 | 643 |

- **Harvest totals over the stay (kg wet):** wheat about 15,700 to 16,000; potato about 4,100; sweet potato about 1,960; dry bean about 1,060; peanut about 750; lettuce about 636; tomato about 229.
- **How BioSim makes food:** FoodProcessor makes food = harvest mass x (1 − inedible fraction). Most harvested wet mass is inedible.
- **The biomass store reads 0 throughout,** so the processor takes all biomass as it arrives.
- **Grown food is eaten as fast as it is made** (store near 0).
- **Observed in code, not tested:** BioSim's FoodProcessor computes dry waste as food produced minus biomass consumed, which is negative. Recorded as a possible fourth issue.

## Either way
- **Three runs, P9 and A1.**
- **Control arm reused from E-272,** as preregistered.
- **The 46.9 mol/h figure is the design nominal flow** (E-084), not its 2.83 kg/h upper bound.

## Next [CL]
- **Step 3 of the BioSim plan.** P10 layout and start-up A2 pre-planting (DR-93), 3 runs, against P9 and A1.
- **New primary measure:** grown share of food eaten up to day 200, and up to first death, compared with E-258's desk 52.5%.
- **Before that,** P10 crop areas need to go into params.json from the design catalog.
