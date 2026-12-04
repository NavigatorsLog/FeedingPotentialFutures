# E-268 report: growth-room condensate on a local loop (DR-71) in BioSim

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04. Preregistration prereg_E268.md (c9d25221), frozen before the run with the runner, both configs, the BioSim build and both patches (FROZEN_HASHES_E268.txt).

**Verdict: FAIL, as preregistered. Mechanism test T2: CONFIRMED.**
- With condensate kept on the growth room's own loop, as the design does, the crew live to day 240 instead of day 100.
- They then die: 1 of thirst on day 240 and 14 of starvation on days 241 to 243.

## In plain words
- **Sending the growth-room condensate back on its own loop works.** Almost all of it comes back (99.96%) and nothing piles up at the habitat water processor.
- **The crew live more than twice as long.** They still run out of drinking water on day 130 and of Earth food on day 203.
- **The potatoes now get harvested, but almost none of it becomes food.** 17,724 kg of potato is harvested, yet grown food never passes 43 kg.
- **The water inside the harvested plants is thrown away.** The food processor's water outlet is not connected to anything in the model.
- **The air ran low on oxygen late on (from day 223).** The backup oxygen generator makes oxygen from drinking water, which was gone.

## Rules (B0, full stay, v0.5.0)
| Rule | Result | Pass? |
|---|---|---|
| R1 all 15 alive at end | 0; first death day 240 | no |
| R2 grown food rises, then falls | rose to 78.5 kg peak; no measured fall | no |
| R3' O2 16 to 23 kPa while crew alive | 15.7 to 19.5 kPa; below 16 from day 223 | no |
| R4 potable never zero | zero from day 130 | no |
| R5 CO2 at most 1.0 kPa while crew alive | max 0.26 kPa | yes |

## T2, days 0 to 120: CONFIRMED
- **Dehumidifier output:** 18,402.6 L. **Returned by the condensate unit:** 18,394.8 L (99.96%).
- **Habitat dirty-water store on day 100:** 1.3 L (E-267: 5,272 L).
- **Condensate unit energy, days 0 to 120:** about 6,650 kWh, on its own allowance. That is BioSim's WaterRS energy, not the design's filter and UV (E-187), and is a model artifact.

## Control
- **C1** (v0.4.0, condensate to the habitat processor): crew died of thirst on day 100. PASS.
- **No crop-power-off decoy, by preregistration** (retired after three model-caused failures). That is a limit of this test.

## Where things stood
| Day | Potable | Grey | Shelves | Water in potato plants | Potato harvested (kg wet) | Grown food (kg) | Earth food (kg) |
|---|---|---|---|---|---|---|---|
| 60 | 10,770 | 5,401 | 9,801 | 5,926 | 0 | 0 | 2,338 |
| 120 | 1,712 | 0 | 16,502 | 11,907 | 0 | 7.4 | 1,352 |
| 180 | 0 | 0 | 11,227 | 6,415 | 12,708 | 24.4 | 365 |
| 240 | 0 | 0 | 5,587 | 6,737 | 17,724 | 43.1 | 0 |

- **Harvests to day 240:** white potato 17,724 kg wet (15,785 L of water in it), wheat 575 kg, peanut 99 kg, dry bean 33 kg, tomato 7 kg. Sweet potato and lettuce harvested nothing.
- **The food processor's water output is not connected.** The model config names Grey_Water_Store, but BioSim logs the processor's water producer with no connected store (seen since E-265's flow logs). So the water in harvested plants is discarded. That is observed, not yet traced in code.
- **Grown food stayed in store while the crew starved** (43 kg on day 241). The crew draw grown food first in the config, so why they did not eat it is not explained.

## Either way
- **One run per arm; P9 and A1.**
- **The condensate unit is a stand-in** (BioSim WaterRS on its own power) for the design's filter and UV.
- **Treated condensate joins the single potable store.**

## Next [CL]
- **E-269 (as planned):** hold growth-room CO2 at the design's 1,200 ppm (D-311). Most of the potato distortion traces to the extreme CO2.
- **Then the food chain:**
  - why the food processor's water output is unconnected;
  - why harvested potato becomes almost no food;
  - why stored grown food is not eaten.


## Addendum A (2026-12-04, found while preparing E-277)
- **The injector rule was already on record.** BioSim's same-type rule for movers (dev 1 here) was recorded as C-280 (E-052 A3). That earlier condensate return dropped all recovered water for the same reason. This report should have cited it.
