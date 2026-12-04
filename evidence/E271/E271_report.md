# E-271 report: BioSim loader fix connects the food processor's water outlet

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04. Preregistration prereg_E271.md (5baa055a), frozen before the run with the runner, both BioSim builds and all patches (FROZEN_HASHES_E271.txt).

**Verdict: FAIL, as preregistered. Mechanism test T5: CONFIRMED.**
- **A third BioSim bug, now fixed:** water inside harvested plants is now returned instead of thrown away. That is 438 L by day 165 and 1,646 L over the stay.
- **The bigger finding: single runs cannot be trusted for survival-day claims in this model.** The control reran E-270's exact build and settings, and its crew died of thirst on day 169. E-270's own run lived to day 235.

## In plain words
- **The third bug.** BioSim's rules say every food processor must have a water outlet, but the program that reads the settings skipped that line, so the water from processing harvests went nowhere. One added case fixes it.
- **Water on a knife edge.** The model is balanced so finely that the small random variation BioSim has between runs decides whether drinking water bottoms out at about 17 litres and holds, or hits zero.
  - Same build, two runs: death on day 169 in one and day 235 in the other.
  - So comparing death days between single runs (E-268 to E-271) says little.
  - E-270's "two months longer" is struck. From now on survival claims will use repeated runs.
- **This run.** The crew lived to day 237 and then starved after the Earth food ran out. Grown food was about 15% of what they ate.

## Rules (B0, full stay)
| Rule | Result | Pass? |
|---|---|---|
| R1 all 15 alive at end | 0; starvation on days 237 to 248 | no |
| R2 grown food rises, then falls | yes | yes |
| R3' O2 16 to 23 kPa while crew alive | 15.7 to 20.6 kPa | no |
| R4 potable never zero | reached zero | no |
| R5 habitat CO2 at most 1.0 kPa while crew alive | max 0.20 kPa | yes |

## T5: CONFIRMED
- **Food processor water returned to grey,** days 0 to 165: 437.7 L (rule: at least 100). Over the stay: 1,645.6 L.
- **C1 (E-270 build):** 0 L. PASS.

## Run-to-run spread, same build (E-270 build, v0.5.0, controller)
| Run | Potable day 150 | Potable day 170 | First death |
|---|---|---|---|
| E-270 B0 | 18 L | 17 L | day 235, starvation |
| E-271 C1 | 2,177 L | 0 L | day 169, thirst (all 15) |

- **This run (fixed build):** potable 2,487 L on day 150, about 19 L from day 180; first death day 237, starvation.
- **Grown food:** the crew ate 325 kg of grown food by day 165 and about 600 kg over the stay. The Earth food was all eaten.

## Either way
- **One run per arm.** Survival day is not comparable across single runs (above).
- **P9 and A1.**
- **The CO2 controller still lags** (E-269).

## Next [CL]
- **Step 3 of the BioSim plan, with replicates (at least 3 runs per arm):**
  - P10 layout and pre-planting (DR-93) against P9 and A1;
  - the grown share compared with E-258's 52.5%.
- **Before that, a CO2 controller that holds the band.** One change, with its own replicates.
- **Third BioSim issue draft:** evidence/E271.


## Addendum A (2026-12-04, found while preparing E-277)
- **The symptom was already on record.** The zero water output from the food processor was recorded as C-277 (E-052 A2), with the note "why the processor returns no inedible water not yet traced".
- **This report traces it** to the loader's missing waterProducer case.
