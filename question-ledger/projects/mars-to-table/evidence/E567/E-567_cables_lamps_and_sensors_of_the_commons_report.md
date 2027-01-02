# E-567: cables, lamps and sensors of the commons
2027-01-02. Rev GY, new sheet D-429. AI safety gate not yet passed; human review required (DR-25). [CL] = Claude's choice.

![Before and now](E567_cables_before_after.png)

## In short
- The drawings give power or a signal to 97 parts in the commons and the cellar. **The 3D model had no cable to any of them.** Now all have one: 57 power cables and 62 signal cables, on trays under the ceiling, with a plug at the end.
- **The kitchen inverter moved.** It makes the 400 volts that kitchen machines are built for. It stands beside the power panel now, not in the kitchen, and the long cable can be much thinner. That saves 35 kg.
- **The worktops of the kitchen lay in the shade:** 53 lux on average where 300 are asked. They get 325 now, from the same power. Nine places where hands work were dark. None is now.
- **A kit stood in the only way to the breathing sets.** I put it there myself in E-566. It cleans the air for people who are shut in. It stands under the breathing sets now, and the way is 0.70 m wide.
- **With the power off, that way was black.** The breathing sets have hung there since E-547, and the aisle before them stood on no list of ways. So no test of the escape light had looked there. Two battery lamps light it now, 107 in the whole base.
- I found the kit because **my own reach test was wrong.** It looked for a free spot to stand, and not for a way to that spot. So it let people stand in places that are closed on all sides.

## What the wrong test had passed
E-566 said that all 48 places for hands in the commons are in reach. With the test put right, 2 of the 48 failed:

- The shut-off XV-W-C1: nobody could get to it, because of the kit.
- The explosion stop of the mill: 4 cm too far for the short woman.

Both parts moved, and all 48 pass now. So do all 130 plugs, sensors, lamps and breakers of this experiment.

**The growth rooms have the same fault, and it is not repaired yet.** Of 1,660 standing places in E-563 and E-564, 145 cannot be walked to. For 96 of them the reason is two cables that cross the way to the valves behind the end racks. That is the next thing to do (OI-653).

## How it was judged
The rules and the numbers were written down and hashed first (`prereg_E567.md`, `inputs_E567.json`, 2027-01-01).

| Rule | Result |
|---|---|
| Every part with power or a signal has a cable | 0 of 97 before, 97 now |
| Breaker at least 125% of the load, drop at most 3% | largest drop 2.3%, the press |
| A quarter of each tray stays free | yes; widest tray 100 mm |
| Sensors that vote do not share a tray | yes |
| One dead light circuit leaves half of the light | 61% at least |
| 300 lux on worktops and tables | 325 to 589 |
| 100 lux on ways and at stores | 107 (cellar) to 385 |
| 50 lux where hands work | 108 at least |
| 10 mm free of everything else | 514 pieces, none nearer |
| Nothing floats | a cable is held every 1.15 m, a tray every 2.5 m |
| A short woman and a tall man reach everything | 130 of 130 |
| Sensors hang where their gas goes | yes |
| Escape light in the commons, the new aisle included | least 3.4 lux, 0.65 with one lamp dead (1.1 and 0.55 asked) |

**Four layouts** were compared: the inverter in the kitchen or beside the panel, and cables overhead or under the floor. Under the floor is lighter in the sums, 150 kg against 180. But it needs 85 holes through the deck that keeps smoke out of the other space, and 39 cables would climb from the floor to the lamps with nothing to hold them. With risers it weighs as much as the overhead way.

**Planted faults,** all caught: two tags dropped from the list, both halves of the power in one tray, a cable two sizes too thin, one circuit for all lamps, a tray across the aisle, a methane sensor at the floor, and clips taken away.

## What I expected
1. The inverter beside the panel wins by more than 20 kg: right, 35.
2. Overhead wins: right, but the floor fails for another reason than I said.
3. 80 to 160 kg: wrong, 180.
4. The largest drop is in the kitchen feed: wrong, it is the press.
5. The light fails in the cellar and in the digester's corner: half right. Worst was the kitchen, and I had not thought of that.
6. Something in the model has to move: right.
7. 0.2 to 0.6 kW of heat in the cables when everything runs: right, 0.28.
8. Some parts have no power on any sheet: right. The stirrer of the ash tank and the air pump of the nitrifier. They get 30 W each [CL].

## What went wrong
- **The reach test**, as above. Leaning people also went through a wall: on the knees one leans forward, and nobody had asked whether the trunk fits.
- **A wrong "before".** One amendment says that the dining tables were almost dark. They never were. I had overlooked the two lamps that hang over them. The numbers here are the right ones.
- In the first run 73 of 256 cases were out of reach. Kitchen sockets were behind the counter, plugs deep on top of machines, lamps too high. Each of them moved, and each move turned a fail into a pass. They are named in amendment A4.
- A new tray hid a quarter of the sign for the breathing sets. The test of the signs saw it, and the sign hangs in front of the tray now.
- The first new sensors stood where a short woman stands on the steps before the digester, and took three places away again. That spot is kept free now.

## What to know before building
- No maker is chosen for sensors, lamps or sockets. Their weights are planning values.
- The pump and the tank for waste water, and one damper, stand behind the shelves of the cellar. Their plugs are at the aisle. To take them out, a shelf has to come down.
- If one light circuit dies, the repair bench keeps only 6 lux.
- The light is counted from the lamps alone. Walls would add some.
- It is a 3D model. Nobody has laid a cable.

## Next
The growth rooms: give people a way to every place where they have to stand (OI-653). Then what holds the pipes and ducts of the commons and the cellar (OI-642, OI-652).

## Records
E-567, C-526, DR-246, OI-652 and OI-653 (new), SRC-530 to SRC-536, HOLD 210. C-507, C-524 and C-525 corrected. Sheets: D-429 new; D-200, D-203, D-205, D-418, D-428, D-510, D-512, D-514 changed. Mass register v1.29, line M-73, 0.12 to 0.25 t: the Moon base about 252 to 314 t, the Mars base about 263 to 334 t. The busiest hour asks for 338.7 kW on the Moon and 340.8 on Mars; the rule of DR-240 still covers it.
