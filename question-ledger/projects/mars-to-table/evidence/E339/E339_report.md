# E-339 report: food-system loads for the bigger crop plan, and the Earth twin cooling re-sized (HOLD 164 resolved)

AI safety gate not yet passed; human review required (DR-25).

## Plain-language summary

- The drawings were still using the food-system loads from before the bigger crop plan (DR-87). This run works out the new loads with the same methods that produced the old ones. Each method was first proved by reproducing the old numbers exactly.
- Food system with the bigger crop plan: steady design load 283.4 kW (was 267.8), connected 288.4 kW (was 272.7), peak connected 334.4 kW (was 316.7).
- Earth twin cooling, with E-138's own method: the chillers must reject 291.2 kW (was 275.5). For two of three chillers to carry that, each needs 145.6 kW (was 137.8). On the hottest day the site draws about 410 kW (was about 389).
- HOLD 164 is resolved, and the Earth sheets now show these values (Rev EL). The duty landed inside the range E-336's first rough scaling gave (291.1 to 296.2 kW), at its low end.

## Method and controls

| Control | What it shows | Result |
|---|---|---|
| C1 | On P9 inputs the instrument reproduces E-049, E-058 and C-288: 267.8 / 147.4 / 4.92 / 272.7 / 311.8 / 316.7 kW | Pass (largest difference 0.024 kW) |
| C2 | E-138's cooling code reproduces 275.5 / 100.6 / 376.1 / 388.6 kW on its own inputs | Pass |
| C3 | Doubling every crop area doubles lighting and design exactly | Pass |
| C4 (amendment 1) | E-094's energy and solar code reproduces 2,346 / 1,291 MWh and 1,386 to 1,488 / 763 to 819 kWp | Pass |
| C5 (amendment 2) | E-094's water code reproduces 9.5 / 5.2 t/d | Pass |

Methods, unchanged: lighting from each crop's daily light need and LED efficacy (E-049), non-lighting allowance per lit m2 (E-048), peaks with every light in a crop's area on at once using BVAD photoperiods (E-058), commons from E-049 R3, cooling from E-138 R2 and R4, energy and water from E-094. Inputs: the P10 crop areas and inedible biomass from E-213's chosen option (DR-87).

## Results (bigger crop plan)

| Item | Before DR-87 | Now (E-339) |
|---|---|---|
| Growth design load (kW) | 267.8 | 283.4 |
| Growth target load (kW) | 147.4 | 157.6 |
| Peak design, all lights on (kW) | 311.8 | 329.4 |
| Commons (kW) | 4.92 | 5.00 |
| Connected design load (kW) | 272.7 | 288.4 |
| Peak connected (kW) | 316.7 | 334.4 |
| Earth heat to reject, with harvest (kW) | 275.5 | 291.2 |
| Each of three chillers (kW of cooling) | 137.8 | 145.6 |
| Chiller power, 40 degC day (kW) | 100.6 | 106.3 |
| Heat out of the condensers (kW) | 376.1 | 397.5 |
| Site load, design day (kW) | 388.6 | 410.4 (410.9 if harvest scales with area) |
| Energy per year, design (MWh) | 2,346 | 2,483 |
| Solar to match design energy (kWp) | 1,386 to 1,488 | 1,466 to 1,574 |
| Evaporative water, if a tower were used (t/d) | 9.5 | 10.1 |

## Caught by the release sweep

The stale-value sweep after publishing found the Earth 3D scene still naming the chillers 137.8 kW (record T11 and the three chiller objects). Fixed before the release was committed: they now read 145.6 kW, with the old value noted.

## What is not claimed

- Harvest load is still E-134's 7.72 kW; its re-size is HOLD 156. Scaling it with lit area adds only 0.5 kW to the site load.
- Chiller selection (HOLD 119) and coolant temperature (HOLD 120) are unchanged assumptions behind the chiller efficiency.
- Panel and feeder loads are not re-sized here (HOLD 151 stays open). The 334.4 kW peak is not yet reconciled with the 337 kW main bus (OI-263).
- Amendments 1 and 2 were added after the P10 run, to carry D-202's energy and D-402's water rows. Each reuses E-094's code unchanged with its own reproduction control, so they add no choice that could steer a result.

Files: E339 folder (prereg, amendments, e339_run.py, e339_energy.py, e339_water.py, results_E339.json, provenance_el.py).
