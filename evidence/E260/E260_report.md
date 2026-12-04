# E-260 report: BioSim in this workspace (second try)

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-03. Preregistered before building or running: prereg_E260.md (7a9efa00; identical to E-259's apart from the header). Frozen: model zip 12223195, metrics_e260.py and run_e260.py (FROZEN_HASHES_E260.txt). BioSim at commit 9a45d55; its own tests pass (5 of 5); jar sha256 221e2548.

**Verdict: FAIL by the preregistered rule. The known answer reproduced exactly, but the decoy did not move. The decoy's failure is itself the useful finding: the crew die of lack of oxygen on day 14, whatever the food stock.**

## Plain-language summary

- **BioSim builds and runs here now.** Re-running last month's model gave exactly the same numbers as the run in Christopher's Colab, scenario by scenario.
- **The check I planted did not behave as planned.** I doubled the Earth food expecting the crew to keep eating longer. They stopped on day 15 anyway.
- **The reason.** BioSim's log says every crew member "died from lack of oxygen" on tick 341 (about day 14), and every crop "died from low CO2" on day 0. Food was never the limit.
  - E-051 had only inferred this cause; the log now confirms it.
  - The model's air system is not connected: nothing supplies the crew oxygen, and nothing carries their CO2 to the crops.
- **Next.** Step 2 is to connect the air loop. That was the plan anyway, and it can be done here.

## Results

| Scenario | Eating stops (day) | Earth food eaten (kg) | Crew dead | Potable water zero (day) | Crop biomass | Matches E-051? |
|---|---|---|---|---|---|---|
| B0 nominal | 15 | 232.9 | 15 of 15 | 80 | 0 | yes |
| B1 lights off 14 d | 15 | 232.3 | 15 of 15 | 80 | 0 | yes |
| B2 no water 30 d | 15 | 234.0 | 15 of 15 | 80 | 0 | yes |
| B3 plus 3 crew, 100 d | 13 | 237.1 | 18 of 18 | 80 | 0 | yes |
| B4 EVA doubled | 15 | 232.5 | 15 of 15 | 80 | 0 | yes |
| D1 decoy: B0 with Earth food doubled | 15 | 232.5 | 15 of 15 | 80 | 0 | did not move (rule: at least 5 days later) |

- **How the numbers were read.** The readout code was first checked on E-051's own saved traces and reproduced its published figures. Earth food came out within 0.4 kg; E-051 read the store's final value and this code reads the daily samples.
- **The cause of death, from the server log:** 15 crew dead of lack of oxygen at tick 341; every crop dead of low CO2 at day 0.

## What went wrong with the decoy

I assumed the crew stopped eating because the food ran out. In fact about 3,090 kg of Earth food was still in the store on day 15. The decoy tested the wrong mechanism, so it could not show what it was meant to show (that the run computes rather than replays). The log does show it computing: 15 separate deaths at tick 341, and a different crew count (18) in B3.

## Deviation [CL]

The preregistration sent a FAIL to Christopher's Colab, but that fallback was written for an environment failure. Here the environment works (exact reproduction), so step 2 continues in this workspace. The FAIL verdict stands as written.

## Limits

- **Same model, same environment.** This only reproduces an old, broken model; it says nothing about the current design (P10 crops, pre-planting).
- **One run per scenario.** BioSim draws its death risks at random; the identical results suggest a fixed seed, but that is not checked.
