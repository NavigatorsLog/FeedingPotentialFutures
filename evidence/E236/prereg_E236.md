# E-236 preregistration: split the P10 change lines M-02 to M-06 by subsystem (OI-270)

AI safety gate not passed; human review required (DR-25). Written by Claude [CL] on 2026-12-02 before e236_run.py was run.

Plain-language summary: the base line is now split by subsystem (E-234, confirmed by E-235). The five lines that move it from the P9 crops to the P10 crops (M-02 to M-06, +3.6 t Moon, +4.4 t Mars) are not. This step splits M-02 (the base formula on P10 minus P9) into the same parts the base used, and puts M-03 to M-06 under the one subsystem each already belongs to.

Instrument (frozen in FROZEN_HASHES_E236.txt before the run): e236_run.py; it re-runs E-046's own pipeline in a scratch copy at the P9 share and at E-213's P10 share (0.525 x 3,134.3 / 3,020), with one added output line that saves the parts; E-231's results; E-034's frozen factors; E-235's subsystem names.

Disclosure: I know M-02's totals (4.825 t Moon, 5.715 t Mars) from E-231 and the P9 parts from E-234 and E-235. The split of M-02 itself has not been computed before this run.

Decision rules:
- R1 the parts of M-02 add to E-231's M-02 within 0.01 t on both bodies.
- R2 the growth-hardware part of M-02 splits exactly into area mass, lighting, volume, power and heat-rejection changes (within 0.001 t).
- R3 assignments, fixed now: M-03 (old volume credit scaled) and M-04 (rooms lengthened, DR-88) to structure and volume; M-05 (habitat and thermal losses on the extra power) to thermal; M-06 (power-share removal on the extra power) to power generation.
- R4 report the P10 subsystem totals (E-235 base split plus these lines) for both bodies, whatever they are.

Controls:
- C1 the P9 re-run reproduces E-046's base parts (117.1188 t Moon, 126.4959 t Mars) within 0.001 t.
- C2 the P10 re-run reproduces E-213's P10 totals (121.9434 t Moon, 132.2108 t Mars) within 0.001 t.
- C3 decoy: E-213's 50%-share decoy option (K2) must give a negative M-02 on both bodies.
If any control fails the run is VOID. Reported either way.

Limits stated in advance: one desk look (maturity 1) until an independent second look; the post-E-181 ranges (M-07 to M-19) are not assigned here.
