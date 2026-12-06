# E-302 preregistration: draw DR-94 (commons meal air 670 m3/h) in Rev ED

AI safety gate not passed; human review required (DR-25). Written 2026-12-05 before e302_co2.py was run or Rev ED was built.

**Decision being drawn.** DR-94 (Christopher, 2026-12-05; option chosen by E-301's rule [CL]): habitat air to the commons rises from 300 to 670 m3/h during meals.

**What changes in Rev ED (and nothing else).**
- **D-100 note 8:** the 670 m3/h during meals is added.
- **D-610 IR-09:** "300 m3/h to C1" becomes "300 m3/h to C1, 670 during meals (DR-94)".
- **D-612 commons O2 row:** normal running becomes "down to 33.7% (meals at 670 m3/h)" (E-301: lowest 33.706%). Alarm and trip are unchanged; the rule that an alarm sits at least one sensor error beyond normal still holds (33.4 vs 33.7).
- **D-612 commons CO2 row:** normal running restated from this experiment (below). Alarm and trip are unchanged if the new value stays below the 2.35 mmHg alarm minus one sensor error. Otherwise the run fails.
- **D-612 note 3:** the long-meal sentence is replaced by the DR-94 result.
- **D-004:** revision row. **D-001:** revision box.

**CO2 instrument.** E-191's post-hoc meal model (posthoc_e191.py) with E-191's frozen inputs, run by e302_co2.py (hashed below). Design case: 10 people (8 diners plus 2 cooks [CL], as E-301), 137 min, 670 m3/h. Value reported: end-of-meal ppm (the quantity D-612 used).

**Control (known answer).** The same model at 15 crew and 300 m3/h must give 5,241 ppm end-of-meal (D-612's value) exactly.

**Decision rules.**
- **R1:** the new text is present and the old text is gone. Old text: "down to 33.6% (long meal)", "5,241", "Long meals take the commons to about 126 mmHg".
- **R2:** new CO2 normal running + sensor error (30 ppm + 3%) stays below the 2.35 mmHg alarm.
- **R3 (control on the drawings):** every sheet other than D-001, D-004, D-100, D-610 and D-612 equals Rev EC after normalizing the revision letter.
- **R4:** the E-245 checker (registry extended only with new values) and the frame check pass.
- **R5:** 52 pages.

**Reporting.** The result is reported either way. Maturity: level 3 (recomputed).
