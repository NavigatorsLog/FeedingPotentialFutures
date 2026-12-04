# E-265 preregistration: read BioSim's shelf water directly and find the remaining water loss

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04, before any run. Christopher: "Proceed". Basis: E-264 (about 110 L/day lost beyond any shelf fill, days 1 to 90, inferred).

## Instrument (frozen before running)
- **BioSim with read-only counters** (biosim_counters.patch, 33 added lines, no changed lines). Each crop shelf reports:
  - water level and fill target;
  - cumulative grey and potable gathered;
  - water taken by the plant;
  - litres transpired and the vapour moles actually added to room air;
  - water and mass in harvested biomass.
- **Each crew member's per-tick consumption**, reported through BioSim's REST interface: calories, food mass, potable water, grey and dirty water out, vapour out.
- **Model:** m2t_biosim v0.4.0 exactly as frozen in E-264 (config.py 99148a19).
- **Units:**
  - main run: the hour, summed by day;
  - model check: one whole run.
- Server on 127.0.0.1 for computation only.

## Main run (B0 nominal, days 0 to 120, before E-264's thirst on day 125)
Hourly logs:
- every water flow of the crew, crops, galley, water processor, O2 generator and both dehumidifiers (as in E-263);
- all water stores;
- room vapour in both rooms;
- the new shelf and crew counters.

**Decision rule (sink identified).**
- Remaining loss R = net potable + grey + dirty loss − rise in shelf water − rise in room vapour − O2-generator water use.
- The sink is identified if one measured pathway accounts for at least 50% of R. A pathway counts if water leaves every store, shelf and room air through it.
- Candidates named in advance:
  - (a) water taken by plants but never returned as vapour;
  - (b) transpired litres not added to room air;
  - (c) water carried out in harvested biomass and not returned;
  - (d) crew intake minus crew outputs.
- Otherwise: NOT FOUND, with the full table reported.

## Controls
- **K1, the counters change nothing:** 3 full-stay B0 runs on unmodified BioSim and 3 on the instrumented build.
  - Pass if the mean thirst day differs by at most 2 days.
  - Pass if mean potable at days 30, 60 and 90 differs by at most the larger of 2% and the range of the unmodified runs.
  - BioSim is not exactly repeatable: identical runs differed by about 17 L at day 30, so exact match is not required.
- **K2, the counters read true:**
  - On every shelf at day 120, gathered (grey + potable) − taken − water level = 0 within 1 L.
  - Summed crew calories over days 0 to 30 must be above zero.
- **D2 decoy:** crop power off, days 0 to 120, instrumented. Harvested water and mass must be 0, and litres transpired must be under 5% of B0's.

## Reported either way
- Daily and cumulative table of every term.
- Per-crop transpiration and uptake.
- Crew calories per person-day.
- E-264's thirst day reproduced or not.
