# E-549 and E-550: fire water into every room, corridor coolers, galley drains

2026-12-31. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Desk work and the 3D model, no hardware. Not for construction.

## In plain words
- **As drawn, no fire water reached any nozzle.** The pipes stopped at the wall of each room. Inside, they began outside the shell. I had checked each piece but never followed the water from the bottle to the nozzle.
- **Now it does.** Either set of bottles alone reaches all 159 nozzles. The lowest pressure is 50.6 bar where 50 are needed. That is a thin margin, and it is a sum, not a test.
- **Five coolers were missing.** The sheets give the corridor 16 small coolers. The 3D model had 11, and no pipe led to any. All 16 now hang there with their pipes.
- **Waste water runs off slowly on the Moon.** A normal 38 mm drain would have to fall 30 cm on every metre. So the galley gets wider pipes that fall more steeply than on Earth.

## Fire water (E-549)
**What I measured with.** A program reads every fire pipe from the finished 3D page, joins pieces whose ends meet within 5 mm, follows the water and works out the pressure. For a straight pipe it gives the same loss as E-541's own formula.

| | Released model | Now |
|---|---|---|
| Nozzles reached from set 1; set 2 | 0; 0 of 159 | 159; 159 |
| Fire pipe outside the shell | 12 places | none |
| Lowest pressure, set 1 alone; set 2 alone (bar) | none | 53.5; 50.6 |
| Pipe drawn, 25.4 mm; 19 mm (m) | 164; 442 | 197; 444 |

- **One hole a room:** 1.14 m to the side of the door, 1.50 m up. G1 and G4 have one more, for the pipe from the bottles under their floor.
- **More gaps came to light:** the lines above the upper lights, two of the three nozzles under the hood and the corridor's own nozzles began up to 21 mm beside their pipe, at a bend.
- **Planted faults, all caught:** the hole where the pipe used to end (its edge too thin), a thinner branch (20.4 bar), one pipe taken out (33 nozzles dry).
- **Changed on the way (A1, A2),** written down before the new page was measured: water cannot run backwards through a check valve, and two cross lines are wider.
- **My guesses:** three of four right. I expected 40 to 80 m more pipe; it is 33 m.

## Corridor coolers (E-550)
- 11 run on the habitat's cooling water, 5 on the emergency loop. They hang in ten groups. Each group has a hand valve on the pipe there and on the pipe back, 1.30 m up.
- One cooler moved from 25.2 to 21.5 m, because the cooling mains end before it. The handrail now stops where pipes stand against the wall.
- **They will drip.** At 27 degrees and more than 55% humidity water condenses on them. Where it goes is open (OI-639).

## Galley (E-550)
Six machines use water and five of them drain. Only the sink had a pipe.

| To carry 0.42 L/s, half full | Moon | Mars | Earth |
|---|---|---|---|
| A 38 mm pipe must fall (cm a metre) | 30.3 | 13.2 | 5.0 |
| A 51 mm pipe must fall (cm a metre) | 6.1 | 2.7 | 1.0 |
| Drawn: 51 mm | 6.6 | 6.6 | 6.6 |

The drains end in the open, 25 mm above a funnel, so nothing can be sucked back into a sink.

**Checks:** 10 mm between things, 20 mm to a door in any position, headroom, a hand on every valve. The fourth layout judged passes; the first two had small touches. **The third passed by my mistake:** my checking program had the hand-wash sink 0.21 m too deep, so it accepted a drain that came up through the walking floor 0.14 m in front of the sink. A second look for pipe ends on the finished page found it. The ruler was corrected first (amendment A1), it then failed the old layout, and the drain now ends inside the sink. The released page fails, and three planted faults were caught. My guess that the phone picture would suffer was wrong: 595,400 triangles, limit 600,000.

## Weight
0.11 to 0.18 t for all of it (register v1.21, M-62). The base stays at about 247 to 307 t on the Moon and 258 to 325 t on Mars.

## What this does not show
- Water in a real pipe: valves, water hammer, frost, and how many nozzles open (OI-632).
- Grease and flour in a drain where things weigh a sixth.
- Real cooling in thin air (HOLD 137), noise, brackets, seals in the wall (HOLD 75).

**Open:** OI-632, OI-636, OI-639; HOLD 75, 137, 198, 202.

Sources: SRC-460, SRC-461, SRC-499, SRC-500; E-168, E-169, E-187, E-541, E-544, E-545; DR-236; D-206, D-301, D-417, D-420, D-621 (Rev GP). Files: evidence/E549, evidence/E550.
