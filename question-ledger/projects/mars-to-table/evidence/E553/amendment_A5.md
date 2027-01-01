# E-553, amendment A5 (written after the layout was accepted and built, before it was judged again)

AI safety gate not yet passed; human review required (DR-25). [CL]

**What I found.** The check of pipe ends in the finished 3D page (ends.py, E-525) says that a cold pipe and a warm pipe of the same cooler group meet. I measured it on the layout in use, sp_4.json. The pipe that brings cold water along the coolers runs straight through the short warm pipe that leaves a cooler, at seven places on the habitat loop at least. The judge missed it: it treats all parts of one group as joined to each other, so nothing inside a group was ever compared.

1. **New rule 9.** Inside a group, a cold pipe (S), a warm pipe (R) and a drain (D) may not come closer than 10 mm to each other, foam to foam, the same gap that rule 6 wants between groups. Pipes of one kind join each other and are excused. A pipe and a cooler are compared as well: a pipe may touch only the cooler that it serves.
2. **Change in the layout.** The warm pipe leaves its long pipe sideways first, 60 mm towards the walkway, and then goes up. Before, it went up at once, through the cold pipe above it. Nothing else moves. The gap by sum is 27 mm.
3. **The far end of the drain under the deck.** It went 0.21 m past the last riser, a dead end where water would stand. It now starts at the last riser.
4. **Order.** First sp_4.json is judged with the new rule. I expect FAIL. Then the new layout is judged once. If it fails, I change the parts, not the rule. The old layout stays on record and serves as the planted fault for rule 9.

Rules 1 to 8 are unchanged.
