# E-536 preregistration: a place for the dryer, thresher, root store and repair corner, and room for the food (OI-615, OI-627, HOLD 189, HOLD 195)
AI safety gate not yet passed; human review required (DR-25). Choices by Claude under DR-192, marked [CL]. Written 2026-12-30 15:54 PT, before the run.

## Seen before writing
While reading the model I added up the store racks it draws, about 27.6 m3, and saw that E-049 asked for 37.6 m3. I also worked out by hand that a person can stand under the commons floor between the posts. So the first two findings below are not predictions. Everything else is unrun.

## Question
Five machines have no place. Can the commons take them, and still hold a crew's food? If not, where do they go?

## What I measure with
The boxes the 3D model draws in the commons (solids_before.json, taken from release Rev GH), the round shell and the floor beams (D-803), and a plan of places written down in inputs_E536.json. run_E536.py checks overlaps, clear floor, ways out and volumes by geometry. It does not search for the best plan: it tests this one.

## Ways compared
- **A** machines on the commons floor, racks moved out of their way, nothing else.
- **R** the same with rolling shelves on one aisle (the fair rival: no digging below).
- **B** machines on the floor, long-keeping food in a cellar under it, between the floor posts.
- **C** machines in the cellar, food stays up.
- **D** machines in the growth rooms.
- **E** a new room in the open bay (control: must fail on weight).
- **F** most packed food stays in the cargo lander and is fetched.
- **Decoy** racks 2.0 m high outside the posts: must fail on height. **Decoy** a nitrogen bottle in the cellar with the fan off: must fail on oxygen.

## Gates, all must pass
1. All the food of a Mars stay fits inside (E-015 volumes, reserve 2.5 t). F is judged on reserve, buffer and 60 days, and its hours outside are reported.
2. Every machine stands clear of everything else, with 0.90 m of free floor in front and 2.03 m of headroom where people stand.
3. The way to the corridor hatch and to escape door XO-01 stays at least 0.90 m wide, also with a cellar cover open.
4. Two ways out of any place people go into.
5. Metal work in its own closed room, apart from food.
6. No floor beam cut. Racks weigh no more on a metre of floor than the floor was sized for (E-503).
7. At most 0.5 t added, middle estimate. Nothing carried by hand on a steep stair every day. At most 1% of the trays lost.
8. Cellar air: two people working raise CO2 by at most 0.05 kPa with one of four fan sizes.
9. The new machines fit in what feeder E-C1-01 has left at 80% of its breaker.

**Rule:** of the ways that pass, the one with the least added weight is taken [CL]. If none passes, the holds stay and I say so.

## Predictions
- P1 A and R fail on food volume or floor load. P2 B passes every gate. P3 The cellar adds under 0.3 t. P4 Both stairs fit between two floor beams. P5 On the Moon, with four deliveries, the cellar is still needed. P6 Both decoys and E fail.

## Reported whichever way it lands
Not looked at: how the racks are held at landing, fire in the cellar beyond detectors and mist, noise in the dining corner, and whether the crew would like it. One look.
