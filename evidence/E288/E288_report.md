# E-288 report: the residue route works mechanically but returns too little carbon, and the reason is a sixth BioSim bug

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04. Preregistration prereg_E288.md (70bcd77f), frozen before the runs together with the runner, jar, patch, model and parameters (FROZEN_HASHES_E288.txt).

**Verdict:**
- **Arms:** D1 PASS; D2 FAIL (R1 in one run).
- **T17 CONFIRMED:** all residue is burned.
- **H1 FALSE:** the crops were short of CO2.
- **H2 FALSE:** the O2 balance was near zero, not negative in every run.
- **Confounded:** a BioSim bug found after the runs (below) under-delivered the residue. These results do not test the design's residue route fairly.

## In plain words
- **The route now behaves physically.**
  - The processor sends the inedible dry matter to the waste stream.
  - The oxidizer burns only what it receives, at 35 mol of O2 per kg.
  - All residue was burned, and no stand-in CO2 was used after arrival.
- **It did not give the crops enough CO2.**
  - Growth rooms spent 10 to 43% of mission hours below 400 ppm.
  - Crop calories fell, most with pre-planting: 11,900 to 15,400 kcal a day, against 23,700 to 25,600 in E-287.
  - Planting on arrival kept everyone alive, but one run ended with no Earth food left.
  - One pre-planting run lost crew.
- **The residue was far smaller than it should be.** The harvest logs show about 7.4 kg a day of inedible dry matter, close to the design's 6.88. But only 2.4 to 2.9 kg a day came out of the processor.
- **The bug.** When BioSim's biomass store passes on part of a harvest, it reduces the leftover's mass but not the water recorded with it. Each later piece is then credited with a share of the full original water again. Water is created from nothing, and the dry residue shrinks to make room.
- **What it means for earlier results.** The bug has likely been adding water since E-280, when large harvests began arriving whole and being split into hourly pieces. So the water margins in E-280 to E-288 are probably overstated.

## Results
| Run | Alive at end | Hours below 400 ppm | Crop kcal/day (E-287) | Residue made / burned (kg/day) | O2 balance (kg/day) | Earth food left |
|---|---|---|---|---|---|---|
| D1 r1 | 15 | 38% | 23,403 (24,608) | 2.90 / 3.38 | +0.41 | 410 kg |
| D1 r2 | 15 | 10% | 18,804 (26,557) | 2.43 / 2.91 | +0.37 | 0 kg |
| D1 r3 | 15 | 38% | 23,066 (26,547) | 2.92 / 3.40 | +0.41 | 424 kg |
| D2 r1 | 15 | 17% | 14,342 (23,675) | 2.76 / 3.30 | -0.52 | 395 kg |
| D2 r2 | 15 | 16% | 15,387 (25,625) | 2.86 / 3.39 | -0.51 | 424 kg |
| D2 r3 | fewer than 15 | 43% | 11,879 (24,381) | 1.78 / 2.15 | -0.26 | 1,789 kg |

- **Residue burned includes crew dry waste** (about 0.5 kg a day), so it exceeds residue made.
- **The model's harvest indices are realistic:** wheat 0.34, white potato 0.65, sweet potato 0.63.

## Next (E-289)
- **Fix the bug:** reduce the leftover's water in step with its mass.
- **Check two balances with a ledger:**
  - the processor's returned water should equal the inedible water harvested;
  - the residue should equal the inedible dry matter harvested.
- **Rerun both planting plans with the residue route.**
- **Look again at the water and food margins,** since the created water was helping.

## Files
- prereg_E288.md, FROZEN_HASHES_E288.txt, residue_route.patch, run_e288.py, server.py, pkg/ (config v0.6.5), dev_log_E288.md, results_E288.json, run_D{1,2}_r1..3.json, trace_E288_*.json, server logs.
