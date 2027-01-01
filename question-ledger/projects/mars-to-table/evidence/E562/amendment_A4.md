# E-562, amendment A4 (written after the final sums of room G1, before those of G2 to G4)

Written 2027-01-01, 05:55 PT. The limits of all rules stay as they are.

1. **What a sleeve slides.** The rule says at most 10 mm either way. My program took the largest slide of any pipe end and doubled it, as if two such ends always met. Room G1 then read 2 x 6.5 = 13.0 mm and failed. Now the two ends that share a sleeve are measured against each other, case by case; an end that meets a tank, a gutter or the wall is measured against that. This turns a fail of room G1 into a pass, so both numbers are reported.
2. **What counts as firm, more exactly.** An arm that stands on the plate of the hatch may end on one of that plate's ribs, 30 mm high. An arm on a floor beam may touch the web of the same beam. Until now my judge counted both as a clash.
3. **The CO2 pipe ends in a boss on the air duct,** so the duct holds that end. My list had it as a free end.
4. **The front rail for the fire pipes sits at 2.73 m,** not 2.76 m: in G3 and G4 two escape lamps hang where I had put it.
5. **The four large cooling pipes of G3 and G4 lie 12 mm apart.** Their clamps are 5 mm thick, not 6.
6. **Hooks, hoses and sleeves** have a judge of their own (hookjudge562.py), with the same 5 mm.

AI safety gate not yet passed; human review required (DR-25).
