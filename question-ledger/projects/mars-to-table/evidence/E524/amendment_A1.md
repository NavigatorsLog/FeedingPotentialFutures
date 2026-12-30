# E-524, amendment A1
AI safety gate not yet passed; human review required (DR-25). Written 2026-12-29 19:25 PT, after the first runs and before the final one.

1. **T3 outside.** The ground was cut off at the same distance as the things on it, so rocks at the rim looked loose. The ground is now kept 20 m further out. My old outside check also let the rocks count as their own ground, because it took any large plain mesh as ground.
2. **Added: `ground.py`.** T3 looks only within 95 m. This measures the lowest point of every loose rock, the four reactors, the landing pad and the reactor cable against the ground as drawn, out to the horizon. It was added because 111 of 850 rocks turned out to be in the air. It has no pass line set in advance; the aim was nothing above the ground.
3. **T1 waits until a hatch is fully open.** The first runs stopped after 6 seconds, when most were still opening, because this computer draws slowly. A hatch now counts only when it is open.
4. **T2 also reads which buttons are lit.** The first run called the Moon button dead, because the record of what changed did not include which world is shown.
5. **T2, added after the second run.** Time now stands still while a control is tapped, because some views change by themselves and could hide a dead button. The test then called six dots dead. It had aimed at the middle of a dot's label, and cards left open covered others. It now taps the dot and closes the card first, as a person would. All dots can be reached (45 of 45, `spots.py`).
6. **T1 stands only where there is floor.** The first version stood outside the corridor's near end hatch, where the page rightly refuses to swing a door through someone. That side has no floor, so it is not counted; the corridor side is.
