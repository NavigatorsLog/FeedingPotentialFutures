# E-280 preregistration: stop BioSim discarding most of each harvest

AI safety gate not passed; human review required (DR-25).
Date: 2026-12-04. Frozen before any confirmatory run. Hashes in FROZEN_HASHES_E280.txt.

## Plain-language summary
E-279 found that most of the early water loss goes into the crops and never comes back. Reading the BioSim source showed why: when a shelf is harvested, BioSim only passes on as much as the biomass module's flow rate divided by the number of shelves (1,000 kg/h / 103 shelves = 9.7 kg). Everything above that is thrown away, water included. Going by the E-279 logs, that is about 91% of all harvested mass (wheat harvests average 238 kg). This experiment raises that one rate and nothing else.

## Change (one change) [CL]
Config v0.6.2: Greenhouse_BiomassPS biomassProducer desired and maximum flow 1,000,000 kg/h (was 1,000). The per-shelf limit becomes about 9,700 kg, above any harvest seen. Everything else is as in E-278: P10 parameters, 132 days of pre-planting, precursor mode, CO2 controller v2 capped at 46.9 mol/h, Earth food in BioSim calorie units, make-up water, biosim_fix4.jar, crew arrival extension.

## Instrument (fixed now)
- Harvested mass: the sum of shelf m2tHarvestMassKg (read-only counter, E-265).
- Delivered mass: the hourly sum of Greenhouse_BiomassPS Biomass producer actualFlowRates.
- Survival, food share, O2, CO2 and water: the same summarize() code as E-278.
- The BioSim REST server runs on 127.0.0.1 for computation only; there is no site preview.

## Development (not evidence)
A 75-day precursor run in development delivered 291.02 kg of 291.02 kg harvested. That included wheat harvests of 108 and 123 kg, which the old limit would have cut to 9.7 kg each.

## Decision rules (written before the runs)
- T12 (mechanism): delivered share is at least 0.90 in all three runs. Otherwise the mechanism is not confirmed.
- R1 to R5: the E-278 pass rules (all 15 alive at the end, the grown store both rises and falls, habitat O2 16 to 23 kPa while crew are alive, potable water never reaches zero, habitat CO2 at most 1.0 kPa while crew are alive). Verdict PASS only if all three runs pass all five.
- H1a: the earliest first death across the three runs is later than the latest first death across the three E-278 F runs (an alive-at-end run counts as day 514). E-278 F r1 lived to the end, so H1a can only come out TRUE if no E-280 run has any death. I state this in advance.
- H1b: the lowest grown share (to day 200 or first death, if that comes on or after day 60) across the E-280 runs is higher than the highest in the E-278 F runs (0.3072).

## Control
E-278 F runs r1 to r3: the same build without this change. Outcomes: first death none, day 35, day 73; 15, 0, 0 alive at the end.

## Replicates
Three runs on two parallel servers. Survival claims are made only when the ranges do not overlap.

## Reporting
The results are published whichever way they land, on the site, repo, catalog Sheet and D: copies. Any mechanism claim stays at "observed in this build" until it holds in more than one independent look (the maturity gate).
