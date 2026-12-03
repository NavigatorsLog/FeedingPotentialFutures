# E-238 preregistration: replace judgment brackets with catalogue data where found (OI-270)

AI safety gate not passed; human review required (DR-25). Written by Claude [CL] on 2026-12-03 after the catalogue search and before e238_run.py was run.

Plain-language summary: E-233 weighed the CO2 tank, the freeze-protection drain tanks and bottles, and the residue dryer with my own judgment ranges. This step replaces those ranges with ranges built from real catalogue items (Earth hardware, not flight hardware) and checks how much the total moves.

Instrument (frozen in FROZEN_HASHES_E238.txt): vendor_data_E238.json (nine sources, read from search-result text on 2026-12-03, SRC-163 to SRC-171), e238_run.py, and E-233's inputs and results.

Disclosure: I read the catalogue values before writing this; the new brackets below are set from them, not from the outcome.

New brackets (fixed now):
- M-10 CO2 tank for 287 kg CO2: steel high end from SRC-163 (43 to 48 kg empty per 30 kg CO2, 70 to 78 kg per 45 to 50 kg: 1.43 to 1.73 kg tank per kg CO2; high = 1.73); low end = steel low (1.43) x composite ratio 0.5 (SRC-166). Initial charge stays 0 to 287 kg as in E-233.
- M-13 N2 bottles, 2.6 L each: composite 300 bar 0.63 to 0.70 kg per litre (SRC-164, SRC-165); low kept at E-233's 0.5 kg/L because the bottles are rated 10 MPa, not 30 MPa [CL]; high 0.70.
- M-13 drain tanks, 1,620 L in all: 0.20 kg/L (SRC-168, unpressurised stainless) to 0.90 kg/L (SRC-169, 3 bar stainless vessel), because the record does not say whether the drain tanks see N2 pressure.
- M-15 residue dryer hardware: Earth units of this throughput weigh 168 to 200 kg (SRC-170, SRC-171); flight-lightening factor 0.3 to 1.0 [CL]: 50 to 200 kg.
All other lines and the per-kW charges stay as in E-233.

Decision rules:
- R1 report the new added range and the new totals, whatever they are.
- R2 if either end of the added range moves by more than 0.5 t from E-233 (the project's correction threshold), the published total range is updated to E-238's; otherwise E-233's stands and E-238 is recorded as a check.
- C1 control: the script fed E-233's own brackets must reproduce E-233's added range exactly (within 0.001 t).
Reported either way.
