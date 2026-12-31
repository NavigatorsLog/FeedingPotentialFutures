# E-549: how the fire water gets through the wall of every room, and whether each nozzle gets its pressure
Written 2026-12-31 11:28 PT, before any layout was judged and before the page was measured with the new ruler. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices.

**The question.** E-541 drew two sets of bottles, mains in the corridor and 159 nozzles. The pipe stops at the wall of each room, too close to the edge of the plate (OI-636). While reading the model for this plan I saw more: inside the rooms the mist lines begin at the round end wall, so between corridor and room they would run outside, in the soil and the cold. The same holds for the pipe from each set of bottles to the corridor. So no drawn pipe carries water from a set to a room.

**What I measure with.** water_E549.py reads every fire pipe from the finished 3D page, joins runs whose ends meet, and follows the water from each set. It also works out the pressure at each nozzle with the pipes as drawn. check_E544.py, unchanged, judges space, doors, heads and hands.

**Rules. I count it a win only if all hold.**
1. *The water arrives.* From either set alone, drawn pipe leads to every one of the 159 nozzles. Two runs are joined if an end lies within 5 mm of the other's middle line.
2. *It stays inside.* No point of any fire pipe lies outside the corridor, the necks of the doors, or the rooms.
3. *One hole a branch, in the plate.* At least 25 mm of metal to every other hole and to the edge.
4. *Enough pressure.* With one set at 62 bar, every nozzle has at least 50 bar when 2 are open and when the 9 nearest together are open, for the worst such group in every space. Drawn length counts one and a half times, for bends and valves (E-541).
5. *The rules of E-544 that apply:* 10 mm to everything, 20 mm to a door in any position, 2.03 m over the walkway, a hand on every valve, no water over an open cable tray.
6. *No nozzle moves:* the places of E-541, to 1 mm.
7. *In the page:* nobody walks through a pipe, no swinging door touches one, a phone draws at most 600,000 triangles.

**Fair comparison.** The released page (Rev GO) goes through the same ruler. I expect it to fail rules 1 and 2. If it passes, the ruler is wrong.

**Planted faults** the ruler must catch: the hole where the pipe ends today (1.19 m to the side, 1.50 m up); 12.7 mm pipe for the branches; one run taken out of a room.

**Sums checked first:** one straight pipe must give the loss that E-541's own formula gives, to 0.1 bar.

**If rule 4 fails,** the remedies come in this order: the cross line of a growth room in 25.4 mm; a second feed at its other end; set pressure up to 66 bar. The rule does not move.

**My guesses:** P1 one hole at 1.14 m to the side and 1.50 m up does it at all five doors. P2 40 to 80 m more pipe, 30 to 70 kg. P3 with nine open the worst nozzle has 50 to 53 bar. P4 the worst nozzles are in the cellar.

**What it can't show:** real valves and nozzles, water hammer, freezing, whether nine is the right number (OI-632).

If it fails I report that and what I tried.
