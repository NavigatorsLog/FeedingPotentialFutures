# E-564, amendment A4 (before the judging of the built model)
AI safety gate not yet passed; human review required (DR-25). [CL] = Claude's choice.
**Status.** The heat and jet sums (rules 1 to 4) have run; A1 to A3 say what was wrong. The pipes have since been placed by `lay564.py` and mended clash by clash with `judge564.py` against the model of Rev GU. That was fitting, not a test. The test is what follows: the pipes are built into the walkthrough, the new model is written out, and every rule is judged once on that model.

**Sizes on real lengths.** In G1 and G2 the pipes of A3 held too much water (112.6 and 114.1 L against 106). So there: risers 15.9 mm, mains 25.4 mm, cross pipes 22.2 mm in half loop A and 19.05 mm in B, and 9.5 mm for the middle bar [CL]. In G4 the cross pipe of A is 31.8 mm. `net564.py` adds up flow, loss and water along the pipes as they lie, with 0.2 kPa for two open valves at each riser foot [CL]. Inputs: `inputs_E564_A4.json`.

**Rules, made exact before the judging**
- Rule 7: distances are exact (triangle to pipe axis), 9.8 mm passes as 10 (the drawing rounds to a tenth of a millimetre), 4.8 as 5.
- Rule 8: instead of a table of spans, each room's pipes are worked out as one frame (`frame564.py`, the limits of E-562: 172.5 MPa range of stress between hot and cold, 500 N on a clamp along the pipe, 5 mm of sag). Every clamp touches a rack or the floor frame.
- Rule 9: above the floor, the reach program of E-563 (A10) with the new pipes added to the model: both valves at each riser foot, and the end block of every lamp. Under the floor (jets, self-acting valves, strainers, hose ends): a free place to kneel of 0.5 x 0.6 m, 1.0 m high, whose middle is within 0.60 m sideways, and the thing at most 0.65 m under the floor [CL].
- Rule 11: the page tests of Rev GU give the same verdicts; no new clash, no floating piece.

**Planted for the judging:** a riser moved 150 mm into its rack; a clamp moved 60 mm off its post; a valve put behind the middle of a rack; a frame without the clamps of one riser. Each must be refused.

**Found on the way, to be reported:** the map of pipe ends in `frame564.py` overwrote itself where two arms start at one point, so the inner arms hung on nothing in the first stress sums; those numbers are void. The first sums of stress after the repair failed (187 to 194 MPa) and the layout was changed, not the limit.
