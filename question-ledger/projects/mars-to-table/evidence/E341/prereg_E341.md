# E-341 preregistration: ledger hygiene (OI-440 fix-target staleness, OI-441 review-tree leak, and the answers they affect)

AI safety gate not yet passed; human review required (DR-25).

Written 2026-12-09 before any tool is changed and before any drift count is looked at.

## Plain-language summary
Two holes in the answer ledger came out of E-340's review rounds:
- An answer is flagged stale when the evidence it cites changes, but not when the open item it names as its fix changes.
- The copy of the repository given to blind reviewers still held two old verdict files.

E-341 closes both, proves each fix with a control and a planted decoy, then re-answers every answer the first hole may have hidden.

## Part A: review tree (OI-441)
Instrument: tools/nightly.py review_tree, plus a scanner (scan_tree.py) that lists every file under any evidence folder whose name matches verdict, adjudicat or key, or whose JSON has a top-level "verdicts" or "keys" object.
- Change [CL]: drop those files when building the tree.
- A1 positive control: the scanner on the current tree /tmp/rt_S51 must find the two E-310 verdict files. If it finds none, the scanner is broken and Part A stops.
- A2 decoy: a planted, untracked file evidence/E999/e999_verdicts_decoy.json (item IDs like R01, no question IDs, so the existing content rule cannot see it) must be absent from the new tree. The planted file is deleted afterwards.
- A3 no collateral: every file the new tree drops beyond the old one is listed; any that is neither verdict nor key material is a FAIL to report, not to explain away.
- Win if A1, A2 and A3 all hold, and the scanner finds 0 on the new tree.

## Part B: fix-target pinning (OI-440)
Instrument: check_ledger.py L7, answer.py and carry_forward.py.
- Change [CL]: when an answer names an open item as its fix (fix matches OI-n), its hash is pinned in evidence_hashes beside the cited evidence. L7 and carry-forward already treat every pinned hash alike, so a changed fix target then marks the answer stale.
- Existing answers get the pin once, by a backfill script (backfill_fix_pins.py), only after Part C has re-answered the known drift. The backfill changes evidence_hashes only; the answer text, its hash and its review are untouched.
- B1 positive control (on a scratch copy of the ledger): edit the status text of one open item that some answers name only as their fix. The new check must flag exactly those answers (count computed independently from the answer files), and the old check must flag none of them.
- B2 decoy: edit an open item that no answer cites or names as a fix. Zero answers flagged.
- B3 carry-forward: in the scratch copy, an answer whose fix target changed must not be carried.
- B4 no-op on the real ledger after the backfill: the check gives the same verdict and the same counts as before.
- Win if B1 to B4 all hold.

## Part C: re-answer what the hole may have hidden
Candidates, fixed now:
- The 13 answers that name OI-263 as their fix (OI-440's list).
- Every current No answer whose fix names an open item whose status text says it is closed, fixed, resolved, addressed, superseded, merged or done (case-insensitive word match).
- The reopen queue from E-340's rounds: Q-0117, Q-0090, Q-2946, Q-1631, Q-2812, plus Q-1990 left from E-339.

Each is re-answered on its own merits. The old basis is struck, not deleted, and every first look goes to two blind reviewers with planted decoys.
- If the second candidate group exceeds 60 answers [CL], I re-answer a fixed random sample of 30 (seed 341). The rest stay listed as an open item rather than being rushed.
- Report: how many candidates changed answer, changed fix, or stood.

## Not claimed
This does not show that the ledger has no other blind spots. It closes two named ones.
