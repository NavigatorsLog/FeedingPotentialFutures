# E-520: change a water flow, see what moves (OI-606, second part)
Navigator's Log R&D. AI safety gate not yet passed; human review required (DR-25). Choices are Claude's [CL]. Frozen 2026-12-29 15:24 PT, before any run.

E-517 raised one room's light by 10%. This does the same with water: **every crop in growth room G3 (peanut and wheat) gives off 10% more water**, at the same light.

## What I measure with
- E-485's chain of room calculations, unchanged, with one factor on G3's water per square metre at each place the chain reads it, and with E-517's fix so that one room's change stays in that room.
- The Rev GC drawing program, unchanged, on the new tables; sheet text compared line by line with the same program on today's tables.
- The standing check from E-517 (tools/check_room_numbers.py) and a search of the site pages for the old numbers.

## What ought to follow, by physics (written before any run)
(1) water through G3's plants; (2) heat carried off as vapour; (3) condensate caught; (4) the condensate tank or its filling time; (5) how long the nutrient tank lasts with no return; (6) make-up water; (7) feed flow of the nutrient pumps or their share of spare; (8) air flow, coil temperature or reheat; (9) the room's share of the pump and fan allowance; (10) the feeder that carries them; (11) the base total of water a day; (12) the figure on the claims page and the home pages.
Should **not** move: G3's light, oxygen, carbon dioxide, harvest and plant food (the light is the same and the plants are no bigger).

## Rules
- R1 All 12 move. A link that stays put is a missing link, listed by name.
- R2 After redrawing, no sheet line still shows an old number whose table value moved.
- R3 Every old number left on the site is found by a check that already runs at every release.
- R4 With the tables changed and nothing redrawn, a standing check complains.
- R5 The null run (factor 1.00) is exact.
- Decoy D1: numbers of G1, G2 and G4 alone do not move. Decoy D2: the five things that should not move, do not.

## My guess
R5, R4, D1 and D2 pass. R1 fails on one or two links (6, 7). R2 fails on some typed sentences. R3 fails: the check was built around light, and water sentences may not be on its list.

## After
If a rule fails, the missing link or listing is added and tested with the null run and a planted fault. This says nothing about whether G3 should have more water.
