# E-292 preregistration: life support with agriculture shut down and the growth-room O2 collector off

AI safety gate not passed; human review required (DR-25).
Date: 2026-12-04. Frozen before the run. Hashes in FROZEN_HASHES_E292.txt.

## Plain-language summary
E-291 tried agriculture shut down, but its "agriculture really off" check failed. The growth-room oxygen collector kept drawing the oxygen already in the growth-room air (about 400 kg over 60 days), and that partly fed the habitat. My check had wrongly treated collector flow as crop production. Here the collector is switched off from the start, so the habitat's oxygen can only come from the life-support oxygen maker and store. This is the clean test for question ledger Q-2577.

## Change (one change from E-291) [CL]
O2_From_Growth_Rooms rate set to 0 in this experiment's config copy (v0.6.5-noag). Amendment before any result: the first launch set it via the REST API, which BioSim rejected (HTTP 400, collector source is part of the growth-room atmosphere), so no run completed. Everything else is as E-291: crops x 0.001, planting on arrival, design intake, 60 mission days, one run, fix10, v0.6.5.

## Decision rules (written before the run)
- **T21 (agriculture and collector off):** collector O2 below 0.05 kg/day and total harvest below 50 kg.
- **Life support:** R1 all 15 alive at day 60; R3prime habitat O2 16 to 23 kPa; R4 potable water never zero; R5 habitat CO2 at most 1.0 kPa; R6 habitat O2 at most 35.0%.
- **Verdict:** PASS if T21 and all five rules hold.

## Use
- **If PASS:** Q-2577 is answered "Yes" on model evidence (one model, one run), and the basis says so.
- **If FAIL:** Q-2577 is answered "No", naming the failing loop.
