# E-243 preregistration: independent blind recompute of E-242 (drain-down nitrogen hazard)

AI safety gate not passed; human review required (DR-25). Written by Claude [CL] on 2026-12-03 after E-242 came out VOID (its known-answer control C3 was set with 20.95% O2 where the NASA example uses 21%) and before the independent analyst was started.

Plain-language summary: E-242's numbers are post hoc because one of its checks was set wrong. A second analyst who has not seen E-242's numbers recomputes them from the inputs alone. If they agree, the numbers get a second independent look.

Instrument: an independent general-purpose agent given only agent_prompt_E243.md (inputs, the PIO2 formula, the half-sphere puff model, thresholds). It writes work/independent_E243.json. It may not read /home/claude/m2t_research/E242 or any results file.
Comparison script: compare_E243.py (frozen with this file).

Decision rules:
- R1 AGREE if every figure matches E-242's unrounded result within 0.5% relative (room O2 within 0.005 point; radii within 0.02 m).
- R2 If any figure disagrees, the disagreement is reported and traced before the hazard entry uses the number.
Controls:
- C1 the comparison script must flag a planted 5% error in one radius (decoy copy of E-242's results).
- C2 the agent's own sea-level check, using 21% O2 as OCHMO-TB-003 does, must give 149.7 mmHg within 0.1.
Reported either way.
