# E-233 preregistration: cost the post-E-181 hardware lines (OI-270 step 2, continued)

AI safety gate not passed; human review required (DR-25). Written by Claude [CL] on 2026-12-02 before e233_run.py was run.

Plain-language summary: E-232 found nine lines inside the mass boundary with no mass. This step either shows a line is already paid for by a term in the base formula, or gives it a low-to-high range from the sizes the record already has. The answer is a range, not one number.

What I am measuring with (frozen in FROZEN_HASHES_E233.txt before the run): inputs_E233.json (quantities from the cited experiments; brackets marked [CL]), e233_run.py, the copied base formula (base_formula_e034_copy.py, base_inputs_e034_copy.json) and E-066's results.

Disclosure: while choosing the brackets I added them up roughly in my head (about 2 to 4 t on the Moon). The materiality rule below was then set from the project's own practice, not tuned to that sum: E-230 was about 1.0 t (0.5%) high and was corrected, so 0.5% is the size the project already treats as worth fixing.

Decision rules:
- R1 inside the base: a line counts as already paid for only if the frozen base formula contains the named term (thermal_kg_kwth for the coolant loops M-12; thermal_oxidizer_kg for the oxidizer core in M-11; fertilizer=FERT for the salts M-16). If the term is missing, the line is costed instead.
- R2 range: every other in-boundary line gets a low and high mass from its quantities and brackets, plus any added design power at 76 kg/kWe (Moon) and 87 kg/kWe (Mars).
- R3 materiality: the added lines are MATERIAL if the low bound exceeds 0.5% of the E-232 costed total (Moon 1.02 t, Mars 1.07 t); otherwise NOT MATERIAL at this maturity. Reported either way.
- R4 the new total is reported as a range (E-232 costed total plus low and high), never as one number.

Controls:
- C1 reproduce: E-066's chosen spares mass reads back as 1,295.6 kg.
- C2 decoy: a planted 500 kg line marked outside the boundary (habitat CO2 removal, by others) must be left out of the sum.
- C3 the R1 check can fail: run against a copy of the base formula with the fertilizer term removed, M-16 must come out "costed", not "inside".
If any control fails, the run is VOID.

Limits stated in advance: brackets for tanks, housings, valves and the dryer are judgment; E-066 spares are on Rev P; the BVAD 70.2 kg/m2 growth-hardware factor may already cover some in-room items (sumps, pumps), which would make the low bound lower; this is not tested here.
