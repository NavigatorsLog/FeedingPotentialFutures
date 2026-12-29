# E-503 preregistration: how heavy is the structure beside the shells? (OI-598, HOLD 60, DR-44)
AI safety gate not yet passed; human review required (DR-25). Decisions by Claude under DR-192, marked [CL]. Written 2026-12-29 05:50 PT by the clock, before any run. One hand estimate was done first: about 14 t for the base, with floors near 15 kg/m2.

## Why
DR-44 charges the vessels at 13.4 kg per m3, 52 t, "until floors, floor beams, hatches, crossovers and rack frames are sized. A sized structure figure then replaces it." The shells take 38.8 to 48.0 t of it. Nobody has sized the rest.

## Parts
Floor panels, rack tracks, floor beams and posts; rack frames; the frames that hold the ten doors, and the doors; the short necks from corridor to room; the bolted joint round the middle of each room and the commons; metal put back round the holes in the shells; the three escape tunnels with their hatches. Left out: the second connector (register M-25), stands under the corridor (HOLD 179), the soil deck (M-37), rings already counted in the shells.

## Loads (each taken twice over against yield, as in E-498 and E-499; NASA-STD-5001B, analysis only)
| Case | What acts | Source |
|---|---|---|
| Launch | dry room halves standing on end: 6 g along the room and 2 g across it, either way | 6 g as in E-127; Falcon and Starship guides (2 g across) |
| Mars arrival | dry, 4 g pressing down on the floor | NASA holds crewed Mars entry to 4 g (NTRS 20200001595). The ship comes in belly first, so this acts across the room. Which side faces down is our choice [CL]: the floor |
| Living on Mars, on the Moon | wet, own gravity, crew and a loaded cart, freeze water hung under the floor, 73 kPa in the room | D-400, D-611, E-486 |
| Earth twin | the same, at 1 g | the twin uses the same rooms |
A room holds 10 t of dry gear (register lines for crop hardware, lights, power boards and robots, shared out) [CL], 260 trays at 20 kg wet and 3 kg dry (E-482, D-415), 3.97 t of freeze water. 60% of the dry gear stands on the rack rows, 40% spread over the floor; all spread, and all on the four middle rows, are also run and the worst counts [CL].

## Instrument
One slice of a room, 1.0 m long: ring frame (E-499's section), floor beam on the chord, and 0, 2 or 4 posts down to the ring, solved together as a plane frame. In flight the shell carries the slice by shear; on the ground the 6 m bed does. Panels, tracks, racks, frames, necks and joints by standard formulas written out in the script. Aluminium 6061-T6 (241 MPa yield, 68.9 GPa); door frames also in 2195 (538 MPa) for the low end.

## Rules
- **R1** every part: twice the load stays under yield and under buckling; the floor sags no more than span/360 in use on Mars.
- **R2** the lightest floor layout wins; within 10% the one with fewer posts, because tanks and pipes live there [CL].
- **R3** compare the sum with the 4.0 to 13.2 t DR-44 leaves. Whatever comes out, the sized range replaces the charge, as DR-44 says. The high end carries 25% for parts not thought of [CL].
- **R4** floor mass per m2 is reported beside two published space floors (11.8 and 22.5 kg/m2 for panels alone, ICES 2019). Outside 8 to 40 kg/m2 I stop and look for a mistake.
- **Controls:** C1 ring with two opposite loads, 0.1488 P R3/EI within 2%; C2 beam with a middle load within 1%; C3 forces balance in every case; C4 twice the elements changes stress by under 3%.
- **Decoys:** the picked beam with half its flanges must fail R1; leaving out the arrival case must give a lighter floor, or arrival was not what sized it.

## Predictions
Two posts win. Arrival at Mars sizes the floor and launch sizes the racks. Floors 10 to 16 kg/m2. The sum is 9 to 16 t, so the charge turns out too small at its high end.

## Reported whichever way it lands. Not a structural review: joints, fatigue, shaking and sound in flight, and how the ship holds the room are not looked at (OI-289).
