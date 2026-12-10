# Workforce Walkthrough, phase 3 deep walks under protocol v3 (E-355) (QUARANTINE)

AI safety gate not yet passed; human review required (DR-25). Scored against PROTOCOL_v3.md (hash 017d4e34), frozen before the test list was drawn; test list sealed (9c38a0af) before the discovery map, the capability cards or any walk was written. Claude's choices marked [CL].

## Plain-language summary
Christopher's idea worked for what he hoped: when each person had to follow their task down to the numbers they would rely on, every gap they found that the record lacks was an engineering gap (8 of 8). The shallow walks found mostly people-and-paperwork gaps (2 engineering out of 32). But the test of finding known gaps still came in under the bar (40% against 50%). A side-by-side check showed the depth did not move that score, and the matching itself wobbles by about one item between runs. The bigger reason for the misses is which people were walked: no one at the twin looks after air handling or the gas banks, so gaps there were never reached. The method pauses a third time, as the rule requires.

## Numbers
| Measure | Result | Bar | Pass? |
|---|---|---|---|
| Deep walks | 6, 20 needs, every one followed to its layer and lens | | |
| Confirmed new gaps | 8, or 1.33 per walk | at least 1 per walk | yes |
| Partly covered / covered | 7 / 5 (mostly OI-203, the chamber design item) | | |
| Invention leaks surviving review | 0; the gate flagged 1 (WW-N-0094, "MDP-01 on the twin one-line"), overturned by the writer on evidence: D-202's own description says utility, solar and generator "feed the same MDP-01". The gate packet lacked the drawings; disclosed as a writer overruling a reviewer | none | yes, with that disclosure |
| Known-gap recall, partials at half | 4.0 of 10 = 40% (1 match, 6 partial) | at least 50% | **no** |

**Decision: paused** (third time on phase 3).

## D7: did depth find engineering gaps? (H-ENG)
A blind labeller marked all 112 needs, shuffled and renamed so it could not tell which run each came from.
| | Confirmed gaps | Engineering | Share |
|---|---|---|---|
| Shallow walks (E-353, E-354) | 32 | 2 | 6% |
| Deep walks (E-355) | 8 | 8 | 100% |
**H-ENG passes** (bar: at least 30% and at least twice the shallow share). Caveat: the deep chains are built to reach numbers, so a high engineering share is partly by construction. What is not by construction is that a blind gate found 8 of those 20 engineering needs absent from the record, about the same confirmation rate as the shallow walks (40% against 35%).

**Depth and lens.** All 8 confirmed gaps were found at layer 4 (the basis behind a check). Lenses: Process 4, Curiosity 2, Obligation 1, Responsibility 1. The discovery map of the 13 already-seen twin gaps showed the same: 11 of 13 surface at layer 3 or 4.

## Recall, with a control
The same blind matcher was run a second time with only the shallow-walk needs (no deep walks).
| Needs given to the matcher | Match | Partial | None | Score |
|---|---|---|---|---|
| All 112 | 1 | 6 | 3 | 40% |
| Shallow 92 only | 2 | 5 | 3 | 45% |
The deep walks did not raise recall. Three items were judged differently between the two runs on overlapping evidence, so the matcher's own noise is about one item (10 points). With 10 items, a true rate of 50% would score 4 or fewer of 10 about 38% of the time [CL, binomial, treating each item as found or not; half credits make this approximate]; the recall test is too small to separate 40% from 50%.

## Why the misses: breadth, not depth
The three items no run reached are air design (OI-100: fans, ducts, humidity and CO2 set points), small leaks at the outside gas banks (OI-159), and missing numeric pass rules (OI-371, or partly). The phase 3 roster has no air-handling or gas-systems technician (roster v1, WW-R-020 to 031), so no walk went near them. Depth helps a role find what is under its own work; it cannot reach work no role owns.

## New engineering gaps the record lacks (8, held in quarantine)
Vacuum pump motor ratings and starting currents; a fault-current and protection coordination study for the twin one-line; a load restart sequence after transfer to check against the generator's step capacity; the twin's dc circuit list with currents and conductor sizes; nutrient loop design flows and head losses; the TP-12 bench loop's flow and allowed pressure drop at the filter; the expected O2 rise per sealed window against analyser drift; the grow-light layout and mounting heights that give each crop's PPFD.

## Disclosed limits
The writer has read the record; the capability cards draw on general trade practice [CL]; the development map was built from the method's own past misses. The gate packet omitted drawing descriptions, which produced one false invention flag; future packets include them.

## Correction (E-356, 2026-12-09)
The gate reviewers for this run were not given the drawing sheets. A re-check with the drawings (regate_with_drawings.json) found some gaps counted here as "not covered" are partly or fully answered. Corrected counts and the struck open items are in stage24/RESULTS_v4.md. The figures above are left as first reported.
