# E-236 report: splitting the P10 change lines by subsystem (OI-270)

AI safety gate not passed; human review required (DR-25). Desk bookkeeping by Claude [CL], 2026-12-02. Maturity 1 (one look).

## Plain-language summary

The five lines that take the base from the P9 crops to the P10 crops (+3.6 t Moon, +4.4 t Mars) are now split by subsystem. **Almost all of the P10 increase is heat rejection and crop hardware**: on the Moon, thermal +1.77 t, crop growth hardware +1.08 t, room volume +0.31 t and lighting +0.27 t. Power generation barely moves (-0.02 t), because the reactor fleet is a fixed 44 t and the extra power is charged to it rather than per kW. Added to the confirmed base split, the P10 totals by subsystem now reconcile with E-231 (204.76 t Moon, 213.45 t Mars). The run passed every rule and control set in advance.

## How it was kept honest

- Frozen before running (FROZEN_HASHES_E236.txt): the preregistration, the script, and the E-231, E-235 and E-034 inputs it reads.
- The script re-runs E-046's own pipeline in a scratch copy at the P9 share and at E-213's P10 share, saving the parts.
- C1 the P9 re-run reproduces the base (117.1188 t Moon, 126.4959 t Mars): pass.
- C2 the P10 re-run reproduces E-213's P10 totals (121.9434 t, 132.2108 t): pass.
- C3 decoy: E-213's 50%-share option gives a negative change (-4.48 t Moon, -4.95 t Mars), as it must: pass.
- Disclosed: I knew M-02's totals and the P9 parts beforehand; the split of M-02 itself was new.

## Result (preregistered)

| Subsystem | P10 lines, Moon t | P10 lines, Mars t | P10 total, Moon t | P10 total, Mars t |
|---|---|---|---|---|
| Structure and volume | +0.31 | +0.31 | 53.21 | 53.21 |
| Power generation | -0.02 | -0.03 | 43.66 | 43.61 |
| Thermal | +1.77 | +2.53 | 33.03 | 46.97 |
| Crop growth hardware | +1.08 | +1.08 | 24.94 | 24.94 |
| Kitchen and food stores | 0 | 0 | 13.41 | 13.91 |
| Power distribution | 0 | 0 | 11.59 | 11.59 |
| Crew time | -0.03 | -0.01 | 11.13 | 4.98 |
| Lighting | +0.27 | +0.27 | 3.86 | 3.86 |
| Power storage | 0 | 0 | 3.50 | 3.67 |
| Automation and robots | +0.12 | +0.12 | 2.82 | 2.87 |
| Biomass loop | +0.08 | +0.10 | 1.48 | 1.71 |
| Air, fertilizer, spares (OGA and oxidizer) | 0 | 0 | 2.13 | 2.16 |
| Rounding in published chain steps | | | 0.02 | -0.03 |
| **Total** | **+3.59** | **+4.38** | **204.76** | **213.45** |

R1 M-02's parts add to E-231's M-02 (4.8246 vs 4.825 t Moon; 5.715 vs 5.715 t Mars). R2 the growth-hardware change splits exactly. Verdict: **PASS**.

The base column uses E-235's independent split. The post-E-181 hardware and spares (E-233, 2.0 to 4.0 t) are not yet assigned to subsystems.

## Limits

- One desk look; needs an independent second look before it moves to maturity 2.
- M-05 (losses) and M-06 (power-share removal) are E-231's linear scalings, not re-sized.
- Crew time falls slightly on P10 because the crop mix changes; the base formula books crew hours, not people.
