# E-550: the pipes of the corridor coolers and of the galley
Written 2026-12-31, before any layout was judged. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices.

**The question.** The sheets give the corridor 16 small air coolers: 11 on the habitat's cooling water and 5 on the emergency loop (D-205, D-206). The 3D model shows 11, and no pipe reaches any of them. In the galley six machines use water. Only the sink has a pipe, and no drain is drawn. Is there room for all of it, and does the water run off on the Moon?

**What I measure with.** check_E544.py, unchanged, for space, doors, heads, hands and speeds. ends.py on the finished page for pipe ends. A sum for the drains: how much water a sloping pipe half full carries (Manning), with the gravity of each world.

**Rules. I count it a win only if all hold.**
1. *All 16 coolers* stand in the model, 5, 3 and 3 on the habitat loop and 2, 1 and 2 on the emergency loop, in their own corridor piece.
2. *There and back.* Each cooler has a pipe from its main and one back to the other main of the same loop. Each group has a hand valve on both.
3. *Galley.* Each of the six machines has a supply pipe from W-C1-01. Each of the five that drain has a drain to TK-WW-C1.
4. *Drains only fall,* at least 1/4 inch a foot, and end 25 mm above the funnel of the tank.
5. *On the Moon* the shared drain, half full, carries the oven's 0.42 L/s. If not, a bigger pipe or a steeper one, in that order.
6. *The rules of E-544* that apply: 10 mm between things, 20 mm to a door in any position, 2.03 m over the walkway, a hand on every valve, no water over an open cable tray, at most 1.5 m/s.
7. *In the page:* no pipe end that stops at nothing, nobody walks through a pipe, a phone draws at most 600,000 triangles.

**Fair comparison.** The released page goes through the same count. I expect it to fail rules 1, 2, 3 and 4.

**Planted faults** the check must catch: a cooler with no way back; a drain that rises 20 mm; a cooler 5 mm from a door's swing.

**My guesses:** P1 the five missing coolers fit without moving any of the eleven. P2 at least one of the eleven must move, because the cooling mains end before it (that would make P1 wrong in part). P3 a 38 mm drain at the smallest slope is too small on the Moon and fine on Earth. P4 the phone limit is what hurts most.

**Reported, not judged.** Whether the coolers drip: water of 17 C against the dew point of the warmest, dampest air the crew limits allow.

**What it can't show:** noise, leaks, real cooling in thin air (HOLD 137), how grease and flour settle in a drain in low gravity, brackets.

If it fails I report that and what I tried.
