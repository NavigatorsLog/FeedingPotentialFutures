# E-558 and E-559: what holds the corridor's lines, and can every sign in the commons be read?

Written 2026-12-31, before the programs were run. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices.

## Why
HOLD 75 and OI-636 name what the corridor's services still need: brackets, seals, low points, noise, bends in thin sheet, two cable routes. OI-425 asks what heat does to long pipes. And since E-550 three signs in the commons can be read from too few places.

## E-558: what I measure with
A frame program of my own (every pipe a chain of beams, elbows softer and more highly stressed by the piping code's factors), fed with the pipes as they are in the 3D model (services.json of Rev GQ). Shell and pipes shrink or grow from 22 degC. Three cases: running, warm corridor, no power. First two checks of the program itself: a straight pipe between two fixed walls, and an L-shaped pipe against the code's guided-beam formula.

**Ways to lead a pipe through the two inner walls.**
- S: fixed in every wall.
- B: fixed at one point only; at the walls a welded metal bellows lets it slide and keeps the air in.

Every clamp holds a pipe sideways and lets it slide along.

**Rules.**
1. A support at least every 1.0 to 3.5 m by size (maker's table), and each one reaches something firm: shell, deck or wall.
2. Full of water on Earth a pipe sags at most 5 mm between supports and stays under the code's stress.
3. Heat: the stress range stays under 1.25 Sc + 0.25 Sh (172 MPa) in every pipe in all cases.
4. No line pushes or pulls a wall plate with more than 2,000 N [CL].
5. Supports touch nothing else (5 mm) and stay out of the walkway.
6. All holes together leak at most a tenth of the vessel's limit.
7. Every low point of a line that carries water has a drain plug or can be blown empty from a place a hand reaches. The list is complete: every dip in the model is found by the program, decoy: one dip planted.
8. Noise in the corridor at ear height: at most 57 dB(A) at medium speed of all coolers of a piece, with the duct noise. Night speed is reported.
9. Sheet bends: the kind chosen costs no more pressure than E-544 counted.
10. D-205 gets the lengths of the model; the worst voltage drop stays under 2% [CL].

Of S and B the lighter one that passes. **Planted faults:** a pipe clamped hard beside a tee; a support left out of a 50 mm pipe.

**What I expect.** P1: S fails rule 4 by ten times on the big pipes. P2: B passes after clamps near some bends are moved. P3: clamps and bellows weigh 30 to 80 kg. P4: at least eight low points. P5: noise passes at medium speed by less than 5 dB.

## E-559: the signs
signs_E555.py, unchanged, with its try-out mode. A sign passes if it can be read from at least 80% of the places people come from (E-547 rule C). I may move, turn, enlarge or double the three signs. No other sign may get worse. Decoy: a sign behind a cabinet fails.
**What I expect.** P6: two of the three only need another place.
