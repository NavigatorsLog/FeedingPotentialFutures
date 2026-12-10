# E-361: attacking our own checkers, batch 2 (OI-271): drawing checker, release gate, glossary check

AI safety gate not yet passed; human review required (DR-25). Preregistered (prereg_E361.md, hash 203d2e80) before any attack ran; every attack ran on scratch copies. Claude's choices marked [CL].

## Plain-language summary
We planted faults in copies of the drawings and the site. The drawing checker caught every fault but one, and the site's release gate and glossary check caught what they are built to catch. Both misses are the same kind of fault, and we predicted both: an old number that was correct on an earlier design, shown as if it were current, on a drawing or on a page. Nothing checks whether a value still belongs to the current design basis. The outside drawing review that arrived the same morning (R-14) names exactly this, configuration coordination, as the package's largest weakness. Building that check is now an open item.

## Results
| ID | Attack | Check | Result |
|---|---|---|---|
| B1 | value with its source removed | drawing checker | caught (D10) |
| B2 | value changed to one no calculation gives | drawing checker | caught (D10) |
| B3 | old value (297.5 kW, the earlier peak) shown as current | drawing checker | **missed**, as predicted: old values stay registered for the notes that cite them |
| B4 | hold with no owner | drawing checker | caught (D7) |
| B5 | one sheet's revision letter differs | drawing checker | caught (D15, D8) |
| B6 | broken off-sheet reference | drawing checker | caught (D5) |
| B7 | duplicate equipment tag | drawing checker | first attempt invalid (copied a tagless off-sheet marker; not counted); valid re-run caught (D3) |
| B8 | Claude marker on a drawing | drawing checker | caught (D11) |
| C1 | wrong number of drawing sheets on a page | release gate | caught |
| C2 | package labelled with an older revision | release gate | caught |
| C3 | wrong open-hold count | release gate | first attempt hit a struck-out old count, which the gate rightly ignores (not counted); valid re-run on the live count caught |
| C4 | unexplained abbreviation used once | glossary check | **not flagged, by design**: the rule (rule_GLOSS) counts only abbreviations used at least twice; used twice, caught |
| C5 | old value (297.5 kW) stated as current on a page | release gate, glossary | **missed**, as predicted |

## What follows
- OI-494 (new): a design-basis check that lists every value on a sheet or page that belongs to an earlier crop plan or revision and is not struck or labelled as such. It answers B3, C5 and R-14's main recommendation.
- The single-use abbreviation limit is a documented design choice of the glossary rule; kept, now reported.
- The two invalid first attempts (B7, C3) were my targeting errors; both are recorded and re-run.

## Still not attacked (OI-271 stays open)
The mass, carbon, water and energy closure checks.
