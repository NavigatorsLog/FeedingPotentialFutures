# TP-41: joints opened by hand, and parts made on the base
AI safety gate not yet passed; human review required (DR-25). Written 2026-12-30 by Claude [CL] from E-533. Not run. No spending is approved. Where: a bench on Earth, then the Earth twin.

## Questions
1. Do the joints of D-807 open and close by hand, without spilling, as often as a long base life asks?
2. Can someone who has never seen the base join the wrong two?
3. Is a milled or printed part as strong as the one it replaces?

## Arm A: joints
| Joint | Pieces | What is done |
|---|---|---|
| Hand clamp with PTFE gasket, 29, 60 and 102 mm | 3 of each size | 200 openings each |
| Quick disconnect, titanium and PTFE, 10 and 13 mm | 5 of each | 500 openings each, full of plant food |
| Quick disconnect, steel, 13 mm | 5 | 500 openings, full of silver water |
| Keyed plug, sizes 12 and 4 | 5 of each | 500 openings, power off; then the full load for 24 h |

**Passes if:** no leak at 1.5 times the pressure after the last opening; liquid that escapes at one opening stays under the limits in inputs_E533.json; each joint opens and closes in the time E-533 used, bare-handed and in work gloves; plug contacts stay within the voltage drop of their standard.

## Arm B: wrong joining
Ten people who have not seen the base each get eight pairs to join, four right and four wrong, in an order drawn by lot. **Passes if** no wrong pair can be joined. **Control:** the same test with one key for all must fail.

## Arm C: parts made here
Twelve parts of each of three kinds (K03 pipe bracket, K06 valve handle, K15 roller): four bought, four milled, four printed in steel. Labels hidden from the person who loads them. **Passes if** every milled and printed part holds 1.5 times its duty load, and the weakest is at least 80% as strong as the weakest bought one.

## Rules
Rules are frozen before the first joint is opened. Every result is reported, whichever way it comes out. One pass is one look; a second, separate run is needed before anyone says "proven".
