# E-438 preregistration: T0 crop timing (OI-553, DR-163)
AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices.

**Disclosure:** I read the source figures while finding them, and I formed a rough sense of the counts. The rules below are fixed before running the count.

**Question:** how many seed-to-seed wheat generations, and how many lettuce harvests, fit in one 135-day run (APH's experiment length) and in a year of continuous Phase 3 presence?

**Generation time (seed sown to next seed ready to sow), three independent looks:**
- **L1, production timing:** wheat grown to full maturity at our crop plan's BVAD growth period (75 to 90 d), plus 4 to 9 d of seed handling [CL].
- **L2, speed breeding, generic spring wheat:** anthesis at 35 to 39 d, harvest 14 d after anthesis, then 3 to 5 d drying and a 4 d chill.
- **L3, Apogee:** anthesis at 25 d, then the same harvest and handling as L2. Variant L3b harvests at 28 d after anthesis for full seed viability.

**Counting:** complete generations = floor(days / generation time). Low and high are reported. Lettuce harvests = floor(days / 28).

**Rules (fixed now):**
- **R1:** report the generations per run and per year for every look.
- **R2:** "multigenerational within one 135-day run" holds for a look if its slowest case gives at least 2 complete generations. That means seed made in space is sown and grown to new seed.
- **R3:** if L1 fails R2 and L2 or L3 passes, report it plainly. Multigenerational work in a single run then depends on speed-cycling, which costs seed viability and seed count.
- **Control:** look L2's method must reproduce Watson et al.'s own "up to 6 generations per year". The rule is that L2's fastest case gives 5 to 7 per year.
