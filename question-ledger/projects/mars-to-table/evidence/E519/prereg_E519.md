# E-519: one set of sizes for the tray, the rack, the lift and the harvest cell (OI-605)
Navigator's Log R&D. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Frozen 2026-12-29 14:54 PT.

**Not blind.** I did sums by hand first (NOTES.md), so options C, D and E were shaped to fit rules F1 to F7. Before the freeze only the two controls were run (below). What is still open: whether any option holds when all rules are run together, what the racks then weigh, and whether the 3D model agrees.

## Why
E-513 found that the harvest cell does not fit the tray. Two 0.60 m trays need more room than there is between rack posts, the posts stand inside the outline of a 0.55 m tray, and the lift is 0.30 m deep for a tray 0.60 m long.

## Question
Which one set of sizes lets every tray leave its place, travel to the cell and come back without touching anything, with no crop place lost?

## What I measure with
1. `fit_E519.py` (hash below): plain sums on the drawn sizes of Rev GC, with E-503's frozen floor model for rack mass and floor beams.
2. The 3D model once the winner is drawn: E-513's `sound.py`, unchanged, and a sweep of every tray along its path.

## Options [CL]
- **A** as drawn at Rev GC. Control: must fail F1, F2 and F6.
- **B** a smaller tray (0.483 x 0.558 m) in today's racks.
- **C** lower racks with the tray turned a quarter, 0.55 m along the room; upper tier as now.
- **D** tray as now everywhere; rack posts at the back only, tray shelves on arms, like shop shelving. The posts of each inner pair are shared and also carry the upper tier.
- **E** the tray turned everywhere.
- **F** a nearly square tray, 0.571 x 0.578 m.
In C to F the rows may move outward; the three lanes stay 1.0 m.

## Rules (all must hold)
- F1 At least 5 mm free beside each tray where it stands [CL].
- F2 No post or hanger in the path of a tray; at least 10 mm beside a tray that slides lengthwise to the lift [CL].
- F3 Three straight lanes, 1.0 m clear (D-410).
- F4 Racks at least 50 mm from the liner at every height.
- F5 Upper tier at least 20 mm from the return duct and 50 mm from the largest supply duct (G4).
- F6 Lift platform as long as the tray plus 10 mm.
- F7 All eight stations of D-411 at their listed sizes, turned or moved to another column if needed, stand between the lifts and outside the lanes, 10 mm apart, with at least one shelf the size of a tray on each side for crew. Lift masts are counted.
- F8 No place lost (1,036 over four rooms) and no tray under 0.33 m2.
- F9 The robot reaches the middle of each lift with its arm and carriage inside the work area. If that needs a wrist that turns, say so.
- F10 Rack frames at most 10% heavier than E-503's.
- F11 Hangers of the upper tier carry twice the arrival load (4 g) without buckling.
- F12 The outer racks cover at most half of the wall slot (E-507 still worked with half of every opening blocked).
- F13 E-503's floor beam (120 x 50 mm) and posts still pass every load case with the racks in their new places.

## Controls and decoys
- Controls, run before the freeze: rack mass 0.7166 t a room (E-503: 0.717); floor beam 233.8 MPa, post 13.59 kN, sag 3.18 mm (E-503: the same).
- Decoys: option D with lanes of 0.90 m must fail F3; option D with a lift 0.45 m deep must fail F6.

## Choice
Of the options that hold every rule, the least added rack mass. Within 5% of the racks' mass, the one where a tray lies the same way everywhere, so the robot needs one grip.

## In 3D, after drawing the winner
- S1 `sound.py` finds no robot clash in any room.
- S2 Every place can be emptied: the tray, swept along its path in 10 mm steps, touches nothing but the shelf it stands on.
- S3 The Rev GC model fails S2.

## What counts
Adopt the winner only if F1 to F13 and S1 to S3 hold. If nothing passes, report which rule stops each option and leave OI-605 open. Published either way.

## Limits known now
Rigid boxes. No bending of a loaded tray, no tolerances, leaves, pipe hook-ups or hand room. Arms and posts are sized by hand formulas for steady loads; no joints, shaking or sway. Lift mast not sized. Nothing built.
