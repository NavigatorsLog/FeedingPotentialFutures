# E-281 preregistration: hold habitat oxygen with a closed-loop feed

AI safety gate not passed; human review required (DR-25).
Date: 2026-12-04. Frozen before any confirmatory run. Hashes in FROZEN_HASHES_E281.txt.

## Plain-language summary
In E-280 the crew lived, but habitat oxygen slid from 19.2 to 11.8 kPa over the stay. The model feeds the habitat a fixed 16.4 mol of oxygen an hour, the nominal crew need. The crew actually use a little more, so the air loses oxygen slowly, like a tank with a fixed refill a bit smaller than the draw. A real habitat feeds oxygen to hold a set level. This experiment adds that: an hourly controller that tops the habitat back up to 19.0 kPa.

## Change (one change: closed-loop habitat O2 feed) [CL]
- Runner: after crew arrival, each hour, feed = shortfall below 19.0 kPa (in moles) plus last hour's net O2 use, capped at 32.8 mol/h. It has the same form as CO2 controller v2.
- Config v0.6.3: the O2_To_Habitat injector maximum is 32.8 mol/h (was 16.4) so the controller can feed above the nominal rate.
- The setpoint of 19.0 kPa is my choice [CL]. It sits inside the 16 to 23 kPa rule and leaves margin under E-192's 35.0% trip (19.0 kPa is about 33.6% at the habitat's 56.6 kPa).
- Everything else is as in E-280: v0.6.2 harvest fix, P10, 132 days of pre-planting, precursor mode, CO2 controller v2, Earth food in calorie units, make-up water, fix4 jar.

## Instrument (fixed now)
- Habitat O2 is read from Habitat_Environment o2Moles, totalMoles and totalPressure (kPa and percent).
- Crew O2 use is the hourly sum of crew O2Consumed after arrival.
- Survival, water, food share and CO2 use the same summarize() code as E-280.
- Reported, with no rule attached: O2 store level, the day it fills, and growth-room O2 percent maximum.
- The BioSim REST server runs on 127.0.0.1 for computation only; there is no site preview.

## Development (not evidence)
A 30-day mission check after a 132-day precursor held habitat O2 at 19.02 kPa from day 5, with a maximum of 33.97%. Crew O2 use was 16.64 mol/h, which is 0.24 above the fixed feed. The E-280 slide works out to about 0.244 mol/h (7.4 kPa over 513 days, with 22,984 mol of air at 56.6 kPa). The O2 store rose about 720 mol/day, so it will fill around mission day 80.

## Decision rules (written before the runs)
- R1 to R5: as in E-280 (all 15 alive at the end; the grown store rises and falls; habitat O2 16 to 23 kPa while crew are alive; potable water never reaches zero; habitat CO2 at most 1.0 kPa).
- R6 (new): habitat O2 at most 35.0% by volume while crew are alive (E-192 trip).
- Verdict: PASS only if all three runs pass all six rules.
- T13 (mechanism): mean crew O2 use minus 16.4 mol/h falls within 0.244 mol/h plus or minus 25% (0.183 to 0.305) in all three runs. This tests whether the fixed-feed shortfall explains the E-280 slide.
- H1: the lowest habitat O2 across the three runs is higher than the highest minimum across the three E-280 runs (11.70 kPa).

## Control
E-280 H runs r1 to r3, the same build with the fixed 16.4 mol/h feed. Their habitat O2 was 11.70 to 19.50 kPa, with all 15 crew alive in each run.

## Replicates
Three runs on two parallel servers. Claims are made only where ranges do not overlap.

## Reporting
The results are published whichever way they land. Maturity stays at "observed in this build".
