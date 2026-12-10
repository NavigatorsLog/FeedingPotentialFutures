# E-360: stale drawing copies for reviewers, and a second look at every promoted gap

AI safety gate not yet passed; human review required (DR-25). Preregistered (prereg_E360.md, hash 5adcb57b) before any copy was replaced or any gap re-judged. Found while checking outside review R-13. Claude's choices marked [CL].

## Plain-language summary
The drawing files our reviewers read had not been updated since Rev EG on 5 December; the published drawings are at Rev EQ. 17 of 53 sheets changed their wording since then, mostly numbers from the bigger crop plan. ~~No ledger answer cites those files, so no published answer rested on them, but today's gap reviews did.~~ 49 ledger answers cite those sheets by number (D-100, D-413 and others); the evidence index fingerprints them from these copies, so those answers had been checked against Rev EG without anyone knowing. My first scan missed them because it looked only for file paths. Refreshing the copies made all 49 stale, as the ledger should; they are re-checked against Rev EQ and reviewed before this release. Today's gap reviews read the stale copies too. The copies are now current (the old ones are kept), the step that publishes a drawing revision now refreshes them, and a new release check fails if they fall behind again.

The second look mattered more than the stale drawings. A fresh blind judge, given the current drawings, re-judged all 33 gaps we had promoted to open items: 10 no longer stand (1 already covered, 9 partly answered) and are struck back to quarantine. Only 2 of those 10 involve a drawing that changed. The other 8 are simply a second judge reading the same record differently. A single blind judge is not enough to promote a gap.

## Results
| Step | Result |
|---|---|
| Control: revision check on the old copies | FAIL, 53 stale copies, as required |
| Copies refreshed from the Rev EQ build; Rev EG kept in evidence/drawings/superseded_RevEG | done |
| Revision check on the new copies | PASS; warns that the water and air models were built from Rev EG |
| Air model (D-310, D-320) against Rev EQ | same 48 and 39 equipment tags; D-310's changes are schedule numbers, none of which the model shows: no rebuild needed |
| Publishing step (E331/publish_revision.py) | now moves the old copies aside and writes the new revision's copies; tested on a scratch copy, output identical |
| Second blind judge on 33 promoted, open gaps | 23 still not covered; 1 covered (OI-481, by OI-290); 9 partly (OI-467, OI-470, OI-479, OI-482, OI-484, OI-486, OI-487, OI-489, OI-492) |
| Of the 10 changed, involving a changed drawing | 2 (OI-479, OI-489) |

## Decision (per the frozen rule)
The 10 are struck back to quarantine with the reason and cause. More than 3 changed, so E-356 and E-357 carry correction notes.

## What this says about the gap reviews [CL]
Across today's runs, one blind judge's "not covered" held on a second look for 23 of 33 promoted gaps (70%). The question ledger already requires two independent reviewers to agree before an answer stands; the walkthrough and sheet-check promotions used one. Recommended: promote a gap only when two independent judges both find it not covered.

## The 49 answers that cite sheets by number
34 cite a sheet whose wording changed since Rev EG; 15 cite only sheets whose wording is unchanged but whose stored form differs (the Rev EG copies came from an older export and could not be reproduced exactly) [CL]. All 49 are re-checked against Rev EQ by an answering agent, spot-checked by Claude, and sent through the usual two-reviewer cycle before release.
