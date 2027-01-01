# E-562: what holds the pipes of a growth room

2027-01-01. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Sums and a 3D model; nothing built or measured.

## In plain words
- **Every growth room has about half a kilometer of pipe, and until now it hung on nothing.** Now each room has 673 to 694 holds, and every gutter has a hook at both ends. You can see them in the walkthrough, most of them under the floor.
- **The cold is the hard part again.** Without power a room on Mars can fall to -61 °C. The aluminium floor and hull then shrink more than the titanium pipes. If every hold gripped its pipe, one of them would be pushed with 35 kN, the weight of two cars on Earth.
- **So pipes that are joined stiffly get one grip, and slide through all their other holds.** Drains are joined with sleeves that can slide. Pumps, and the eight pipes that lead plant food to the racks, get a short hose.
- **Two faults of the model came to light.** The room's own cooling pipes were drawn too thin and too close together. And the floor of the rounded ends, where everybody comes in, had no beam under it.
- **It is heavier than I thought:** 214 to 220 kg a room, 0.87 to 1.39 t for all four (register M-69). I had guessed 25 to 60 kg.

## Every rule, worst of the four rooms
| | Found | Allowed |
|---|---|---|
| Sag, full of water, on Earth | 4.7 mm | 5 mm |
| Stress range from warm to -61 °C | 160 MPa | 172 MPa |
| Push on one hold | 470 N | 500 N [CL] |
| Slide in a sleeve | 6.5 mm | 10 mm [CL] |
| Fall that is left in a drain, full, on Earth | 60% | 50%, at least |
| Nearest thing to any hold | 5.1 mm | 5 mm |
| A longer gap between holds than the maker's table | none | 1% |

Several of these are close to the limit, because the program stops as soon as a rule is met. A room may get as cold as about -66 °C before the first of them breaks; that is 5 degrees more than the worst case on file.

## What I found in the model
- **Cooling pipes.** All were drawn 52 mm thick and 80 mm apart. With foam they are 64 mm in G1 and G2 and 83 mm in G3 and G4, so in G3 and G4 they would have run into each other. They now have their true size and lie 95 mm apart.
- **No beam under the rounded ends.** E-503 had counted the weight of such beams by area, but never placed them, and D-803 did not show them. The usual beam now stands there twice, 1.0 and 1.9 m past the last frame, each on two posts. At twice the load it reaches 206 of 241 MPa. Without posts it would fail.
- **Two lines from the habitat ended inside each other** at the room's heat exchanger. They now end at a header in front of it.
- **An air valve beside each hatch stood 3 cm off the wall.** It is fixed to it now.

## How it was checked
Rules, inputs and programs were fixed and hashed first. Four amendments are on file.
- **My first way failed.** With one grip on every pipe the stress was 1,016 MPa. Only one grip for everything that is joined stiffly works.
- **My judge looked at trial layouts first** and found 85 bad pieces of 1,695 in G2. Most went through the floor plate, which I had left out. The last layouts have none: 6,591 pieces in four rooms, each against the whole model with robot, lifts, trays, doors and people in every position. Hooks, hoses and sleeves have their own judge.
- **One correction turned a fail into a pass.** My program had doubled the slide of a pipe end (13.0 mm), as if two such ends always met. Measured at each sleeve it is 6.5 mm. The rule itself, at most 10 mm in a sleeve, did not change; the program had been stricter than the rule. Both numbers are on file (amendment A4).
- **Three planted faults were caught:** a missing hold, a bracket in the way of a row of trays, and a drain held 15 mm too low (25% of its fall left).
- **My guesses:** P1, P4 and P5 were right. P2 was half right: the way I wrote down first failed. P3 was wrong, twice as many holds and four times the weight. P6 was wrong: the tightest fall is that of the condensate pipe, not of a collector.

## What this does not show
- Who makes the clamps, sleeves and hoses, and a test of a drain sleeve. Half of the weight is clamps, and their weights are planning values [CL]. Lighter clips for the thin pipes could save a good part of it (OI-644, HOLD 205).
- Shaking in flight. The sums have only the pull at 6 g on empty pipes, at most 223 N. About one span in six would swing at a pump's 48 Hz, give or take a fifth; the hoses are there for that.
- The rods of the air ducts, which now carry the thin fire pipes too.
- Pipes, ducts and cables of the commons and the cellar (OI-642).

**Changed:** new sheet D-425; D-205, D-803; mass register v1.25. **Narrowed:** OI-642, OI-425. **New:** OI-644, HOLD 205, DR-241.

Sources: SRC-515; E-195, E-503, E-527, E-529, E-541, E-558, E-561. Files: evidence/E562.
