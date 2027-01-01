# E-555: a warm place for new sweet potatoes

Navigator's Log R&D, 2026-12-31. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Written before anything was computed. Belongs to OI-615 and DR-210.

**Question.** New sweet potatoes want 4 to 7 days at 27 to 29.4 degC in damp air, then 14 degC. DR-210 puts a "warm box" in the root store. Nobody has sized it, and E-542 noted that its model of the root store left it out. Where should it be, how is it heated, and does the root store still work?

**What I measure with.** One heat balance for the warm part and one for the cool part, hour by hour, with the roots' own heat (left out in E-542), the fresh roots that go in each day, and the water in the air. Inputs with sources: inputs_E555.json.

**Ways compared.**
- W1 the warm part at the bottom of the root store, under the cool part
- W2 the warm part at the top of the root store, above the cool part
- W3 a box of its own beside it
- Decoys that must fail: D1 no warm place, all at 14 degC. D2 in the drying cabinet (35 degC, dry air at 20 to 30%).

**A way passes only if all of these hold**, in a room at 18 and at 27 degC and with the roots giving off little or much heat:
1. The roots stay at 27 to 29.4 degC in the middle of the box, and never over 32.
2. The air stays at 85 to 95% humidity, and no wall or lid above the roots is colder than the dew point, so nothing drips on them.
3. Seven crates fit in the warm part, and the rest of 14 days of roots (137 kg) in the cool part.
4. The cool part stays at 13 to 15.6 degC, with a cooler at least 1.15 times as strong as the worst steady load.
5. One thing goes wrong (heater stuck on, heater dead, fan dead, cooler stuck on, cooler dead): an alarm comes at least 1 h before the roots leave 12 to 18 degC (cool part) or pass 32 degC (warm part). With the heater stuck on nothing gets hotter than 60 degC.
6. The vent takes at most 5% of the roots' weight in 7 days and keeps carbon dioxide under 1%.

**Choice.** Of the ways that pass: least added mass. Within 2 kg they count as equal; then no cold face above the roots, then fewer carries.

**Control.** With the warm part and the roots' own heat switched off, the sums must give E-542's numbers again: 7.7 h from 14 to 12 degC with the 60 W cooler stuck on and 177 kg, and 23.6 h from 14 to 18 degC with the cooler dead (each within 2%).

**Guesses.** P1: W2 wins. P2: the heater needs less than 15 W. P3: with the roots' own heat the 60 W cooler of E-542 is too weak. P4: in a warm room the roots heat themselves past 29.4 degC, so the box needs a vent more than a heater.

**Reported whichever way it lands.** This is a desk model; the two sources for the roots' own heat differ 13 times, and nobody has healed a root in this box.
