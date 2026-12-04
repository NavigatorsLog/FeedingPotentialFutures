# E-262 report: recover transpired water and size CO2 removal

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04. Preregistered before any change was run: prereg_E262.md (30bf4b37). Frozen: config.py 4fbfd6fa, params.json c825a3e9, dev log 6398a449, run_e262.py 134a8664. Two development iterations (logged). A diagnostic water trace was run afterwards and is labelled post hoc.

**Verdict: FAIL. CO2 removal now works; water does not. The crew still die of thirst around day 56. The dehumidifier-off control could not be run.**

## Plain-language summary

- **CO2 is fixed.** Habitat CO2 peaked at 0.29 kPa, under NASA's 0.4 kPa limit, where E-261 reached 1.9 kPa.
- **Water is not.** Drinking water ran out by day 56 again.
- **The planned fix could not work in BioSim.** BioSim's dehumidifier only switches on when water vapour makes up more than 52% of the air, a value fixed in its code. Our design recovers condensate at ordinary humidity, so the model's dehumidifiers never ran in the growth rooms. In the habitat they ran only after the air held about 440 litres of water, half the air by mole.
- **The diagnostic trace (post hoc) points somewhere else.** Growth-room humidity stayed at 1.6%. Grey water ran dry by day 25, the dirty-water store stayed empty, and the water processor ran at only 1 to 5 litres an hour. So most of the lost water is not sitting in the growth-room air: it leaves the loop inside BioSim's crop and crew bookkeeping somewhere not yet found.
- **Next (E-263).** Measure first: log every module's actual water flows daily and find the sink before changing anything else.

## Results (nominal run, 513.75 days)

| Rule | Result |
|---|---|
| R1: all crew alive | FAIL: thirst around tick 1,350 (day 56); one starvation death at tick 1,319 |
| R2: grown food rises and is eaten | FAIL: the grown food store rose (max 32.7 kg) but never fell on a daily sample, so grown food was not seen being eaten. Calories consumed read zero at the end, after the deaths |
| R3: O2 16 to 23 kPa | FAIL: 18.4 kPa while the crew lived, then over-filled after their deaths (up to 180.6 kPa) |
| R4: potable water never zero | FAIL |
| R5: habitat CO2 at or below 1.0 kPa | PASS: maximum 0.29 kPa |
| Decoy D2, lights off: no grown food | PASS |
| Control D3, dehumidifiers off | NOT RUN: BioSim's REST interface returns HTTP 500 when asked to change a dehumidifier's air intake, with or without connections. Moot here, since the dehumidifiers never switched on |

## Deviations
- **Development iteration 2 happened during the verdict run.** D3 crashed the runner, so the runner was fixed and re-frozen, and all three cases were rerun. The configuration was unchanged.
- **The diagnostic water trace is post hoc.** It is used for planning only.

## Limits
- **An old model.** Still crop plan P9 and start-up A1.
- **One run per case.**
- **A BioSim limit.** The dehumidifier threshold is in BioSim itself; we do not change BioSim's code, so the deliverable stays compatible with the standard library.
