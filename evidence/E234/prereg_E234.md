# E-234 preregistration: split the base line M-01 by subsystem (OI-270)

AI safety gate not passed; human review required (DR-25). Written by Claude [CL] on 2026-12-02 before e234_run.py was run.

Plain-language summary: the biggest line in the mass register, M-01 (about 201 t on the Moon, 209 t on Mars), is one lump. This step rebuilds it from the record, piece by piece, and puts each piece under one subsystem (structure, crop hardware, lighting, power generation, power distribution and storage, thermal, kitchen, crew time and so on). The pieces must add back to M-01.

What I am measuring with (frozen in FROZEN_HASHES_E234.txt before the run): the P9 base parts re-run from E-046's own pipeline in a scratch copy (p9_parts_rerun.json; same code, one added output line that saves the parts), E-034's frozen factors, E-071's DR-44 and DR-46 sizing, E-156's results, the chain-step file chain_steps_E234.json (values as published in each experiment's results), and e234_run.py.

Disclosure: before writing this I had already seen that the base parts sum to 117.119 t (Moon) and 126.496 t (Mars), and I added up the chain steps roughly while compiling them. The tolerance below was chosen because the chain steps are published to 0.01 t or coarser and about 13 steps are involved.

Decision rules:
- R1 reconciliation: the subsystem lines add to M-01 (201.173 t Moon, 209.073 t Mars) within 0.10 t. The difference is reported as its own line ("rounding in published chain steps").
- R2 one home: every piece is assigned to exactly one subsystem.
- R3 report each subsystem's mass and share of M-01 for both bodies, whatever they are.
- R4 the growth-hardware part of the base must itself split exactly into area mass, lighting fixtures, volume, power and heat-rejection charges (within 0.001 t).

Controls:
- C1 the re-run reproduces E-046's published base totals (117.1188 t Moon, 126.4959 t Mars) within 0.001 t.
- C2 the chain through DR-61 reproduces E-157's published 200.9 t (Moon) and 208.6 t (Mars) when rounded.
- C3 decoy: the same split with the DR-61 power-share removal left out (power charged twice) must miss R1 by more than 10 t.
If any control fails, the run is VOID.

Limits stated in advance: this splits the last P9 total only; the P10 changes (M-02 to M-06) stay as their own lines. Assigning a piece to a subsystem is a bookkeeping choice [CL] where a charge serves several (for example the volume charge covers every room).
