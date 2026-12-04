# E-262 preregistration: recover transpired water and size CO2 removal (m2t_biosim v0.3.0)

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04, before any change was run. Christopher: "Proceed". Basis: E-261 (the crew die of thirst on day 56: transpired water stays as vapour; habitat CO2 climbs to 1.9 kPa).

## Changes (on top of v0.2.0; crop plan P9 and start-up A1 unchanged)

| Change | Settings | Basis |
|---|---|---|
| Growth-room dehumidifier: Greenhouse_Environment vapour to Dirty_Water_Store | Up to 5,000 mol/h | Crop transpiration is about 1,720 kg/d, about 3,980 mol/h (params.json); sized at about 1.25 times [CL]. Stands in for the design's condensate recovery (planning value 98%) |
| Habitat dehumidifier: Habitat_Environment vapour to Dirty_Water_Store | Up to 300 mol/h | Crew moisture output, sized with margin [CL] |
| CO2 removal (VCCR) | Air flow cap 1,000 raised to 5,000 mol/h; power 1,000 to 1,100 W | Holds habitat CO2 near 0.4 kPa for 15 crew. BioSim's VCCR moves 121.25 mol of air per 25.625 W per hour. 0.4 kPa is NASA's 3 mmHg CO2 limit [CL] |

- The rates are design values; none is tuned to pass.
- No oxygen-feed cap is added: if the crew live, a fixed feed should stay in band, and R3 tests that. [CL]

## Development rule
As E-261: up to 5 logged iterations. Fixes are limited to wiring, units and capacities, using design numbers. BioSim's crop and crew models are not changed. Then freeze and run once for the verdict.

## Pass rule (nominal case B0, the full 513.75 days), all must hold
1. All 15 crew alive at the end.
2. The crops feed the crew: the Grown_Food_Store level rises at some point, and grown food is eaten. (This rewords E-261's R2, which asked for a store level that the galley empties every hour.)
3. Habitat O2 partial pressure stays between 16 and 23 kPa.
4. Potable water never reaches zero.
5. Habitat CO2 partial pressure stays at or below 1.0 kPa. [CL: a looser screening limit than 0.4 kPa, for a first live model; the maximum is reported.]

## Decoys and controls
- **D2:** the same frozen configuration with crop power off all stay. No grown food.
- **D3:** the same frozen configuration with both dehumidifiers removed. The crew must die of thirst, reproducing E-261's failure. This shows the water fix is what keeps them alive.

## Reported either way
- Earth food eaten, grown food produced, O2 and CO2 ranges, potable range, and any deaths with their causes.
- The grown share of food eaten, compared (not deciding) with E-047's 40.8% for P9 with start-up A1.
