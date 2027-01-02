# E-565: do the escape lamps light every way out?
2027-01-01, release 2027-01-01-RevGW-E-565. AI safety gate not yet passed; human review required (DR-25). [CL] = Claude's choice.

## In short
- **Every way out is lit now,** in every space by itself, with the plants in place and wherever the harvest robot stops. At least 1.6 lux, 13 lux on average in the darkest space. With any one lamp dead, at least 0.58 lux is left (the rule asks for 0.55).
- **103 lamps in place of 93.** 63 stay where they were, 29 in the growth rooms move, 10 are added, one in the corridor shifts by 10 mm.
- **A correction. I wrote that the corridor was dark. It never was.** My program had added the height of the corridor floor twice. OI-649 and the report of E-564 carry the correction.

## What was wrong with the old lamps
E-547 placed 93 lamps before the base had pipe clamps, cable trays and lamp water, and it left out plants and robot. Judged with everything that is there now:

| Growth room | Robot parked | Robot anywhere (16,836 places) |
|---|---|---|
| G1 | fails: one lamp dead leaves a dark spot | fails in all |
| G2 | passes | fails in half |
| G3 | fails: dark spots with every lamp lit | fails in all |
| G4 | fails: dark spots with every lamp lit | fails in all |

Commons, cellar and corridor passed before and pass now with the same light.

**25 lamps also hung 6 mm deep in the path of the robot's carriage.** It would have hit them on its way. They're gone from there.

## How the new places were found
The old lamps that did their work stayed. For the rest, a program tried 1,600 to 2,300 places in each room where a lamp can really hang: under an air duct, or on a short arm at the end of a rack. It took the fewest lamps that keep the rule.

Two programs judged the light: the walkthrough page with its own rays, and a second one with another ray tracer.

**Three sets of places passed in my program and were thrown away.** Each time the page, or a finer test, showed what my sum had missed:
1. The robot stood in only 50 places. Between them its arm covers other spots.
2. My program had lost the four masts of the tray lifts. And nobody had counted that **plants shade**: part of the light comes through the gaps of a rack, and those gaps are full of plants.
3. The arm stood at only two heights.

The fourth set was judged with the plants, each tray lift halfway down, and the robot every 10 cm at six arm heights, a planted tray in its hooks. Then once more in 5,280 places that the search had never seen. Nothing fails in either. (The third set passed those 5,280 places too, so that last test was not the hardest one.)

## Results

| Space | Lamps, before | Lamps, now | Average, lux | Least, lux | One lamp dead, lux |
|---|---|---|---|---|---|
| Rule | | | 10.8 | 1.1 | 0.55 |
| Commons | 9 | 9 | 17.8 | 2.2 | 0.65 |
| Cellar | 7 | 7 | 33.2 | 3.1 | 0.67 |
| G1 | 16 | 20 | 18.9 | 1.9 | 0.58 |
| G2 | 17 | 19 | 18.0 | 2.2 | 0.58 |
| G3 | 16 | 18 | 17.3 | 1.7 | 0.64 |
| G4 | 16 | 18 | 16.7 | 2.4 | 0.58 |
| Corridor, three pieces | 10 | 10 | 13.1 to 20.9 | 1.6 to 5.6 | 0.69 to 0.95 |
| Surface lock | 2 | 2 | not judged | | |

- **Both programs give the same verdict** in all nine spaces and all six cases (Moon and Mars, robot parked and at its two worst places).
- **Both planted faults were caught by both:** lamps of G3 back over their clamps, and my own mistake with the corridor's height.
- **Every lamp can be changed.** A short woman and a tall man reach all 75 lamps of the growth rooms on the two steps of E-563. All 614 standing places there were judged again, none refused.
- The ten new lamps weigh 0.8 to 1.6 kg each and need about 4 watts together. The weight sum of E-547 had counted 98 lamps already.

## What I left out of the count, by name
Each of these turns a fail into a pass, so here they are:
- Nine points in each growth room between the end of a rack and its water pipes. The gap is 11 cm; nobody can put a foot there.
- One point in the corridor that lies inside the foot of a pipe clamp.
- A spare tray, switched off in the model, that the page's rays had hit in the middle of each room. It had made rooms look darker than they are since E-547.

## My predictions
Four, and all four were wrong. I expected two lamps to move in G3 and in G4, one in G1, one in the corridor, and at most 95 lamps in the end.

## What this does not show
- **Nobody has measured it.** A lamp here is a point of 240 lumens that shines evenly over the half below it [CL]. A real lamp has its own pattern.
- How much light is left after 90 minutes, or with an old battery, was not worked out.
- Plants stand as the model shows them. Taller ones, carts, boxes and people can shade more.
- The sensors that tell the lights which air is bad are still not designed (OI-637).
- These open points are OI-650.

**From now on** the light is judged with every change of the 3D model, as part of the page tests (DR-244).

**Changed:** D-418, D-514 (37 W for the lamps in place of 33). **Closed:** OI-649. **New:** OI-650, DR-244, C-524. **Corrected:** C-507, OI-649, the report of E-564.

Sources: SRC-496 (rule for escape light); E-547, E-561 to E-564. Files: evidence/E565.
