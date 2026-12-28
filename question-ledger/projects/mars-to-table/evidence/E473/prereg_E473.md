# E-473 preregistration (OI-564): how often does someone die when crops are planted on arrival?
AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Fixed before any run.

- **Why:** E-289 failed the plant-on-arrival plan (arm D1) because one crew member died in one of three simulated missions. E-472 reran it and nobody died. One event is not a rate.
- **Instrument:** the rebuilt BioSim (fix10, fingerprint in FROZEN_E473.txt) that matched the recorded results in E-472, with E-289's script and settings unchanged.
- **Independent unit:** one whole simulated mission of 513.75 days with 15 crew.
- **Runs:** 20 new missions of D1 (plant on arrival) and 10 of D2 (planted 132 days ahead) as the fair comparison. Fixed number, no early stopping.
- **Measured:** the share of missions with at least one death, with a 95% exact (Clopper-Pearson) range. Also each death's day, cause, and the risk BioSim printed for it.
- **Decision rule [CL]:**
  - If D1's range lies wholly above D2's share, plant-on-arrival is called riskier in this simulator.
  - Otherwise the two are "not told apart by this many runs". That is not a finding that they are equally safe.
  - Neither arm can be called safe: with 20 clean missions the range still reaches 17%.
- **Prediction [CL]:** D1 has a death in 5% to 30% of missions.
- **Pooling:** the 6 earlier missions per arm (E-289, E-472) are added only as a labelled follow-up look, because one of them is what raised the question.
- **Reported whichever way it lands.** E-289's recorded verdict is not changed by this.
