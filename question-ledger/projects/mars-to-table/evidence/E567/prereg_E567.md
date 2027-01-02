# E-567: where does every cable of the commons and its cellar run, and where do the sensors stand?

Written 2027-01-01, before any place was chosen, any route drawn or any sum run. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices.

## Why
DR-12 and REQ-035 ask for drawings of every system, wiring included. E-561 did it for the growth rooms. In the commons only the two feeders up to the panel PNL-C1 are drawn. Twenty or more machines, the kitchen and every sensor that guards against fire, gas, dust and bad air have a tag on a sheet and nothing in the 3D model (E-566 counted 40 sensors and 12 switch parts and left them for this experiment).

**What I know already, from reading the sheets before writing this:** D-513 and D-620 write some sensors as a range ("433 to 435"), so AT-C1-416, -434 and -435 were not in E-566's count: 43 sensors, not 40. The commons have six light bars in the model and 0.6 kW of light in the load list, but no sheet gives the lamps a tag, and the cellar has none. The safety boards PNL-SYS-A (which D-210 puts in C1) and PNL-SYS-B, and the signal cables between the rooms, are in no view at all. Those belong to the whole base; they get an open item and only a reserved place here.

## What I decide
1. **Feed of the kitchen** (13.5 kW at most at once): S1 as on D-512, 120 V dc across the room to the inverter in the kitchen; S2 inverter beside PNL-C1, and 400 V ac across the room.
2. **Way of the trays:** O overhead with drops, and a strip with sockets on the wall behind the cooking line; U under the floor, against the cellar's ceiling.

The lightest that passes all rules is taken (copper, trays and hangers, plus the cable heat at 0.156 t a kW as in E-561 A3). Within 10% the one that stands closer to the sheets: S1 before S2, O before U.

## Rules
1. **Complete.** Every part that stands in C1 or its cellar and that a sheet gives power or a signal has a place in the 3D model, a cable, and a panel at the other end. The list is taken from the sheets by a program that also opens ranges. Planted: one plain tag and one tag inside a range are taken out; both must be noticed.
2. **Size.** DC as in E-561: 114 V, breaker at least 125% of the load, copper by NEC 310.16 (75 degC) times 0.85, at least the breaker, drop at most 3%, nothing thinner than 14 AWG. AC by the same table at 230 and 400 V. From PNL-C1 to a kitchen machine at most 5% in all.
3. **Fill.** As in E-561: NEC 392.22(A), a quarter of each tray free.
4. **Halves and votes apart.** Section A and B never share a tray and run 0.3 m apart, except within 1 m of the panel and of a part that takes both. Of three sensors that vote no two share a tray; the two of a pair (methane 420 and 428, hydrogen sulfide 421 and 429, oxygen in the gas 430 and 431) do not share one either [CL].
5. **Power and signals apart:** 0.15 m, or a metal wall between them in the tray. Sensor cables that go into the digester's box, the mill's box or the thresher are of the kind that cannot spark: 50 mm from all others or behind a metal wall.
6. **No spark where gas or dust may be.** In the digester's box, the mill's box and the thresher there is no switch, socket or plug that a hand opens, and no cable but those of the parts inside.
7. **One fault, some light.** One cable or one breaker that fails leaves at least half of the light in the commons and in the cellar [CL].
8. **Enough light.** With the room lights on, without counting light thrown back by walls: 300 lux on average on worktops and tables, 100 lux on average on ways and at stores, 50 lux at any place where hands work.
9. **Fits.** Every tray, cable, sensor and lamp keeps 10 mm from everything else, with doors, lids and hatch covers in every position. Ways stay free to 2.03 m. Nothing floats: each has a hanger or a wall behind it. No tray lies under a joint of a water pipe unless it has a cover. No socket within 0.3 m sideways of a tap or sink [CL].
10. **Within reach.** Every sensor (they need a test gas or a wipe), every plug and every breaker is within reach of a short woman and a tall man: from the floor, on the knees or from a step of at most 1.2 m (program of E-566).
11. **Sensors where they can sense.** Methane: high, 0.3 to 0.9 m under what closes the space above, and within 5 m of the leak. Hydrogen sulfide and carbon monoxide: 1.0 to 1.5 m above the floor; oxygen and carbon dioxide 1.0 to 2.0 m. Smoke: in the way of the air that goes back to a fan, and three that vote each cover a different third of the room. What is meant to sit in a pipe, a duct or a box sits in that one.
12. Weight and heat are reported. Totals on D-200 and D-205 change only if they round differently. The worst hour on Mars still has its rule (DR-240).

**Planted faults:** two tags dropped (rule 1); section B laid in the tray of A (4); a kitchen cable two sizes too thin (2); a tray at 1.90 m across the aisle (9); a methane detector at 0.3 m above the floor (11); one light circuit for the whole room (7).

## What I expect
P1. S2 is lighter by more than 20 kg and wins. P2. O wins; U fails where the stairs and the sinks are. P3. Trays, cables and sensors weigh 80 to 160 kg in all. P4. The largest drop is in the kitchen feed with S1, between 1 and 3%. P5. The light fails in the corner of the digester and in the cellar; six bars are not enough. P6. At least one thing in the model has to move. P7. The heat in the cables is 0.2 to 0.6 kW when everything runs. P8. At least two sheets contradict each other or leave out something that a cable needs.

## Not in this experiment
What holds pipes and ducts of the commons (next). The safety boards and the signal cables between rooms. Makers and real sizes of the sensors. Settings of the breakers.
