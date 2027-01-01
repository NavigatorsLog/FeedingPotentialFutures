# E-561, amendment A2: after the first sums, before the routes

Written 2026-12-31 after run_E561.py had run once (results_E561_v1.json) and before any route was placed. AI safety gate not yet passed; human review required (DR-25).

1. **Numbers that stood in the script and not in the inputs** (DR-136 missed): trays weigh 1.5 times the bare tray, for the metal divider, brackets and covers [CL]; cables inside the harvest cell 60 g a metre [CL]; UV lamps 0.03 kW (condensate) and 0.015 kW (water panels). They are now in inputs_A2.json. They do not change which option wins.
2. **Which end of a lamp is fed.** The first sums fed the near half of each rack from its far end, 4.8 m too long. The near half is fed at the end by the panel, z = -6.26, the far half at z = +1.46; both places are free in the model.
3. **The harvest panel** PNL-HV-Gn and its controller hang on the wall strip, which passes right above the cutting table, so their cables lie in the strip on the right and not in the overhead tray.
4. **The wall strip** moves from 3.64 to 3.56 m, because the liner starts at 3.61.
5. **Control of rule 2.** Five of the six circuits of D-412 come out as printed. The sixth, the harvest controller, draws 2.2 A; the rule gives a 3 A breaker and D-412 prints 4 A. The wire is the same. The reason for 4 A is not in the report of E-183, whose script is not in the repository. As the rule is written the control FAILS on that circuit. I keep 4 A on D-412 (the wire carries it with room to spare) and report the miss.
6. **Places of the two cables ends above** are judged in the 3D model like everything else: no exception is added to rule 7.
