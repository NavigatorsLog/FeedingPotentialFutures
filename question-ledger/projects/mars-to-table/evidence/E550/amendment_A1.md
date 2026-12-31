# E-550, amendment 1 (2026-12-31 13:27 PT) [CL]
AI safety gate not yet passed; human review required (DR-25).

**What was wrong.** The page check of E-525 (which pipe ends near nothing) showed that the drain of the hand-wash sink HWS-C1 comes up through the walking floor at x = 0.90 m. The sink is drawn from x = 0.36 to 0.76 m. judge.py had its footprint as 0.36 to 0.97 m, typed from its neighbours, so rule 3 passed a drain that stands 0.14 m in front of the sink.

**What changes.** judge_A1.py has the footprint measured on the released page (0.36 to 0.76 m by 1.30 to 1.80 m), and a pipe must end at least 10 mm inside a machine, where 10 mm outside was allowed. No other rule moves.

**Order.** This file and judge_A1.py are hashed before a new layout is judged. The old layout c1_5.json is judged first and must fail rule 3 for HWS-C1. Then the drain moves to x = 0.60 m and the new layout must pass every rule.
