# E-289 preregistration: fix BioSim's water-creating biomass store, then rerun the residue route

AI safety gate not passed; human review required (DR-25).
Date: 2026-12-04. Frozen before any confirmatory run. Hashes in FROZEN_HASHES_E289.txt.

## Plain-language summary
E-288 found that BioSim's biomass store creates water. When it hands over part of a harvest, it reduces the leftover's mass but not the water recorded with it, so each later piece is credited with a share of the full original water again. The processor then returns water that never existed, and the dry residue (the carbon for the crops' CO2) shrinks to make room. This experiment fixes that, checks with ledgers that water and residue now match the harvest, and reruns both planting plans with the design's residue route. Because the bug was adding water, the water margins may now be smaller than in E-280 to E-288; the result is reported either way.

## Change (one change) [CL]
fix10 jar = fix9 plus: in BiomassStore.takeBioMatterMass's partial-take branch, the leftover's edible and inedible water are reduced by the amounts handed over. Everything else is as E-288: residue route, no CO2 stand-in after arrival, design intake, D1 and D2, three runs each, config v0.6.5.

## Instrument (fixed now)
- As E-288: the O2 ledger, residue made and burned, hours below 400 ppm, crop kcal/day, calorie share, Earth food left, and R1 to R6.
- **New:** processor water out, summed hourly after arrival.
- **From the server log after arrival:** inedible water harvested = harvest kg x inedible share x 0.9, and inedible dry = the same x 0.1. BioSim uses 0.90 inedible water content for every crop.

## Decision rules (written before the runs)
- **T18 (ledgers close):** processor water out is within 10% of inedible water harvested, and residue made is within 10% of inedible dry harvested, in every run. Matter already in the biomass store at arrival and at the end is the expected small difference.
- **T17:** as E-288 (residue burned at least 90% of residue made).
- **H1:** growth-room CO2 below 400 ppm in at most 1% of mission hours, and crop kcal/day at least 90% of E-287 (stand-in), in every run.
- **H2:** the O2 balance (crop - crew - oxidizer) is negative in every run, reported against E-193's -5.19 kg/day.
- **R1 to R6 per arm;** verdict PASS if all runs pass.
- **Reported:** lowest potable water against E-288 (the size of the created water).

## Control
E-288 (the same, with the bug) and E-287 (CO2 stand-in, with the bug).

## Stated in advance
- **If the residue route still leaves crops short of CO2 with ledgers closed,** that is a design finding, not a model bug: Route A's carbon alone does not feed the crops at this growing area and intake. It would point to the extra CO2 source C-273 mentions.
- **Runs within an arm are near-identical.**
