# E-248 preregistration: hash the 379 placeholder evidence IDs (OI-318)

AI safety gate not passed; human review required (DR-25). Written by Claude [CL] on 2026-12-03, before the new index was built on the repository.

Plain-language summary: the question ledger marks an answer STALE when the evidence it cites changes. For 379 IDs (drawing sheets, holds, hazard groups, public claims and occupancy holds), the index only records that the ID exists. So if one of them changes, the answers citing it never go stale, and 154 answers cite at least one. The new index hashes each one from its own record:
- sheets and holds from the drawing records, now kept in the repository;
- hazard groups and occupancy holds from the hazard register rows;
- public claims from the claims record.

This test asks two things. Does a real change still mark the right answers stale? Does re-issuing a drawing with nothing new in it leave them alone?

## Instrument (frozen with this file)

| File | sha256 |
|---|---|
| question-ledger/tools/build_evidence_index.py (new) | c62b1b6e783a54684fd1721cd629b9ea1a3ee0dd5362a229b7f727598e18ae17 |
| question-ledger/tools/drawing_records.py (copies drawing content records into the repository) | 3340c2931eb918b8400a7f96bc7d97f7b65ba9b966be72f16055a081a628b4f0 |

The old builder is kept in superseded/build_evidence_index_pre_E248.py.

A sheet's hash covers what it says: texts with role and sources, symbol tags, line IDs and holds. It leaves out geometry and the title block, so a re-issue with a new revision letter and date changes nothing.

## Decision on living registers (OI-318 scope question) [CL]

Files under site/ stay pinned to the release as whole files. They are rebuilt every release, so a whole-file hash would mark every answer stale every time. Each record inside them is hashed on its own: catalog rows, decisions, test procedures, and now sheets, holds, hazard rows and claims. The ledger README stays living. It is a status page, and answers cite no record in it.

## Decision rules (fixed now)

- **R1:** no ID in the index carries the placeholder 'present'. An ID mentioned on the site with no record of its own gets no entry and is listed in evidence_unrecorded.json.
- **R2:** every ID cited by a current answer still resolves (no new L6 failures).
- **C1 (no churn, real change detected):** build the records for Rev DZ and for Rev EA in a scratch copy. Changed or added sheet hashes must be exactly {D-001, D-003, D-004, D-005, D-321}, the sheets E-245's control found changed beyond the title block. Among holds, exactly one is added (HOLD 161) and none is changed.
- **C2 (hazard row):** in a scratch copy, edit one cell of G016's row in the status register. Only G016's hash, plus any occupancy hold named in that row, may change.
- **C3 (hold owner):** in a scratch copy, change HOLD 147's owner item on D-321. Exactly HOLD 147 and D-321 may change.
- **R3 (report):** the answers that go STALE when the new index goes live are counted and listed. The prediction is exactly the 154 answers that cite a placeholder ID, because their recorded hash is 'present'. Each is re-confirmed against its now-hashed record and goes to blind review by two models before the ledger counts as passing again.

PASS if R1, R2 and C1 to C3 hold. Reported either way.
