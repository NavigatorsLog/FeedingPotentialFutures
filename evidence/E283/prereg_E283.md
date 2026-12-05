# E-283 preregistration: are BioSim's crops starved of CO2 during the stay?

AI safety gate not passed; human review required (DR-25).
Date: 2026-12-04. Frozen before any confirmatory run. Hashes in FROZEN_HASHES_E283.txt.

## Plain-language summary
E-282 found that BioSim's crops give about a third of the design's calories. The E-282 logs (read before this preregistration, so they are development evidence, not a test) show where the loss is.
- The food chain is fine: what the crew ate from crops is about 91% of the edible calories harvested.
- But young plants keep dying. In one A2 run, 2,413 plantings died of low CO2 within their first day. Wheat completed only about 5.7 cycles per shelf against about 10 possible.
- The growth rooms fall below BioSim's 400 ppm low-CO2 limit on about a quarter to a third of daily readings, once the CO2 store empties around mission day 55.

My hypothesis: the crops run short of CO2 during the stay, because the model throws away the inedible plant matter (about 95% of harvest mass) instead of returning its carbon. The design does return it (residue route, E-193; E-019 and C-273 found the crops need a CO2 source). In the model, the only supply after arrival is the crew's breath, because the runner switches off the Mars-air CO2 stand-in at arrival.

This experiment keeps that stand-in on after arrival as a labelled allowance. If the hypothesis is right, the seedling deaths stop and crop calories rise. The amount it supplies sizes what the design's residue route must provide.

## Change (one change) [CL]
The Mars_CO2_ISRU allowance runs at all hours with the same rule as before arrival: top the CO2 store up toward 5,000 mol, at most 46.9 mol/h. Everything else is as in E-282 A2: v0.6.4, Earth food corrected, P10, 132 days of pre-planting, closed-loop O2, CO2 controller v2, make-up water.

## Instrument (fixed now)
- Age-0 low-CO2 deaths: count of "crops have died from low CO2 at 0.0 days" lines in the server log.
- Growth-room CO2 below 400 ppm: the share of mission hours, from the hourly reading before each tick.
- Crop calories per day, mission days 200 to 300: crew calories eaten minus Earth store drop x 3,300.
- Calorie share and first death: as in E-282.
- Allowance CO2: mol set during the mission, reported in kg/day.
- The BioSim REST server runs on 127.0.0.1 for computation only.

## Decision rules (written before the runs)
- T14 (mechanism): age-0 low-CO2 deaths are at most 10% of the lowest control count in every run, and growth-room CO2 is below 400 ppm in at most 1% of mission hours in every run.
- H1: crop calories per day (days 200 to 300) are at least 1.5 times the highest control value in every run.
- H2: the whole-stay calorie share is above every control run (18.2 to 20.6%); first deaths are reported alongside.
- R1 to R6 as in E-282; verdict PASS only if all runs pass all six.

## Control
E-282 A2 runs r1 to r3 (the same build with the allowance off after arrival). Their counts are computed by the same code from the E-282 logs and traces.

## Stated in advance
- **This is a mechanism test, not the design's fix.** The allowance stands in for the design's residue CO2 return, so a PASS here would not be a design result. The design-faithful step is to model the residue route and check that its carbon covers the allowance draw.
- **Runs of one build are nearly identical,** so the three runs are close to one look.
