# E-528: do the two views of the base show the same base?
Navigator's Log R&D, 2026-12-29. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices.

**Why.** Christopher sent eight phone screenshots of "How it is built" and "Outside" and wrote: "We've got some inconsistencies."

## In short
- **He was right.** I compared the two views part by part. On Mars 26 of 36 comparisons failed, on the Moon 29 of 38. So did about 20 of 45 to 50 name labels, which sat off their part or on something hidden.
- **The cause:** the two views were built from separate code at different times. I had checked each against the drawings, and never one against the other.
- **Now both use the same parts,** made in one place. The same comparison finds nothing wrong.
- **The soil cover had holes.** Seen from straight outside, 7% of the shell showed between the bags. Now it is 0.2%.

## What was wrong, and what is there now
| What | Before | Now |
|---|---|---|
| What the base stands on | beds and steel stands only in the build view; Outside had rooms flat on the ground | the same beds and stands in both |
| Insulation | only in the build view | in both; with the soil off, Outside shows the wrapped base |
| Doors | blank discs in the build view | the real hatches of D-404 |
| The cut-open room | white blocks on a floating floor | the real room, cut in half: racks, lamps, trays, beams, water panels |
| Room halves arriving | simplified racks | the real insides |
| Soil bags | flat bags on a curve, with gaps between them | bags drape and press together |
| Soil at the Lookout | a gap from the Lookout to the top of the dome, and no Lookout in either view | the Lookout is there and the soil closes round it |
| Power cables | seemed to break at a ridge, and ended in a spike | one unbroken line to the reactors; at the base they rise into the corridor |
| Doorway waiting for G3 | its neck would have stuck out of the soil | covered |
| Gas banks | missing from the build view | there from the step when the air goes in |
| Words | "under its soil cover" with the soil taken off; "two pieces" with no word of a third; five rooms in one view and three in the other | the words follow the soil button; the build says it is the first phase, and a tenth step shows the finished base |

"Two pieces" was true. D-801 has the corridor flying as three, with two in the first phase. The page did not say so.

## Rules and results
| Rule | Version online until now (control) | New version |
|---|---|---|
| R1 the same parts in the same place, within 10 mm | fails: 26 of 36 on Mars, 29 of 38 on the Moon | passes, all |
| R2 the sizes of D-404, D-801 and D-802 | fails: no hatch in any doorway | passes |
| R3 at most 0.5% of rays get through the soil | fails: 6.8% on Mars, 6.9% on the Moon | passes: 0.2% on Mars, 0.1% on the Moon |
| R4 cables 0.05 to 0.60 m out of the ground all the way | fails on Mars: up to 0.64 m; passes on the Moon | passes: 0.13 to 0.18 m |
| R5 every caption true in every state | fails: one caption for three states | passes, read by Claude |
| R6 name dots on their part and in sight | fails: 19 to 21 wrong a screen | passes: 0 wrong of 45 to 56 a screen |
| R7 earlier page checks, inside the old limits | | passes: all taps answered, 160 sizes match, nothing floats, no overlapping faces, every pipe still ends at something, page load 493 drawing calls (limit: under 500) and 596,000 triangles on a phone (limit 600,000) |
| Decoy: one bed moved 0.3 m | caught | caught |

## Notes
- My first taper for the bags made the holes worse, 12% instead of 7%, because the gaps lined up. The bags now bend round the curve and overlap by 4.5% [CL], as soft bags would.
- The ground is graded along the cable route in the model, so that the line can be followed by eye [CL]. No survey says what the ground is like.
- R1 compares the soil only on the sides with no neighbour, because rooms standing side by side share a wall of bags. It compares the corridor's hatches at the near end, because the far end moves on by one piece in the second phase.
- The checks for steps and soil had to be rewritten, because whole shells now come from the same objects as in the Outside view.

## What the comparison found in the plan itself (OI-619)
- **D-801 does not say when the Lookout goes on, nor the Moon's dust lock.** The model shows the Lookout from step 5 and the dust lock only at the end [CL].
- **The doorway waiting for G3 needs its own soil** in the first phase, and that soil has to come off again when G3 arrives. It is in no count of bags or days.
- **The Lookout has no soil over it.** What that means for radiation while someone sits there is open (OI-187).
- **The second phase has no steps.** G3, G4 and the third corridor piece have never been planned day by day.

## Limits
This shows that the two views agree with each other and with the sheets named here. It does not show that the base can be built that way.

Evidence: `question-ledger/projects/mars-to-table/evidence/E528`.
