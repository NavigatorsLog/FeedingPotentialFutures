# E-260 preregistration: BioSim runs in this workspace (second try, after Maven Central was allowed), and reproduces E-051's failure

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-03, before cloning, building or running anything. Christopher: "Proceed", then allowed repo.maven.apache.org after E-259 failed on the environment; "Check it again". Identical to prereg_E259.md (c6facc4c) except this header.

## Instrument (fixed now)
- **BioSim:** github.com/scottbell/biosim at commit 9a45d55be7e6efedc2985729933e515f042dd625 (the same commit as E-051), built with `mvn clean package`. It runs as a REST server on 127.0.0.1 inside this workspace only, for computation. It is not a site preview.
- **Model:** m2t_biosim v0.1.2, exactly the zip E-051 ran in run 3 (its sha256 is recorded in FROZEN_HASHES_E259.txt), with the same runner call: scenarios.build(200), and P["earth_food_kg_nominal"] from its params.json.

## Known answer (K1)
All five E-051 run-3 scenarios (B0, B1 lights off 14 d, B2 no water 30 d, B3 plus 3 crew 100 d, B4 EVA doubled) must reproduce, within the tolerances below:

| Quantity | E-051 value | Tolerance |
|---|---|---|
| Maximum crop biomass | 0 | exact |
| Day crew eating stops | 15 (13 for B3) | ±1 day |
| Crew dead | all | exact |
| Day potable water reaches zero | 80 | ±2 days |
| Earth food eaten | about 232 kg | ±3% |

## Decoy (D1)
B0 rerun with the Earth food stock doubled must move the eating-stop day later by at least 5 days. This shows the run computes rather than replays.

## Verdict rule
- **PASS:** K1 holds for all five and D1 moves. BioSim is then usable here, and step 2 (coupling the air loop) can start.
- **FAIL:** the build fails, the server will not start, K1 fails, or D1 does not move. The difference is reported, and step 2 falls back to Christopher's Colab.
- Reported either way.
