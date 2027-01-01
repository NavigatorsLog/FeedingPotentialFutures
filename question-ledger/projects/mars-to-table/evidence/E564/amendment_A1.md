# E-564, amendment A1 (after the first run of heat564.py)
AI safety gate not yet passed; human review required (DR-25).
**What the first run gave** (`results_heat_first.json`): rule 1 takes "all lamps, with the cold wall" (at least 32%). **Rule 2 fails:** a wide plate of 0.5 m under the lamp gives the water only 30% (G1, G2) and 75% (G3, G4) of its heat, because the plate stands 3 to 5 K above the room air and has nearly 5 m2 of surface. Rule 4 and rule 5 fail in G3 and G4: the mains of 25 mm are too thin (1.8 m/s, 34 to 42 kPa).
**A mistake, found by the control.** The jet did not agree with the sum from momentum (0.240 against 0.263 and so on). I had left one term out of the lower half of the fraction, the speed of the water that is drawn in. It made the jet look weaker than it is. Put right.
**What changes in the design, not in the rules** [CL]:
- The lamp has three narrow bars of 70 mm, one behind each light strip, each with its tube. The white sheet between them carries no heat. Behind the bars lies 10 mm of foam. Water goes out through the two outer bars side by side (9.5 mm tube) and comes back through the middle one (12.7 mm).
- Air takes heat from a narrow bar more easily than from a wide plate, so the loss number rises: 13 W/m2K in front (7.7 from air at 0.5 m/s over 70 mm, 5.3 from radiation), 2.7 through the foam.
- In small tubes the heat crosses less easily when the water flows slowly; the step between slow and fast flow is now taken as a slope between Reynolds 2,300 and 4,000.
- Pipes by room: mains 28.6 mm in G1 and G2, 38.1 mm in G3 and G4; cross pipes under the rack ends 22.2 and 28.6 mm.
- Water in the pipes is counted with planning lengths here and with the real ones from the 3D model for rule 6.
Everything else stays: ranges, order of the ways, limits.
