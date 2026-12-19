# E-464 preregistration (OI-306, OI-559): Mars resupply and rescue timing, and a Mars food margin option
AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Fixed before the run.

- **Question:** when can help from Earth reach a Mars crew, and how big would a per-flight food margin have to be to bridge the wait?
- **Instrument:** Part A is launch-window arithmetic on the inputs (synodic period 780 days, transit 180, 210 or 275 days, Mars departure fixed at day 789 after the Earth window [CL]). Part B reruns E-462's frozen model (E-453 shortfall(), unchanged) and finds the smallest extra food mass that makes each reserve last to the next flight.
- **Independent unit:** one stay with a fixed transit length, power state and crop case.
- **R1 (Part A):** for each transit: stay day of the next Earth window, stay day the next flight lands, days after planned departure (that flight on time, and also missed), whether any Earth help can land before planned departure, and the call-by stay day for extra cargo (60 or 365 days lead [CL]).
- **R2 (Part B):** margin (kg and days of Earth food) needed for M4, M4 with collapse, M2 and M2 with collapse to reach 171, 201, 266 and 275 days, at full power and with one unit out, with no crop loss and with wheat lost on its worst day; light tiers paused and avg_high.
- **Labels [CL]:** a margin of 369 kg or less is "Moon-margin scale" (DR-91); over 1.5 t is "heavy".
- **Controls:** C1: with no margin, Part B gives E-462's days (M4 full power wheat lost: 127; M2 with collapse, paused: 291). C2: with no crop loss and no margin, full power gives E-457's 162 and 203 days.
- **Decoy D1:** a target of 0 days needs no margin in any case.
- **Prediction P1:** with any transit from 180 to 275 days, no help from Earth can land before planned departure.
- **Prediction P2:** at full power with wheat lost, M4 needs 1.6 to 1.8 t of margin to reach 266 days.
- **Prediction P3:** with one unit out and wheat lost, even M2 with collapse needs more than 1.0 t to reach 266 days.
- **Reported either way;** both M4 and M2 results are reported (DR-176), with and without the collapse reserve (DR-166).
