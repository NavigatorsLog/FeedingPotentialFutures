# E-446 preregistration: design check for TP-37, the automatic seed cassette bench test (DR-169)
AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices.

**What is checked:** whether TP-37's decision rule, with its sample size, gets the right verdict often enough. The rule is fixed in TP-37 before this check:
- **PASS** if the lower 95% bound of (cassette minus hand) germination is at least -10 points, at both harvest timings;
- **FAIL** if the upper bound is below -10 points at either timing;
- **otherwise NOT SHOWN**, with one extension of 5 batches, then a final verdict.

**Simulated truths:**
- **T1:** the cassette is as good as hand processing (difference 0).
- **T2:** the cassette is 15 points worse (a real failure).
- **T3:** 10 points worse (the edge).

**Rules (fixed now):**
- **R1:** under T1, PASS at least 80% of the time [CL].
- **R2:** under T2, PASS at most 5% of the time, so a bad cassette rarely slips through.
- **R3:** report T3 as it lands.

If R1 or R2 fails, TP-37's sample size is raised before it is frozen, and the change is reported.

**Model:**
- The independent unit is the batch: one sowing cohort of Apogee.
- Batch germination is the base rate plus a normal batch effect (SD 5 points [CL]). Seeds within a batch are binomial.
- The interval is a bootstrap over batches of the paired difference, using 2,000 resamples.
