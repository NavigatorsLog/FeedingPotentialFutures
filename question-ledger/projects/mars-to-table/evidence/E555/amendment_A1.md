# E-555, amendment A1 (after the first run, before the second)

AI safety gate not yet passed; human review required (DR-25). [CL]

**First run (results_E555_first.json): no way passes.** The control repeats E-542 (7.7 and 23.6 h). All three ways fail rule 5 and rule 6. Kept as it is.

1. **A fault in my sum (rule 6).** It took the vent flow that a room at 27 degC needs and let that air come in as dry as in a room at 18 degC. Both cannot be true at once. Each room is now worked out with its own air. The limit stays 5%.
2. **A fault in the design (rule 5).** With one crate in the box a 20 W heater stuck on takes 0.4 h from the alarm at 31 degC to 32 degC. The design changes: a 16 W heater (1.2 times the need, sizes tried now include 14, 16 and 18 W; the margin asked for is 1.15, the same as for the cooler), a second switch in line with it that opens at 30.5 degC, and the alarm at 30 degC.
3. **Rule 5 gets stricter,** as in E-542: the heater sticks on **and** the second switch is already broken. The alarm must still come 1 h before 32 degC.

The other rules, the ways and the choice stay as they were. I know from the first run that W1 and W2 weigh the same and that the tie rule then decides.
