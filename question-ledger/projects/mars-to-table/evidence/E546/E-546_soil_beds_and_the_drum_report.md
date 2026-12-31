# E-546: eight things Christopher saw in the 3D base
AI safety gate not yet passed; human review required (DR-25). 2026-12-31. The rules were written down and fixed before the first run; three amendments, dated.

Christopher walked the base on his phone and sent seven points at 06:24 and one more at 07:33. All eight were real. This is what was behind each, and what it is now.

## In short
- **The soil under the rooms needs something to hold it.** Two rows of soil bags would slide. Three rows, laid before the room is set down and filled to the second, hold. The soil behind them slopes up to the shell, 1 in 1.8.
- **That works only if the soil has enough friction once packed: 35 degrees.** Test it at the site before a room goes down. Fine drift sand (18 degrees) fails.
- **It takes about two more weeks of digging** in phase 1: 93 cubic metres more on Mars, 111 on the Moon.
- **Potatoes now behave.** The drum in the 3D model has its own small gravity, for the Moon and for Mars. The potatoes roll, slide and come to rest before the lid opens.
- **You can see how a tray gets into the drum:** the tops come off on the cutting table, the robot turns the tray over above a funnel, the lid shuts, the clay falls through the mesh into a pan, and the potatoes drop into a crate.

## The eight points
| What he saw | What was wrong | What it is now |
|---|---|---|
| Cut open, one still can't see under the growth rooms | The insulation was not cut along with the soil | It is cut too: tanks, pumps and floor frame are in view |
| The connector to the habitat floats | No supports were drawn | Four stands, at most 5.9 m apart. The connector itself is by others |
| Cut-away soil still blocks the far hatch | The bags ran across the opening | A steel frame keeps an opening of 2.9 m free |
| Potatoes defy gravity when the drum stops | They were tied to the drum | They move by themselves and lie still after 0.7 s or less |
| How do potatoes get from the tray into the drum? | It was never drawn | Seven steps, shown one by one, also on D-414 |
| Gaps between the soil bags | The bags were straight boxes on a round shell | They bend with the shell; no gap in 5 million sight lines |
| The soil under the tubes looks cast in a mould | It stood there with nothing to hold it | A kerb of bags, and a slope the soil can hold |
| Soil in front of the room doors, inside the corridor | My new soil ran across the doorways | Free. Three rooms' outer shells also bulged through their doors; fixed |

## The kerb
Each way was judged on the Moon and on Mars, before the wall above it is built and after. Two textbook cases were worked out first: level soil gives 0.272 where the book says 0.271; sloping soil gives 0.344 against 0.302, which is on the safe side, as the rule allowed.

| Way | Sliding, at least 1.5 | Tipping, at least 2.0 | |
|---|---|---|---|
| Two rows, soil 1 in 1.5 | 1.27 to 1.33 | 2.0 to 2.1 | fails, also the slope |
| Two rows, soil 1 in 1.8 | 1.30 to 1.33 | 1.9 to 2.0 | fails |
| Three rows, filled almost level to the top | 1.30 | 1.29 | fails |
| Lowest row two bags thick | 1.95 to 1.99 | 4.8 to 4.9 | works, needs extra bags |
| **Three rows laid, two filled, 1 in 1.8** | **1.95 to 1.99** | **2.87 to 2.96** | **chosen, no extra bags** |
| Soil of 18 degrees; a single row (planted) | fails | | caught |

Before the wall is up is the weak moment. Once the room is covered the kerb holds more than four times the push. The room lies on 6.05 m of soil on Mars and 6.13 m on the Moon, where 6.0 is needed (E-499). Weaker soil can still do if it sticks together a little: 1.0 kPa at 27 degrees, 0.15 at 30.

The two steel frames carry one or two rows of bags: at most 28 MPa, and 3 mm of sag.

## How the page was checked
A program looks at the drawn picture itself and asks where each line of sight ends, on a phone and a desktop screen, for the Moon and Mars. The new page passes all eight points in all four. The last release fails every one of them, as it should. Point 3 is now judged with the surface lock of E-548 taken away, because the lock stands in front of that hatch on purpose (amendment A3).

## What went wrong on the way, and is kept
1. The first kerb I planned, two rows, slides. The rule was not changed; the kerb was.
2. The check found things nobody had asked about: loose soil standing open at the corridor's near end, a bed as rough as rubble, and shells through the doorways. The last fault is also in the published release.
3. The potatoes were still rolling when I opened the lid. It waits 2.2 seconds now on Mars and 3.2 on the Moon.
4. My check for point 3 once passed on the old page on Mars, where it had to fail. The limit was moved to the hatch itself, and then it failed as it must.
5. The phone drew the sky over Mars much too dark. Nobody had said so; it is fixed.

## What this does not show
- Nobody has pushed a real bag of this cloth. Its friction is taken from tests on another cloth (OI-589).
- The wall above the kerb at its full height, sunlight on the bags, and how fast robots dig.
- The potatoes in the model are twelve balls a tray. It shows the order of steps, not whether the drum cleans them. That needs a bench test (OI-233, HOLD 90).

**Open:** OI-589, OI-590, OI-233; HOLD 178, 179, 90.

Sources: SRC-490 to SRC-493; E-484, E-499, E-501, E-512, E-523; DR-231; D-414, D-801, D-802 (Rev GO). Files: evidence/E546.
