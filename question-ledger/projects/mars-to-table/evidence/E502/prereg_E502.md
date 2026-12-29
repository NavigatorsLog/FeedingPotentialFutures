# E-502 preregistration: does the 3D walkthrough show the soil plan of D-802?

AI safety gate not yet passed; human review required (DR-25). Decisions by Claude under DR-192, marked [CL]. Written 2026-12-29 04:43 PT by the clock, before the model was changed.

## Why
The build view still shows beds 5.1 m wide, soil lying straight on the Moon's blanket, and day 269. The outside view shows a smooth mound, which would take six times the soil we plan to move (D-801). D-802 replaced all of that.

## What will change
1. Beds 6.0 m wide, shaped to the shell, on both worlds.
2. On the Moon: the deck, its hoops and posts, and the plate and posts under each room. New part "DECK" with sizes read from D-802.
3. Bags stand off the shell by the height of the deck on the Moon.
4. A ninth step, "Cut open", that takes the outer half of room G1 away so the bed, blanket, deck, bags and racks show in one cut.
5. The outside view uses bags, not a mound. The gap for the Lookout window is left open in both views.
6. Days carry the 14 days for the wider beds.

## Rules, measured from the running model (vertices and instances), not from the numbers it was built from
- **R1 sizes.** Within 2 cm: bed width 6.00 m; post height 0.15 m; deck's inner face 0.215 m or less and 0.15 m or more off the shell; hoops and posts 1.0 m apart along the room (10 cm); no bag inside the shell or the deck on the Moon; soil at least 0.5 m thick over the crown (bags are drawn as two layers, so at least 0.45 m measured).
- **R2 worlds.** The deck shows on the Moon and never on Mars.
- **R3 steps.** Nine steps. In step 9 no part of G1's outer half shows. Days equal D-801's plus 14 from the beds on.
- **R4 speed.** No view draws more than 1.3 times the triangles of the heaviest view today on the same setting [CL].
- **R5 old checks.** The older walkthrough checks still pass: sizes, clashes, the walk, the hatches and the stage check (its day list and bed line are updated on purpose).
- **Decoy.** The checker must fail the old page on R1, R2 and R3.
- Pictures of both worlds are looked at by eye before release.

## Reported whichever way it lands.
