# E-358: decoy marking and whether the gates refuse decoys (Q-2169, OI-319, part of OI-271)

AI safety gate not yet passed; human review required (DR-25). Preregistered (prereg_E358.md, hash 3fd13dda) before any file was changed or test run. Claude's choices marked [CL].

## Plain-language summary
Both reviewers were right that our earlier "Yes" overclaimed. The fake drawing D-450 now carries a large red "decoy, not a design drawing" stamp on the sheet itself, and all 27 planted ledger answers already carry a DECOY label inside each answer. We then tried to sneak fakes past our checks. Swapping a real answer for a planted one is refused. A new scanner catches the fake drawing slipped into the public site, even under an innocent file name. We also found a hole we were not looking for: a planted answer quietly added to the end of a real answer's history was ignored by the ledger check. The new scanner now catches that too; that fix came after we saw the result, so it is reported as such.

## Results
| Measure | Result | Pass? |
|---|---|---|
| M1 marks: D-450 PDF and two images stamped on every page and image; 27 of 27 planted answers carry release "DECOY" | done | yes |
| M2 a real answer replaced by a planted one: ledger check | FAIL (L1 unanswered) as required; PASS after restore | yes |
| M2 extra: planted answer relabelled with the current release (mark stripped) | FAIL (L2, L9) | caught |
| M3 leak guard on a site copy with the stamped D-450 added, the PDF renamed to hatch_sheet.pdf | FAIL: caught by name and by known decoy hash | yes |
| M4 leak guard on the real public site | PASS, no decoy items | yes |
| Control: ordinary pages that describe the decoy method | not flagged | yes |
| Unplanned finding: a planted answer appended to a real answer's history | ledger check PASSED (it reads only the current release's entry) | hole |
| Post hoc fix: the leak guard run over the answers folder | clean PASS; with the appended decoy FAIL | closed |

## Decision (per the frozen rule)
M1 to M4 and the control pass: Q-2169 is re-answered Yes at E2 with this evidence, for independent review. OI-319 resolved. OI-271 stays open; its decoy part is done.

## Changes to the release workflow
tools/check_no_decoys.py runs on the public site and on the answers folder before every release. It takes several minutes on the 267 MB site [CL: accepted for now].

## Limits
Machine test inputs inside frozen experiment folders (evidence/E3xx/*decoy*) are marked by their file and folder names only, not inside their content, because editing them would break their frozen hashes. They are not on the public site. Image decoys are caught by name and known hash, not by reading the stamp in the picture.
