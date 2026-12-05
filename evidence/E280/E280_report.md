# E-280 report: BioSim stops discarding most of each harvest

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04. Preregistration prereg_E280.md (7282bd77), frozen before the runs together with the runner, model, parameters and jar (FROZEN_HASHES_E280.txt).

**Verdict: FAIL on the preregistered rules (R3prime habitat O2 only). Mechanism CONFIRMED (T12). H1a FALSE, as stated in advance. H1b TRUE.**

## In plain words
- **The leak is plugged.** BioSim used to pass on at most 9.7 kg of each shelf harvest and throw away the rest. With the one rate raised, every kilogram harvested reached the biomass store in all three runs (delivered share 1.000).
- **All 15 crew lived to day 514 in all three runs.** Under the same build without the fix (E-278), only one run in three got there.
- **Water stopped being the problem.** The lowest drinking-water level was 8,800 to 11,700 L, against 0 to 20 L before. By the end, the store had grown to 18,300 to 19,800 L.
- **The crops now feed about 40% of what the crew eat** up to day 200, against 23 to 31% before. All grown food was eaten, and about half the Earth food was left over.
- **Oxygen is now the limit.** Habitat O2 falls at the same steady pace in every run: 19.2 kPa at arrival, below 16 kPa on day 222, 11.8 kPa at the end. That fails R3prime. E-278 F r1, the one control run that lived, showed the same slide to the same 11.7 kPa, so this fix did not cause it.

## Decision rules against outcomes
| Rule | r1 | r2 | r3 |
|---|---|---|---|
| R1 all 15 alive at end | pass | pass | pass |
| R2 grown store rises and falls | pass | pass | pass |
| R3prime habitat O2 16 to 23 kPa while alive | **fail** (11.7 to 19.5) | **fail** | **fail** |
| R4 potable never zero | pass | pass | pass |
| R5 habitat CO2 at most 1.0 kPa | pass (0.20) | pass (0.20) | pass (0.26) |
| T12 delivered share at least 0.90 | 1.000 | 1.000 | 1.000 |

## Against the control (E-278 F, same build without the fix)
| Measure | E-278 F r1 / r2 / r3 | E-280 H r1 / r2 / r3 | Ranges overlap? |
|---|---|---|---|
| First death (mission day) | none / 35 / 73 | none / none / none | yes (both include "none") |
| Alive at end | 15 / 0 / 0 | 15 / 15 / 15 | yes (both include 15) |
| Lowest potable water (L) | 18 / 20 / 0 | 8,810 / 8,913 / 11,730 | **no** |
| Grown share to day 200 or first death | 0.231 / n.a. / 0.307 | 0.396 / 0.398 / 0.404 | **no** (H1b TRUE) |
| Harvest delivered to store (kg) | about 9% of harvest (E-279 estimate) | 66,535 / 65,917 / 76,911 (100%) | n.a. |

- **H1a (first death later than every control run) is FALSE, as stated in advance.** Control r1 already lived to the end, so H1a could not come out TRUE.
- **Under the replicate rule I make no survival claim:** the alive-at-end ranges overlap at 15.
- **What the evidence does support, with ranges that do not overlap:** the water margin and the grown share both rose.

## What this explains
- **E-279's "6,500 L lost in the food chain" was this limit.** The harvested water was thrown away at the hand-off to the biomass store, before it reached the processor. An addendum is added to E-279.
- **It is also a likely explanation for E-268 and E-273, where big harvests became little food.** That is not yet checked against those runs, so it stays a likely explanation.

## Still open
- **Habitat O2 slide.** It is about 0.014 kPa a day, identical across runs, so it looks like a steady deficit rather than chance. Water is no longer short, so it is probably not the O2 maker going dry. That is not yet checked.
- **Growth-room CO2 in band during the mission** varied a lot: 78%, 78% and 24%. Habitat CO2 stayed safe.
- **The 800 to 2,700 L of uncounted crop uptake** (E-279) was not addressed.
- **Grown share is 40%,** against the E-258 design figure of 52.5%.

## Maturity
- **The mechanism has been seen in development plus three runs of one build.** That is one independent look, so it stays at "observed in this build".
- **It is also a BioSim source finding** that the BioSim maintainers have not reviewed. It is a candidate for a short issue, which he would post if he chooses.

## Files
- prereg_E280.md, FROZEN_HASHES_E280.txt, run_e280.py, server.py, pkg/ (config v0.6.2), dev_log_E280.md, results_E280.json, run_H_r1..3.json, trace_E280_H_r1..3.json, server logs.


## Addendum, 2026-12-04 (E-282)
These runs gave the crew 3.3 times the design's Earth food: BioSim counts the Earth store as wheat (3,300 kcal/kg), not the 1,000 kcal/kg that C-271 assumed. The harvest-limit mechanism (T12) stands. The survival result (15 of 15) and the "grown share" (a share by food mass, not calories) do not describe the design. With the Earth food corrected (E-282), every crew starves after about day 336.
