# E-360 preregistration: stale drawing copies in the evidence folder (found while checking outside review R-13)

AI safety gate not yet passed; human review required (DR-25). Frozen and hashed before any drawing copy is replaced or any gap is re-judged. Claude's choices marked [CL].

## Plain-language summary
The drawing files that reviewers read (evidence/drawings) stopped being updated at Rev EG on 2026-12-05; the drawings are now at Rev EQ. 17 of 53 sheets changed their wording since. No ledger answer cites those files, but today's gap reviews (E-356, E-357) read them. This experiment brings the copies up to date, adds a release check so it cannot happen silently again, and re-judges every gap already promoted to an open item against the current drawings.

## Steps
1. Move the Rev EG copies to evidence/drawings/superseded_RevEG/ (kept, not deleted). Write Rev EQ copies from the Rev EQ build manifests (E071/revEQ/manifest_D-*.json) with the same fields as before (sheet, title, title_block, texts, symbols, lines, holds, hold_refs).
2. New check tools/check_drawing_rev.py, run before every release:
   - FAIL if any evidence drawing's revision differs from the published drawing package's revision;
   - WARN (listed, not blocking) for each walkthrough model built from an older revision of a sheet whose wording has changed since [CL].
   Control: run on the Rev EG copies first; it must FAIL. Then on the Rev EQ copies; it must PASS.
3. Re-judge, blind, every gap promoted to an open item from the walkthrough and the sheet check that is still open (the re-gate's not-covered gaps and OI-483 to OI-492), against the full record with the Rev EQ drawings, using the same judge instructions as E-356.

## Decision rule (fixed now)
- A promoted gap the judge now finds covered, or only partly answered, is struck back to quarantine with the reason (rule C3), as in E-356.
- A gap still not covered stands.
- The count of changed verdicts is reported either way. If more than 3 of the promoted gaps change [CL], the earlier reports E-356 and E-357 get a correction note naming them.
