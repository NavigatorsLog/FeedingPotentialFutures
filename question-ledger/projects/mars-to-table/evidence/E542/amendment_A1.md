# E-542 and E-543, amendment A1
2026-12-31, 01:26 PST. AI safety gate not yet passed; human review required (DR-25).

1. **E-542's program stopped before it wrote anything:** the burn sum started from an unburnt gas mix that cannot hold so little energy. It now looks for the temperature at which the burnt gas has the energy of the start. The rules, the inputs and everything else in the program stay the same.
2. **E-543 ran (results_E543_first.json). One of my rules left something out.** The rule picks logic F1 (one detector shuts the ducts, two turn the room off), because it gives the least dark time. But in a real fire F1 leaves lamps, fans and heaters on until a second detector answers, and D-600 (SF-04) turns them off at the first. No rule of mine looked at that. I add G6, after seeing the result: **no change may make a drawn safeguard weaker.** F1 fails G6, F0 with P is left. What F1 would save is about a quarter of an hour of darkness a false alarm. [CL]
3. **Added check of the leak sum (it had no control):** the same flow formula, for a growth room with a 100 mm hole, must give the 0.9 to 2.9 minutes to the escape floor of E-475 within that range.
