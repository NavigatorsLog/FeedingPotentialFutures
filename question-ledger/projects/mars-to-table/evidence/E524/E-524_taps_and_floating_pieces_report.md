# E-524: does the walkthrough work under a thumb, and does anything float?
Navigator's Log R&D, 2026-12-29. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices.

**Why.** Christopher tried the walkthrough on his phone and saw two faults: the yellow handrails in the corridor float, and "Open the hatch" does nothing at any door. Both were real, and both had passed my checks.

## In short
- **The button now works.** It had no tap handler at all; only the E key on a keyboard opened a hatch. All 10 hatches now open by tap, from every side a person can stand on (18 taps out of 18). On the version that was online, all 19 taps tried failed.
- **The handrails are on the wall.** They hung half a metre from it. They now run 50 mm off the wall on brackets.
- **More was floating than he saw.** With a stricter check, the version online had 27 loose pieces indoors: 6 handrails and 21 ceiling lamps. Outside, 111 of the 850 loose rocks hovered, one by a metre. The ground ended at 1.6 km, so the reactors at 3 km, the landing pad and 42% of the reactor cable stood on nothing. All are fixed; the count is now zero.

## Why my checks missed them
- The hatch check pressed the E key. It never touched the screen, so it could not see that the button was dead.
- The floating check counted a loose piece as fixed if it carried the name of the shell. The handrails and lamps did. Outside, it took the rocks for ground.
- E-513 and E-523 therefore said "nothing floats" when 27 pieces indoors did. E-513 is corrected.

## Rules and results
| Rule, fixed before the final run | Online version (control) | New version |
|---|---|---|
| T1 every hatch opens by tap, from both sides where a person can stand | fails, 0 of 19 | passes, 18 of 18 |
| T2 every other control a phone shows does something | not run | passes: 136 taps, none dead |
| T3 nothing floats, and only the shell or the ground counts as fixed | fails: 27 indoors, 8 rocks within 95 m | passes: 0 in all rooms, the corridor and outside |
| T3 to the horizon (added, amendment A1) | 111 of 850 rocks, 4 reactors and the pad in the air | 0; the cable never more than 0.5 m over a dip |
| T4 the checks of E-523 still pass | | passes: 1,023 trays move, 160 sizes match, page load 498 drawing calls (limit: under 500), walking, floor, building stages, soil and robot unchanged |

## What changed in the model
- The button opens and closes hatches.
- Handrails: 1.02 m above the floor, 50 mm clear of the wall, on brackets about 0.9 m apart [CL].
- Ceiling lamps in the corridor and the crew room hang on two cords each.
- The ground reaches 3.6 km. Rocks, reactors, pad and cable are set on the ground as drawn. The ground under the pad and the reactors is levelled.

## What this does not show
- My own test was wrong twice before it was right: it called the Moon button dead, then six dots, because it aimed at labels instead of dots and left cards open. The page was fine in both cases.
- The phone was emulated. A thumb on a real phone is the last word, and that is Christopher's.
- **No drawing shows handrails or how the lamps are held (OI-617).** The heights and gaps here are guesses, not from a standard. In low gravity people pull on rails to move and to stop, so their strength matters.
- The hills, rocks and cable route are for viewing only. They are not a site survey.

## Lesson for the checks (DR-211)
A check must use the page the way a person does: by tap on a phone. And a piece counts as fixed only if it touches the shell or the ground, whatever its name is.

Evidence: `question-ledger/projects/mars-to-table/evidence/E524`.
