# E-566, amendment A1 (2027-01-01), written after the list and the floor search, before the model is built and judged
AI safety gate not yet passed; human review required (DR-25). [CL] = Claude's choice.

**What I know now.** The list: 19 machines or vessels, 11 lines and 20 valves of the commons are not in the 3D model (P1 right). The search: L1 finds no place in 30,000 tries, L2 passes at 1.10 m more, L3 at 0.35 m. The rule takes the first that passes: **L2, 1.10 m** (P2 right).

**The places** are the ones the search found at 1.10 m, drawn with real sizes instead of 5 cm cells: the burner TOX-C1 goes to the outer wall, its door to the side; the nitrifier takes the burner's old place; the hopper stands against the digester; the press stands at the corridor side; the ash tank and the nitrogen bottle stand at the new wall. `place566.py` applies the same test at 1 cm.

**Changed or made exact before judging**
1. The box EN-C1-03 opens in its right half only, because the burner stands before the left half. So everything in it that needs a hand stands in the right front corner.
2. Flow order, where D-500 and D-501 differ: gas goes digester, scrubber, check valve, shut-off, **arrestor, burner**; exhaust goes burner box, fan, catalyst, sorbent, A-C1-01.
3. Rule 3, reach: from the floor or from a step of at most 1.2 m (DR-242).
4. **Liquids:** no sheet has anything that moves the digestate, the press liquor or the returned plant food. Three small pumps are added: P-BR-C1, P-PR-C1, P-RN-C1. The line from the nitrifier to the ash tank runs by its own weight. New line numbers: NS-C1-03 to NS-C1-06.
5. **Mill:** D-500 has cleaner and fan inside the mill's box. They go in its lower half, behind a door.
6. **Vents (rule 6) also have to come out above the soil.** While measuring I saw that the relief valves of the four growth rooms end 4.33 m above the room's axis, and the soil over a room reaches 4.43 m on Mars and more on the Moon. They are checked too and raised if they end in the soil.
7. The cutter and the peanut sheller stand on the work table already, without their names; they get them.
8. HV-... isolation valves of the five vents are new tags (D-620 note 4 asks for them).

**Judged by** `fit566.py` on the finished model (written after this note, hashed before its first run).
