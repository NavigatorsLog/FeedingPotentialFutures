# E-311 amendment 1 (2026-12-06), written after stage 1 ledger review

AI safety gate not yet passed; human review required (DR-25).

## What was found
The ledger blind reviewers of packets P168 to P170 rejected several stage 1 corrections because the new fix was an open item that is already closed or partly done (for example OI-64 closed 2026-11-23, OI-338 addressed by E-300, OI-265 day-by-day model done in E-220).

Cause: the open item list given to the sweep reviewers and to the adjudicator (open_items.txt, 346 items) listed every catalogued item without its status. 132 of the 346 are closed or partly done (catalog status column; classification in oi_state.json, a keyword rule [CL]).

## How far it reaches (closed_target_check.txt)
- The census is not affected: no swept answer's current fix is a closed item (0 of 2,152); 21 point at partly done items.
- Correction targets are affected: in stage 1, 3 of 155 point at closed items and 6 at partly done items.

## Change (made after stage 1 results were seen; disclosed)
1. Correction targets must be open items (state "open" in oi_state.json). Every correction from stage 1 or stage 2 whose target is closed or partly done goes back to a second adjudication with an open-only list.
2. Corrections the ledger reviewers rejected (disagree or split) go to the same second adjudication with both reviewers' reasons.
3. Packet P167 was not accepted (the sonnet reviewer caught 3 of 4 decoys); its items are cut again with fresh decoys. No change to the items.
4. The census figures (WRONG, FITS, DISPUTED) are unchanged and are reported as they stand.
