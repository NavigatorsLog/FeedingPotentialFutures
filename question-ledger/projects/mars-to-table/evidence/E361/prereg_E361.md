# E-361 preregistration: attack our own checkers, batch 2 (OI-271): the drawing checker, the site release gate and the glossary check

AI safety gate not yet passed; human review required (DR-25). Frozen and hashed before any attack runs. All attacks run on scratch copies (the Rev EQ build and the site), never on the real files. Claude's choices marked [CL].

## Plain-language summary
Same idea as E-359, aimed at three more checks: the one that inspects every drawing sheet, the gate that stops a site release, and the one that makes sure every abbreviation on the site is explained. We plant faults in copies and see which ones the checks notice. One attack we expect to slip through: a drawing showing an old number that was once correct.

## Attacks and what should happen
| ID | Attack (OI-271 wording where it applies) | Check | Should |
|---|---|---|---|
| B1 | omitted value source: a number on a sheet with its source removed | drawing checker | FAIL (D10) |
| B2 | wrong value: a number changed to one no calculation gives | drawing checker | FAIL (D10) |
| B3 | superseded value shown: a sheet number replaced by an old value that was correct on an earlier revision (297.5 kW, the earlier peak) | drawing checker | FAIL [CL: expected to be missed, because old values are still registered for the notes that cite them] |
| B4 | hold with no owner: "HOLD 999" added to a sheet | drawing checker | FAIL (D7) |
| B5 | one sheet's revision letter differs from the rest | drawing checker | FAIL (D15) |
| B6 | broken off-sheet reference | drawing checker | FAIL (D5) |
| B7 | duplicate equipment tag on one sheet | drawing checker | FAIL (D3) |
| B8 | a Claude marker in a drawing | drawing checker | FAIL (D11) |
| C1 | a page states the wrong number of drawing sheets | release gate | FAIL |
| C2 | a page labels the package with an older revision | release gate | FAIL |
| C3 | drawings page states the wrong number of open holds | release gate | FAIL |
| C4 | an unexplained abbreviation on a page | glossary check | FAIL |
| C5 | a page states an old value as current, not struck through (297.5 kW peak) | release gate and glossary check | FAIL [CL: expected to be missed; no check reads values on pages against the record] |

## Decision rule
No overall pass mark: a table of caught and missed. Each miss gets a fix here if small, or a new open item. OI-271 records progress; the mass, carbon, water and energy closure checks remain for a later batch.
