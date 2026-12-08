# E-324 report: Mars structures walkthrough

Date 2026-12-08. Decided by Christopher (DR-102, OI-423); built by Claude [CL] from E-323's reviewed records only, under checks frozen before any code (prereg_E324.md d9ecf1d3). AI safety gate not yet passed; human review required (DR-25).

Verdict: PASS on attempt 2 (attempt 1 FAIL, reported below).

## Plain-language summary
The Mars base can now be explored in 3D at walkthrough/structures.html: the four growth rooms, the commons, the spine, the hatches and crossovers, the Lookout, and outside, the reactors 3 km away, the landing pad 2 km away, the radiators and the CO2 intake. You can stand in a growth room's aisle between the rack rows. Every object opens its record and says how sure it is: printed on the drawing, only drawn, a distance with an illustrative direction, or not decided. The crew habitat is someone else's design, so it is an empty, labelled box; nothing was invented inside it. The first attempt drew the vessels 4 cm too long, because it added up rounded printed numbers; the second takes the printed overall length directly and passes every check.

## Checks
| Check | Attempt 1 | Attempt 2 |
|---|---|---|
| A1 every object has a record; every record has an object | PASS (135 objects, 25 records) | PASS |
| A2 printed sizes within 0.02 m | FAIL: growth 17.56 m and commons 16.56 m (rounded cylinder plus two rounded heads) | PASS: 7.70, 17.52, 16.52, 3.44, 26.1, 8.70, 1.0, 6.94 |
| A3 reactors 3.06 km and pad 2.0 km from the base centre, within 1% | PASS | PASS |
| A4 status on every panel (41 panels); partner volumes empty; illustrative placements labelled | PASS | PASS |
| A5 decoy scene (growth module 19.52 m, object with no record) rejected | PASS, both caught | (unchanged) |
| A6 E-322 checks on modules 1 and 2 | PASS | PASS |
| A7 no console errors at 1280 and 390 px | PASS | PASS |

Disclosed changes: attempt 2 also decluttered labels (main labels only by default, detail labels on a switch), moved the base camera closer and fixed the panel's removal of review notes. After the pass, presentation-only changes (reactor bearings spread to 115 to 175 degrees, one reactor label, base labels hidden in the site view, higher site camera, smaller phone hint); all checks rerun and passed each time. Every version is hashed in FROZEN_HASHES_E324.txt.

## Limits (OI-423)
At whole-site scale the 8 m reactor units are too small to see; only their label marks them. Ground height and the facing of the layout are illustrative. Earth twin and Moon sites are next. Tested in headless Chrome only, not on real phones or with a screen reader.
