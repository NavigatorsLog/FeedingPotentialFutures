# E-327 report: explicit structure records for the Moon base

Date 2026-12-08. Third site of the structures walkthrough (DR-102, OI-423). Built by Claude [CL] under a plan frozen before review (prereg_E327.md). AI safety gate not yet passed; human review required (DR-25).

Verdict: PASS (first round).

## Plain-language summary
The Moon base was written down as 11 records from D-401 and D-406, with D-400 where the Moon sheet says the base is the D-400 arrangement unchanged: the vessels and spine under 75 g/cm2 of regolith, the Lookout looking level toward Earth, four reactors 3.06 km out, the landing pad 2,000 m out, the emergency radiator, the CO2 buffer in the commons stores, the dust lock between the habitat and the spine, and the habitat itself as someone else's design. The coverage check ran before review and found nothing missing. Two AI reviewers caught all three planted wrong records and confirmed all 11 real ones.

## Results
| Check | Result |
|---|---|
| R1 coverage, run before review | PASS: every HOLD and tag on D-401 and D-406 in a record or the out-of-scope list |
| R2 blind review (11 records, 3 decoys) | Both reviewers flagged all 3 decoys and confirmed all 11 records |
| R3 status mix | dimensioned 2; drawn, not dimensioned 2; distance only, direction illustrative 2; value printed, position not given 2; not established 2; partner volume, not defined 1 |

## Noted by a reviewer
As on the Earth twin, two "drawn, not dimensioned" records carry related printed numbers (the cover's 75 g/cm2 and the Lookout's -10 to 12 degree field) while their sizes are not printed. Accepted by both reviewers; kept as a known limit of the status key.

## What this allows
E-328 may build the Moon structures walkthrough from structures_moon.json only. Inside the vessels, the Moon is D-400 unchanged; the walkthrough links to the Mars base and modules 1 and 2 for the inside rather than drawing anything the Moon records do not hold.
