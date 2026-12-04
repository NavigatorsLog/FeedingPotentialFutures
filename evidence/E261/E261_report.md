# E-261 report: connecting the BioSim air loop

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-03. Preregistered before any change was run: prereg_E261.md (10aabfb7). Frozen: config.py 44a60906, params.json c825a3e9, dev log 363c84b5, run_e261.py 1b69fb2a. One development iteration (a 48-hour smoke test); no change after it.

**Verdict: FAIL. The air loop now works, so the crew no longer suffocate, but they die of thirst on day 56. The decoy behaved as it should.**

## Plain-language summary

- **The oxygen problem is fixed.** No crew member died of lack of oxygen; habitat oxygen stayed near 19 kPa while the crew lived.
- **The crops grew.** About 54 kg of grown food reached the crew. With the lights off (the decoy), nothing grew, as expected.
- **A new problem showed up: water.** The crops breathe out about 1,700 litres of water a day as vapour. In the model that vapour stays in the growth-room air: nothing condenses it back into water. The design recovers it (condensate recovery, planning value 98%), but the model leaves that part out. Drinking water ran out on day 56 and the crew died of thirst.
- **Two more problems:**
  - Habitat CO2 crept up to 1.9 kPa, too high, so CO2 removal is undersized.
  - After the crew died, oxygen kept being pumped into an empty habitat (up to 184 kPa). That is a consequence of the deaths, not a separate fault, but the fixed-rate oxygen feed needs a limit.
- **Next (E-262):**
  - add dehumidifiers that return condensate to the water system;
  - size CO2 removal for 15 crew;
  - cap the oxygen feed.

## Results (nominal run, 513.75 days)

| Pass rule | Result |
|---|---|
| R1: all 15 crew alive at the end | FAIL: all died of thirst at tick 1354 (day 56) |
| R2: crop biomass above zero and grown food rising | FAIL as written: grown food rose (max 53.7 kg), but the Biomass_Store reads zero at every daily sample because the galley processor empties it within the hour. The rule was badly worded: it asked for a store level, not for harvested biomass. Recorded, not reinterpreted |
| R3: habitat O2 between 16 and 23 kPa | FAIL: 18.4 to 183.5 kPa (in range while the crew lived; over-filled after they died) |
| R4: potable water never zero | FAIL: zero from day 56 |
| Decoy D2, lights off: no grown food | PASS: none grew |

**While the crew lived (days 0 to 54):**

| Measure | Value |
|---|---|
| Habitat O2 | 19.2 down to 18.5 kPa |
| Habitat CO2 | 0.07 rising to 1.93 kPa |
| Growth-room CO2 | 0.1 to 1.6 kPa, occasionally near zero |
| Potable water | 10,000 L falling to zero |
| Earth food eaten over the run | 927 kg |

## Limits

- **An old model.** Still crop plan P9 and plant-on-arrival start-up; the update to P10 and pre-planting is step 3.
- **Fixed-rate gas transfer.** There is no controller: gas moves at set rates, not on demand.
- **One run.**
