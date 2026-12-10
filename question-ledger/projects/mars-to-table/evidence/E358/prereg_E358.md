# E-358 preregistration: decoy marking and whether the gates refuse decoys (Q-2169, OI-319, part of OI-271)

AI safety gate not yet passed; human review required (DR-25). Frozen and hashed before any file is changed or any test runs. Claude's choices marked [CL].

## Plain-language summary
Both reviewers said our "Yes" overclaimed: a fake drawing used to test our checks (D-450) looks like a real sheet and once reached the public site, and nobody has tested that our checks refuse fakes. This test marks every fake a person could mistake for real, and then tries to sneak fakes past the checks to see whether they catch them.

## Scope [CL]
- **Must carry a visible mark inside the item itself:** anything a person could read as a real design record: the D-450 drawing (PDF and two images in superseded/site_decoys) and the 27 planted ledger answers (decoys/decoy_answers.json).
- **Marked by name and folder only:** machine test inputs inside frozen experiment folders (evidence/E3xx/*decoy*). Editing them would break their frozen hashes; their file and folder names say "decoy". Disclosed as a limit.

## Measures
- M1: every item in the must-mark scope carries an in-content mark (D-450: a visible "DECOY: SYNTHETIC TEST SHEET, NOT A DESIGN DRAWING" stamp on every page and image; planted answers: release field "DECOY", checked for all 27).
- M2 (gate refuses a decoy among real answers): in a scratch copy of the ledger, replace one real answer with a planted one; check_ledger.py must FAIL; restored copy must PASS.
- M3 (leak guard): a new script, tools/check_no_decoys.py, scans the public site for decoy files and marks. Run on a scratch copy of the site with the stamped D-450 added: must FAIL. Run on the real site: must PASS.
- M4: the real public site contains no decoy item (M3's real run).
- Control for M3: the scanner must not flag the site's ordinary pages that only describe the decoy method (e.g. quality.html); a false hit on those is a fail of the scanner.

## Decision rule
- Q-2169 is re-answered Yes at E2 only if M1 to M4 and the control all pass; otherwise No, with fix OI-319.
- OI-319 is resolved if M1 and M4 pass. OI-271 stays open (it covers many more attacks); its decoy part is recorded as done.
- The reopen entry for Q-2169 is closed only after the new answer passes independent review.
