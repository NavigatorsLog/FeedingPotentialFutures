# E-544 and E-545: every duct, pipe and cable between the corridor and the rooms
AI safety gate not yet passed; human review required (DR-25). 2026-12-31. Rules written down and fixed before the first layout was judged; two amendments, dated.

## In short
- **It all fits, by the model.** Two air ducts under the corridor ceiling, 18 smoke valves, 18 dampers, about 650 m of pipe into the rooms, and every cable now have a place. Nobody touches them on the way through: the lowest duct hangs 2.24 m over the walkway, the lowest fire pipe 2.16 m.
- **The 3D model was wrong until now.** It showed one air duct. Our own sheets ask for two: one for air in, one for air back. With one, no room gets its air back.
- **Beside every door each hole but one now has its place,** on the new sheet D-417: ducts high up, cables at chest height, water low down. The two power feeds of a room go through on opposite sides of the door. The one without a place is the fire water's.
- **Three smoke devices were missing** where air goes from one corridor piece to the next: a tight valve and a damper on the exhaust duct of the commons, and two dampers on the return duct.
- **The commons' fan coil and waste tank had no place.** The coil now hangs over the aisle, not over food. The tank stands in the cellar where D-513 keeps room for it, and no gas line goes down there.
- **During a night air boost, the other three rooms get just too little air** in 2 of 96 cases. The fix: the lamps of the fullest room dim a little.
- **Nothing is built.** Brackets, seals and noise are still to do.

## How it was checked
The ruler is a program that measures every new piece against every triangle of the 3D model, with each door in seven positions. It was tested on two cylinders 12 mm apart (it read 12.5 and 12.3) and it found all three planted faults. The model as it stood fails the first rule, as it should.

| Rule | Limit | Found |
|---|---|---|
| Air in and air back for every room; every pipe starts and ends at something | within 30 mm | yes |
| Nothing touches | 10 mm apart | yes |
| Over the walkway | 2.03 m at least | 2.16 m |
| Walkway width | 0.711 m at least | 0.96 m |
| Space to a moving door | 20 mm | yes |
| Hand on every valve | 0.30 to 1.81 m high, 0.60 m reach | yes; overhead valves have a rod |
| Air speed in ducts, in valves | 5.0 and 7.0 m/s | 5.0 and 6.6 |
| Water speed in main pipes, in branches | 2.0 and 1.5 m/s | 1.7 and 1.4 |
| Two shut-off devices in every duct at every wall | both | yes |
| Cable trays, share of the code's limit | 100% | 91, 83 and 18% |
| Metal between two holes | 25 mm | yes |

## What runs where
- **Overhead:** two round ducts side by side, 0.29 m wide in the first piece of the corridor and 0.25 m after it. A third, 0.10 m, carries the exhaust of the commons. Each room's supply comes in beside the hinges, its return leaves beside the latch. Where a branch passes under the other main duct it is a flat box.
- **Under the deck:** two cable trays, 0.45 m wide, a short third one, the cooling pipes, the emergency glycol, and thin pipes for water, plant food and CO2.
- **Beside each door:** the pipes come up through a slot in the deck with a yellow edge and go through the wall.
- **Pressure:** the longest way there and back takes 109 Pa. That is what the habitat's fans must give.

## The night boost (amendment A2)
While one dark room gets 450 m3/h, one duct leaves 414 for the other three. In E-522's room model, unchanged, that is enough in 90 of 96 cases. In 2 the oxygen rises 0.52 point over the corridor, 0.02 too much. In 4 more it was already too high without a boost. All six use the highest figure found for how much gas wheat makes. The remedy was written down beforehand: when a room comes 0.4 point over the corridor, its lamps dim, down to half at 0.5. Then all 120 cases hold, the worst at 0.45. That last run came after the rule had failed.

## Weight
On top of what the mass register already held: 0.29 to 0.62 t of pipes, ducts, valves and machines, and 0.38 t of water in them (register v1.19, lines M-56 and M-57). The fan coil and the tank are weighed by guess.

