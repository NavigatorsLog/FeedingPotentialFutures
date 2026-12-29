# E-486 amendment 1 (after control C1 failed)
The first run's control C1 failed by 0.05 to 0.07 h: the inputs carried the first plan's lit areas rounded to 0.1 m2, while E-401 uses E-049's exact areas. E-401 had recorded the very same slip as its own amendment 2, and I repeated it. As preregistered, those results are not used (kept as results_E486_v0_control_failed.json, with inputs_E486_v0.json and FROZEN_E486_v0.txt).

The fix reads the exact first-plan areas. Nothing else changed: same script, same rules, same tolerance. The first plan's areas enter only C1 and the one line about what G4 really held on the first plan, so the per-room answers cannot move. I had seen those answers when I wrote this.
