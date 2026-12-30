# E-531: ribs across the escape doors
Navigator's Log R&D, 2026-12-30. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices.

**Why.** Christopher sent a picture of G4 with a rib across the escape door: "I see a problem".

## In short
- **It was a real design fault, not a drawing slip.** A shell rib ran through all six escape openings. E-481, which chose the places, had listed the frames under "Not checked".
- **The doors have moved** to stand midway between two ribs, with 20 mm to spare on each side.
- **Nothing was lost:** the same 20 trays give way, and the longest escape is 23.99 minutes against a limit of 30.

## Where they are now
| Tunnel | Joins | Was (m past the middle of the room) | Now |
|---|---|---|---|
| XO-01 | C1 and G2 | 4.91 and 4.41 | 5.5 and 5.0 |
| XO-02 | G2 and G4 | 5.63 | 6.0 |
| XO-03 | G1 and G3 | 5.63 | 6.0 |

The commons needs one more rib and floor beam (130 kg), and its left dining table turns lengthwise and loses 0.2 m. The seats stay.

## Rules and results
| Rule | Result |
|---|---|
| Y1 clear of every rib by 10 mm | PASS, 20 mm |
| Y2, Y3 trays, lanes and escape time | PASS |
| Y4 tunnel and shell hold twice the pressure | PASS: tunnel 307 of 323 MPa, shell beside it 228 |
| Y5 rays through each opening in the 3D model | PASS: no rib. In each old opening 13 of 117 rays hit one |
| Y6 the picture looks right | looked at by Claude |
| Y7 no pipe in the way, no tray without water | PASS after a fix |
| Y8 at least 0.90 m free on the way to each door | commons PASS, 0.92 m; **growth rooms FAIL, 0.75 m** |
| Control: the old places | fail, as they must |
| Decoy: a round tunnel 1.6 m across | fails, as it must |

## What went wrong in this study
- I first gave the tunnel round ends. They would have cut the door's corners. It is now a rounded rectangle (A1).
- **Moving the doors made a new fault, and the new check caught it.** A plant food pipe ran through G2's doorway, and two peanut trays beside it had no water. Both are fixed, and the check now runs before every release (A2).

- **The turned table narrowed the way to the commons door** to 0.75 m. It is now 2.3 m long, still four seats a side, and 0.92 m is free (A3).

## What it found that is older
In the growth rooms the strip at the hatch end, where a person crosses from the middle lane to a side lane, is only 0.72 to 0.75 m wide. No earlier study had asked. It is about as wide as the escape door, so a person with a breathing set gets through, but it misses the 0.90 m I set (OI-626).

## Not proven
- The tunnel works at 95% of its strength at twice the load. A pressure-vessel engineer must design the openings (OI-581).
- The input list was gathered into one file after the run. The numbers were in the plan before it.

**Decision:** DR-217. **Maturity:** one look, on paper and in the model.