## Predictions
P1 right: 2.24 m under the ducts, I had said at least 2.20. P2 right: 68 to 109 Pa, I had said 40 to 120. P3 wrong: two trays were 101% full at one place, so there is a short third tray. P4 half right: 0.29 to 0.62 t, I had said 0.1 to 0.4. P5 right: the first full layout failed.

## What went wrong, and is kept
1. **Four full layouts were judged before one passed:** 19 touches, 3, 2, none. The first, the third and the passing one are on file; the second was overwritten by mistake, only its count is left. Before that, drafts of the ducts alone were checked eight times.
2. **I had forgotten the commons' exhaust duct and the drip line of its fan coil.** When they were added, the check found a 4 cm gap in the exhaust duct.
3. The check ran out of memory at first. It now samples only near new pieces; no limit changed (A1).
4. **Two fire nozzles in the corridor stood over cabinets.** Moved 0.30 m, they leave 9 places on the walkway hidden from every nozzle, of 525 tried. It was 69.
5. **I had put the waste tank in a cellar aisle and led a CO2 pipe through the cellar,** where D-513 allows no gas. Found when I drew the plan. Both moved, and the layout was judged again.
6. While drawing D-513 I read the coil's height as its place along the room, took fright and moved it. It had been right. The judged layout was put back and compared piece by piece.
7. **The checks of the page found what the ruler could not see.** I had drawn the waste tank round while its two pipes ended at the corner of a square, and the return duct ended in an open tube. Both are fixed. The old check also called the galley's water pipe open; I lengthened it, and my ruler rejected that twice, because the pipe had already ended at the sink cabinet. It is back as judged.
8. An older check said that G1's door touches the exhaust duct. It counted the door as square. Turned degree by degree with its round corners, the door stays 72 mm away. The older check now knows the corners.
9. **In the first version of the page a visitor could walk through the new pipes beside the doors.** The walk test found 17 such places. Now you have to go round them, and every room can still be reached.
10. **While planning the next sheet I found two gaps of mine.** The hole of the commons' exhaust duct was missing from the list, so its distance to the others had not been judged. Added, judged again: it passes. And the fire water of E-541 has no place in the wall: its pipe ends too close to the edge of the plate. That is not solved here.
11. The habitat's cooling pipes to G3 and G4 were drawn too thin: the water would run at up to 3.4 m/s. They are 76 mm now.

## What this does not show
- **Where the fire water goes through the wall into each room** (HOLD 75, OI-636).
- Brackets, seals in the wall plates, low points where water stands (two lines dip under the commons floor), noise, and how sheet metal takes the bends (HOLD 75, OI-636).
- What the 36 valves and dampers need to stay open is 180 W now, 20 W more than before; the total of D-200 has an allowance for the control boards and was not added up again.
- Whether the wall plates are strong enough with these holes. A pressure-vessel engineer has to say (OI-581).
- The pipes of the 11 fan coils in the corridor and of the galley are not drawn yet.
- Two cable routes came out about 9% longer or shorter than sheet D-205 says. The worst voltage drop goes from 1.83 to about 1.9%.
- The makers of the dampers and of the fan are not chosen (HOLD 168).

The page checks on the final version: nobody passes through a pipe or a door, no dead tap, no swinging door touches anything, the plan of the commons matches, and on a phone it stays under my limit of 600,000 triangles. The check for open pipe ends still lists the ends in the doorways, because that check does not see the wall plates; each of them was compared with its hole on D-417.

**Open:** OI-636, HOLD 75 (what the corridor services still need); OI-542, HOLD 168; OI-634, HOLD 199; OI-581.

Sources: SRC-487 to SRC-489; E-165, E-166, E-191, E-474, E-481, E-512, E-522, E-527, E-531, E-537, E-541, E-543; DR-70, DR-227; D-100, D-205, D-310, D-404, D-417, D-501, D-513, D-600, D-621, D-700 (Rev GO). Files: evidence/E544.
