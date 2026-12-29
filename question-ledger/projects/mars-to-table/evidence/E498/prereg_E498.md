# E-498 preregistration: can a room carry the soil on its back? (OI-589, OI-598, HOLD 178)

AI safety gate not yet passed; human review required (DR-25). Decisions by Claude under DR-192, marked [CL]. Written 2026-12-29 03:18 PT by the clock, before the run.

## Why
E-112 sized the shells and treated the soil on top as an even pressure all round. Its catalog row marks that as Claude's assumption. Real bags push down on the top and lean on the sides. An even squeeze is easy for a ring; an uneven one bends it. The build chart (D-801) also puts the soil on from day 151, while the first air goes in from day 205. So for weeks a shell with no air inside may carry soil. The same happens if a room loses its air later. E-497's deck on posts would pass the same load to the shell.

## What is fixed from the record
- Shell: 7.70 m across, Al-Li 2195-T8, skin 4.5 to 6.0 mm, T rings 0.10 m deep every 1.0 m (E-112, OI-212, DR-40). Ring: 8 mm web, 60 by 16 mm flange. Strength 503 MPa yield, stiffness 76 GPa (NTRS 20080013395, through E-112).
- Load factor 2.0 for loads checked only by analysis (NASA-STD-5001B, through E-112).
- Soil 0.5 m, 1,500 kg/m3 [CL]; Moon 1.62, Mars 3.71 m/s2. Cabin 56.5 kPa.

## The instrument
A ring one metre wide (one T ring and the strip of skin that works with it, 1.56 times the root of radius times skin thickness on both sides together [CL]), as a flat frame that is allowed to bend and shift far (corotational beam, 120 pieces). It rests on its bed over a 3 m strip that can only push. Wall bags push sideways with K times the weight above them. Bags do not hold the ring when it bulges out (safe side) in the main run; a run with soft holding is reported.

## Cases, each with no air and with 56.5 kPa inside, load times 2.0
| | Soil |
|---|---|
| B | as planned: 0.5 m on the top, walls on both sides, K = 0.5; also K = 0.3 |
| C | top only, no walls yet |
| D | one side wall and half the top |

A case passes if the ring finds a resting shape and the stress stays under yield.

## Rules
- **R1.** Case B passes with no air, both sites, thin skin (4.5 mm), K 0.3 and 0.5: the shell can carry its soil even after a leak. Nothing changes.
- **R2.** B fails somewhere: the plan must change there. Compare (a) deeper rings, (b) a free-standing arch that takes the soil and never touches the room. Each sized to the same cases and the same factor.
- **R3.** B passes but C or D fails: write a filling order onto D-801 (both walls up together, top last; or only with air inside if that passes).
- **R4, the Moon's deck.** A free-standing arch leaves no posts on top and sides. If its mass is not more than 1.5 times the deck's upper guess (6 kg/m2) it replaces the deck on posts [CL], because fewer things touch the shell and the blanket.
- **R5.** E-497's posts were run at 0.6 W/m K from memory. NIST's curve for G-10CR gives 0.66 as the mean from 100 to 295 K along the fibres and 0.86 at 300 K. Rerun E-497's pick and the arch (posts under the room only) at 0.66 and 0.86. The plan stands if all four rooms still hold 100 h settled at 0.66.

## Arch
Corrugated aluminium 6061-T6 (yield 276 MPa, 68.9 GPa, common handbook values [CL], from memory, to look up), half circle on straight legs, feet pinned, 0.20 m clear of the shell. Sheet 0.8 to 3 mm; waves 55, 75 or 100 mm high; mass with 1.25 for the waves [CL] and 1.15 for joints and feet [CL]. Lightest that passes B, C and D with no help from the room.

## Controls
- V1: an even squeeze on the bare ring gives way within 5% of the textbook 3EI/R3.
- V2: two opposite small loads give the textbook bend (0.1488 PR3/EI) and moment (0.318 PR) within 1%.
- Decoy: a ring with a tenth of the stiffness must fail case B on Mars.

## Predictions [CL]
Moon passes B. Mars fails B with no air, and passes with air. D is the worst. The arch weighs 5 to 8 kg/m2 on the Moon.

## What it can't show
A flat ring is not a room: the domed ends and the floor stiffen it. Welds, dents, hatch openings, bags dropped, machines on top and marsquakes are left out.

## Reported whichever way it lands.
