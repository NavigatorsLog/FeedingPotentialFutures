# E-442 preregistration: NASA food-safety limits for T0 lettuce (DR-165)
AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices.

**Instrument:** NASA's limits as published (SRC-280), copied into the inputs before use. No other limit is used.

**Rules (fixed now):**
- **R1:** the eat / no-eat rule applies NASA's single-sample and two-sample limits for aerobic plate count, Enterobacteriaceae, Salmonella, yeasts and moulds, and Aspergillus flavus.
- **R2:** the sampling plan (5 samples of 25 g) must take at most 20% of a T0 lettuce harvest [CL]. Otherwise the plan is cut before release.
- **Control:** the R1 rule applied to two synthetic sample sets. A set at Veggie-like counts, below every limit, must pass. A decoy set must fail: every aerobic count below the single-sample limit, but two samples above 1E+04.
