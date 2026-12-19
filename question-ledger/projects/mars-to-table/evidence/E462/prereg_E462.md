# E-462 preregistration (DR-181): Mars late or missed flight combined with a crop loss
AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Fixed before the run.

- **Instrument:** E-453's crop-loss shortfall (the E-220 model, unchanged) plus E-457's rule that the stay's regular Earth food (12.29 kg a day) ends on day 514.
- **Independent unit:** one stay with wheat lost on a given day and a fixed power state.
- **R1:** days the reserve lasts after the planned departure, for wheat lost on day 0, 257, 424 or 514, at full power and with one unit out; budgets M4 (2.0 t, 2.5 t) and M2 (3.5 to 3.7 t, 4.0 to 4.2 t), as DR-176 requires.
- **R2:** whether each case reaches the next flight at 275 days.
- **Controls:**
  - C1: with no crop loss, the full-power days equal E-457 (162 days on 2.0 t, 203 on 2.5 t).
  - C2: wheat lost on day 0 at full power uses 0.43 t by departure (E-453 R2).
- **Decoy D1:** losing a crop that is not grown changes nothing.
- **Prediction P1:** the worst loss day for the time after departure is day 424 (the loss runs into the wait).
- **Prediction P2:** M2 with the collapse reserve still reaches 275 days at full power with wheat lost; M4 does not.
