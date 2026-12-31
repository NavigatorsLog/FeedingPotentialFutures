# E-541: fire water worked out, written and fixed before the run
2026-12-30 23:11 PST. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices.

**What I already know.** I have read D-206, D-400, D-513, D-514, D-611, D-620, D-805, E-507, E-510, E-529, E-538 and the 3D model, and looked up nozzles, bottles and pumps. While planning I did rough sums in my head: a set of about 1.2 to 1.7 t, corridor pipes that freeze on Mars within a few hours without power. I also saw that D-513 forbids gas bottles in the cellar, where D-514 puts bottles driven by gas. So the predictions below are not blind on those points. The rules were written before the program was run once.

**Question (OI-632, HOLD 198).** What must the fire water system be, in parts and places: pressure, nozzles, water, driving gas, pipes, where the two sets stand, and what keeps it from freezing?

**Instrument.** run_E541.py with inputs_E541.json, every number with its source. The places are then tried in the 3D model.

**Rules.**
- R1, drops. D-611 wants fine mist, mean about 0.03 mm, because that size is the one proven at 34% oxygen. The nozzle pressure must be at least a quarter above the lowest pressure at which a source measured such drops. The system as drawn (16 bar) is judged by the same rule.
- R2, nozzles. In every space and closed room: at most 4 m apart, at most 2 m from a wall, at least 2 m from each other, a line in every aisle, and also above the upper trays and at the pumps under the floor. The eight nozzles drawn in a growth room are judged by the same rule.
- R3, water. (a) With no power anywhere and one set lost: two nozzles for ten minutes in any space (E-538's rule, kept). (b) One set lost: nine nozzles, or all in the space if fewer, for five minutes. (c) Nothing lost: the same for ten minutes. (d) A broken pipe in one room, shut by hand after five minutes, must leave enough for (a).
- R4, gas. If all the driving gas of one set blew into one space after the water, on top of a 20 kW fire, the pressure must stay under the relief valves' 73.0 kPa. If it fails anywhere, each bottle needs a stop that shuts when its water is gone.
- R5, pipe. Titanium, four times the working pressure to burst, at most 10 bar lost to the farthest room with nine nozzles open; the lightest that passes.
- R6, cold. A set may stand only where it stays above 5 degC without power for as long as E-506 asks (100 h on the Moon; on Mars 11.51 h, or 6.12 h before the soil is on). If the corridor does not, its pipes must be able to stand dry, and water must reach the farthest room within 30 s.
- R7, place. No space may be left without (a) by any one loss: a space, a set, a header, power. No gas bottle in the cellar. It must fit in the 3D model without touching anything, and a person must be able to reach it. Of the places that pass, the one with the shortest pipe.
- R8, drive. Of the ways that pass R1 and R3 (a), the lightest; if two are within 10%, the one with less energy stored in gas.

**Controls.** With E-538's own settings the water sum must give its 160.5 and 891.7 L. Decoys: both sets in the cellar must fail R7; the pipe as drawn (0.71 mm) must fail R5; if either passes, the run is void.

**Predictions.** P1: the system as drawn fails R1. P2: a growth room needs about three times the eight nozzles. P3: storing all the water under gas beats a pump beside it. P4: the whole system weighs more than the 0.63 to 2.82 t printed. P5: R4 fails in the corridor. P6: corridor pipes freeze on both worlds within the time asked. P7: only G1 and G4 pass as places.

**Not settled here.** Whether this mist puts out a fire in our air at all (TP-02), and whether nine nozzles and ten minutes are enough. An ordinary listing asks for nine nozzles and thirty minutes. A fire protection engineer has to judge both.

**Maturity.** 1: a desk sum with controls.
