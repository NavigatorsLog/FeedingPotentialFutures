# E-301 preregistration: keep the commons at or above 127 mmHg through meals (OI-337)

AI safety gate not passed; human review required (DR-25). Written 2026-12-05 before e301_meal_o2.py was run.

**Question.** D-612 says long meals take the commons to about 126 mmHg inspired O2 for up to 2 h, below the 127 mmHg floor (OI-337). Christopher approved fixing the air instead of seeking a medical waiver (2026-12-05). What is the smallest fix that keeps the commons at or above 127 mmHg?

**Known before running (disclosed).**
- E-192's dip is 0.25 point. It assumed 15 crew at once at 300 m3/h, steady state, crew only (17.5 mol/h O2).
- D-610 now limits commons meals to two sittings of at most 8 crew.
- E-192 left out the mushroom room's oxygen use: 3.6 kg/d CO2 from E-191, about 3.4 mol/h O2.
- Habitat air arrives at 34.0% +/- 0.2 point (E-192 [CL]).

**Instrument (frozen; e301_meal_o2.py, hashed below).**
- **Room:** well-mixed commons, volume 553 m3, 56.5 kPa, 23 C (molar density about 22.95 mol/m3).
- **Balance:** inflow Q of habitat air at fraction xh, outflow Q at room fraction x, O2 use S(t). V n dx/dt = Q n (xh - x) - S.
- **Integration:** one-second steps from a steady state at the pre-meal load.
- **O2 use:** crew 1.167 mol/h each (E-192: 17.5 mol/h for 15); mushrooms 3.4 mol/h [CL, from E-191's 3.6 kg/d CO2 at RQ 1].
- **Inspired O2:** (P - 47 mmHg) x. The floor of 127 mmHg needs x of at least 33.706%.

**Cases.**
- **Design case:** habitat at band bottom 33.8%; pre-meal 2 crew plus mushrooms; then 10 people (8 diners plus 2 cooks [CL]) for 137 min (two back-to-back sittings, E-191's longest meal).
- **Stress case (sensitivity only):** 15 crew plus mushrooms for 137 min, as E-192 assumed. D-610 now sends full-crew gatherings to the habitat.

**Options compared.**
- **O1** as drawn (300 m3/h): the baseline.
- **O2** meal-time exchange boost: the smallest Q (10 m3/h steps) giving a minimum of at least 127.0 mmHg in the design case.
- **O3** oxygen trim: the injection rate in mol/h, and kg per meal, that gives the same.
- **O4** fewer people per sitting: the largest headcount at 300 m3/h that holds 127.0.

**Decision rule [CL; the direction "fix the air" is Christopher's].**
- Choose O2 if its Q plus the 167 m3/h spine trunk fits the 1,164 m3/h spine duct with at least 20% margin (at most 931 m3/h total).
- Otherwise choose O4 if it keeps at least 6 per sitting.
- O3 only if neither works. It needs a new oxygen line into the commons and creates a local enrichment zone, which the ledger says is not analysed (Q-1789).

**Control (known answer).** With E-192's inputs (17.5 mol/h, 300 m3/h, steady state, xh 34.0%), the model must give a dip of 0.254 point within 1%.

**Reporting.** All options and both cases are reported either way. If O1 already passes in the design case, OI-337's premise is out of date and that is the finding. Maturity: level 3 (recomputed). The headcount and cooks are planning values.
