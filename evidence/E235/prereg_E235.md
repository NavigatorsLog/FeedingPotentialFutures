# E-235 preregistration: independent second look at the M-01 subsystem split (OI-270)

AI safety gate not passed; human review required (DR-25). Written by Claude [CL] on 2026-12-02 before the independent split was made.

Plain-language summary: E-234 split the 201 t base line into subsystems, but its run was VOID (one control was 0.002 t too strict), so the split is an after-the-fact result. This step has a second analyst, who has not seen E-234's numbers, rebuild the split from the original records. If the two agree, the split earns a second independent look (maturity gate); if not, the differences are reported.

Independent unit: a separate AI agent (general-purpose) working only from the original records (E-046 pipeline output, E-034 factors, E-071 sizing, E-156 results, the result files of E-158 to E-181 and E-157's chain). It is told not to open E-234's folder, the register v1.3, the E-234 report or catalog row, or this experiment's folder. It is given the 14 subsystem names and one-line definitions only, no values.

Frozen before the agent runs (FROZEN_HASHES_E235.txt): this preregistration, the agent prompt (agent_prompt_E235.md), the comparison script (e235_compare.py) and a copy of E-234's results.

Decision rules:
- R1 the independent split reconciles to M-01 (201.173 t Moon, 209.073 t Mars) within 0.10 t.
- R2 AGREE if every subsystem differs from E-234 by at most 0.5 t on both bodies; otherwise DISAGREE, and each difference is listed with both analysts' reasons.
- R3 the maturity of the split is raised (second independent look) only if R1 and R2 pass and the controls pass.

Controls (applied to the independent work):
- C1 the independent base before the chain reproduces E-046's 117.12 t (Moon) and 126.50 t (Mars) within 0.01 t.
- C2 corrected from E-234: the chain through DR-61 matches the published 201.0 t (Moon) and 208.6 t (Mars) to the nearest 0.1 t, or the independent analyst explains the difference.
- C3 decoy, run by the comparison script: an E-234 copy with the DR-61 power removal undone must DISAGREE (power generation differs by more than 10 t).
If C3 fails the comparison is VOID.

Reported either way.
