# E-341 report: ledger hygiene (fix-target staleness OI-440, review-tree leak OI-441)

AI safety gate not yet passed; human review required (DR-25).

## Plain-language summary
- **Two holes in the answer ledger are closed, each proved with a control and a planted decoy.**
- **Hole 1: a changed fix item never made an answer stale.** Answers went stale when their cited evidence changed, but not when the open item named as their fix changed. Now the fix item is hashed too. On a test copy, editing one item flagged exactly the 136 answers that name it as their fix; the old tools flagged none of them.
- **Hole 2: the reviewers' copy held old verdict files.** The copy given to blind reviewers held 35 verdict and key files, not the 2 first reported. All are now left out, including a planted one the old rule missed, and nothing else is dropped.
- **Hole 1 was hiding real problems.** Of the 14 answers that named OI-263 as their fix, 10 needed a changed answer or a changed fix. In a random sample of 30 other candidates, 2 did. The other 94 are listed as OI-444.
- **Every re-answer had two blind reviewers.** The reviewers sent five of my first re-answers back, and each was corrected and then agreed. Every reviewer caught its planted decoy.

## Part A: the review tree (OI-441)
- **A1:** the scanner found the two E-310 files in the old tree, plus 33 more (35 in all). The extras are:
  - verdicts from E-250, E-256 and E-311;
  - the E-332 to E-336 hold reviews;
  - an E-311 adjudication file;
  - 16 experiment verdict printouts.

  None pairs question IDs with answers, which the old content rule already caught. **OI-441's scope is corrected from 2 files to 35.**
- **Change [CL]:** nightly.py review_tree now leaves out files under evidence folders named for verdicts, adjudications or keys, and JSON files with a top-level verdicts or keys object.
- **A2:** a planted decoy written with item IDs, which the old rule could not see, is in the old tree and absent from the new one. PASS.
- **A3:** the new tool drops exactly the 35 verdict or key files plus the decoy and nothing else. PASS.
- Scan of the new tree: 0. Every reviewer tree since uses the new tool and scans clean.
- **Trade-off:** reviewers no longer see the 16 experiment verdict printouts. Those results are still in the catalog rows.

## Part B: fix-target pinning (OI-440)
- **Change [CL]:** answer.py pins the item an answer names as its fix next to its evidence. The stale rule and carry-forward already treat every pinned item alike.
- **Backfill:** backfill_fix_pins.py pins the current fix of every existing answer: 2,180 on the scratch copy, 2,160 on the real ledger. It changes the hashes only; answer text and reviews are untouched.
- **Results on two scratch copies (old tools; new tools with backfill):**

| Test | Rule | Result |
|---|---|---|
| B1 | A status edit to OI-295 flags its 136 fix-only answers with the new tools; the old tools flag only Q-2375, which cites it as evidence | PASS |
| B2 | An edit to OI-01, which nothing names, flags nothing | PASS |
| B3 | Carry-forward to a test release carries 0 of the 136 (the old tools carried all 136) | PASS |
| B4 as run | The backfill alone changes nothing | **FAIL, confounded:** the new copy also had the edited answer.py, and Q-1690 cites answer.py as evidence |
| B4 clean (added after diagnosis, disclosed) | Old tools plus backfill only | PASS |
| B4 on the real ledger | Check identical before and after the 2,160 pins | PASS |

- **Side effect:** Q-1690 went stale for real, because the file it cites changed. That is the rule working.

## Part C: re-answers
| Group | Size | Answer changed | Fix changed | Stood |
|---|---|---|---|---|
| Name OI-263 as their fix | 14 | 3 (CQ-24, Q-1876, Q-2019 to Yes) | 7 | 4 (3 with corrected bases) |
| Seed-341 sample of 30 from 124 | 30 | 1 (Q-1227 to Yes) | 1 (Q-1599 to OI-262) | 28 (2 with updated bases) |
| Reopen queue | 6 (Q-0117 counted above) | 2 (Q-2946 N/A to No, Q-1631 Yes to No) | 3 (Q-0090, Q-2812, Q-1990) | 0 |
| Q-1690 (stale by Part B) | 1 | 1 (Yes to No, fix OI-384) | | |

- **New open items:**
  - OI-442: sweep for units and operating conditions.
  - OI-443: give claims a withdrawn status.
- **Ledger PASS:** Yes 857, No 2,171, N/A 127 (was 855, 2,172, 128).

## Blind review
- **Rounds:** P252 and P253 (23 first looks), P254 (4), P255 (3).
- **Sent back:** Q-1061, Q-0117, Q-1690 (twice) and Q-0515. All were raised by the Opus reviewer, and I agreed with each:
  - Q-1061's Yes contradicted Q-0359 in the same sweep.
  - Q-0117 claimed "other models state boundary conditions" without support.
  - Q-1690 first missed the site-folder exception, then repeated a stale claim from OI-318's own row.
  - Q-0515 missed E-178's earlier transient work.
- **OI-318's row was stale.** E-248 had already hashed all 379 placeholders. The row is corrected, and the two answers citing it are re-recorded.
- **Reopen queue:**
  - New from second looks: Q-2660 and Q-1117.
  - Still waiting: Q-2946's siblings under OI-445.

## Not claimed
E-341 closes two named holes. It does not show the ledger has no others. Each fix has one look (maturity 1).

## Open
- OI-444: 94 unsampled drift candidates.
- OI-445: 67 "no test run" N/A answers, some out of context.
- OI-442 and OI-443.
- The reopen queue.
