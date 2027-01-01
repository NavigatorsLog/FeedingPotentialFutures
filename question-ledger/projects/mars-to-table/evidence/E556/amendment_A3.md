# E-556, amendment A3 (written after the third run, before the fourth)

AI safety gate not yet passed; human review required (DR-25). [CL]

Way F fails (results_E556_A2.json): the lamps lose the same light as before. P7 was wrong. The reason is in the two rules themselves: the lamps start to dim at 0.40 point, but the dampers of a room are fully open only at 0.45. So the lamps dim while the air is still held back.

**New way G.** Like F, and the dampers open from a fifth to full between 0.20 and 0.35 point instead of 0.30 and 0.45. The lamp rule stays.

**Rule, fixed now.** G is taken over E if the four rules of A2 hold, and (5) the rooms' mean flow over the day rises by at most 25% in the case "full, wheat 96, dark 0.3" [CL], because more air carries more water vapour to the habitat (5.7 g a cubic metre, E-522). Otherwise E stays and D-310 keeps its figures.

**What I expect.** P8: the loss at 96 falls below 1%, at 56 to zero, and the mean flow rises by 10 to 20%.

This is the last way I try here.
