# E-473: how often does someone die when crops are planted on arrival? (OI-564)

Date 2026-12-28. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices.

## Plain-language summary

- **Nobody died in 30 new simulated missions.** 20 planted on arrival, 10 planted 132 days ahead. Each ran 513.75 days with 15 crew.
- **So the one death that failed the plant-on-arrival plan in E-289 looks like a rare event,** not a steady fault. It happened in 1 of 26 missions counting every run so far.
- **That does not make the plan safe.** With 20 clean missions, the true rate could still be as high as 17%. This simulator can't rule out a risk that would be far too high for a real crew.
- **Planting ahead still does better on food:** a larger share of calories is grown.

## Results

| | Planted on arrival (D1) | Planted 132 days ahead (D2) |
|---|---|---|
| New missions | 20 | 10 |
| Missions with a death | **0** | **0** |
| 95% range for the true rate | 0 to 17% | 0 to 31% |
| Every run so far (follow-up look only) | 1 of 26 (0.1 to 20%) | 0 of 16 (0 to 21%) |
| Lowest drinking water (kg) | 4,988 to 9,972 | 4,551 to 10,698 |
| Grown share of calories | 42 to 46% | 56 to 60% |

- **Rule (fixed before the runs):** planting on arrival is called riskier only if its whole range lies above the other arm's rate. It does not, so **the two are not told apart by this many runs.** That is not a finding that they are equally safe.
- **Prediction** (a death in 5% to 30% of planted-on-arrival missions): **wrong**, there were none.
- **All 30 runs finished.** The number was fixed in advance, with no early stopping.

- **A loose end from E-472 closes.** Its three planted-ahead reruns all had less water left than any recorded run. Ten more now span 4,551 to 10,698 kg, which covers both, so that was ordinary spread.

## Limits

- **The one death came from the old simulator build, which is lost.** The rebuilt one has had none in 23 planted-on-arrival missions. The rebuild matched the old one on every outcome checked in E-472, but a small difference in rare events can't be ruled out. The chance of seeing this split by luck alone is about 12%.
- The cause of that death was not archived, so it can't be studied. From now on each run's deaths, causes and printed risks are saved.
- BioSim's crew deaths follow its own random rules. They are not a medical forecast.
- One simulator, one design point, maturity 1.

## What this changes [CL]

1. **E-289's recorded verdict stays as it was.** This is a note beside it, not a rewrite.
2. **OI-564 is answered as far as this simulator can answer it.** Showing a rate under 1% would take about 300 clean missions, roughly 7 hours of computing. That is possible, but it would only test BioSim's own rules, so it is not next in line.
3. **The reason to plant ahead is food,** not a proven difference in deaths.
