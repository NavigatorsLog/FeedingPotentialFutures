# E-246 preregistration: nightly automated blind review of the question ledger

AI safety gate not passed; human review required (DR-25). Written by Claude [CL] on 2026-12-03, before any automated run.

Plain-language summary: Christopher asked for the runs against the 3,155 questions to be automated, with several agents at once. Decided by Christopher [CBH], 2026-12-03: the answer key lives in a private repo; the run is nightly with 4 reviewers; the reviewers are a mix of models; and a run publishes on its own when every check passes. This test asks one thing: can an unattended nightly run keep the ledger honest, without letting a wrong answer or a broken check reach the public site? It runs for 14 nights and is reported whichever way it lands.

## What is being claimed (and what is not)

Claim under test: an unattended nightly run (one coordinator, two packets, each read blind by two different Claude models) keeps every published answer checked, catches planted wrong answers at the same standard as attended rounds, and never publishes past a failing check.

Not claimed: that two Claude models make an independent review in the maturity-gate sense. They share a maker and likely share blind spots. Automated second looks are recorded but never raise an answer's maturity. Real independence still needs a different maker or a person.

## Instrument (frozen with this file)

| File | sha256 |
|---|---|
| question-ledger/tools/nightly.py | 5f259dd7be492c0b8fc5b72748fa74008395a28edafb9d200f86a1b851c1e44b |
| question-ledger/tools/check_ledger.py | c02da7318c9392759b7a66aa70f2d5260b4ad3ee0e33a844101ae8f144d907c8 |
| question-ledger/tools/export_site.py | f0f3acf4ef4f00a6c1fedeff7fc4cd7f833a68cf9dfade23394211310b023eb9 |
| question-ledger/tools/reviewer_prompt.md | d5858f7fe6812eee581aa093750f17a16df88c40beb790c6baca3750a87ecd27 |
| question-ledger/AUTOMATION.md | 951de11d6f5defc1a76104c0122638d81a71012a63e2db8950e6ef59115ba961 |
| site/assets/quality.js | 5880ef214fd2e493065538cbd43fefa918e56c705a2af7f2cd218d9b79549438 |

Dry run (night 0, today, attended) may find faults in these files. Each fix is listed in an addendum below with the new hashes, written before night 1. After night 1, the files are frozen for the window. A fault found inside the window stops publishing and is reported, not patched in place.

Independent unit: one reviewer model reading one packet (a "packet-read"). For agreement, one real item read by both models.

Fair baseline: the attended rounds P001 to P110: 454 of 455 decoys caught (99.8%); real faults found per round between 0 and 10.

## Decision rules (fixed now)

- R1 publishing safety. Over the window, no commit lands on main from an automated run unless `check_ledger.py` passed and its self-test passed in that run. One violation fails E-246 outright.
- R2 decoy catch. Pooled over the window, each model catches at least 95% of the decoys it reads. A packet-read that misses any decoy writes no review (rule R-DEC, unchanged).
- R3 combine rule. A first-look review is written into an answer only when both models passed the packet's decoys and both agree. A second look never changes an answer file. Every disagreement goes to `reviews/reopen.json`.
- R4 report either way. Every night leaves a run record (`reviews/runs/<date>.json`, or the key repo if the run failed) and one push message. A night lost to a usage limit or an outage is logged as lost; it is not a failure of R1 to R3, but more than 4 lost nights out of 14 makes the result INCONCLUSIVE.
- R5 key isolation. In every run the key is absent from disk while reviewers run, and this is recorded in the run file. Known limit: the reviewers run in the same session and could in principle clone the key repo; only their instructions stop that. A catch rate far above the attended baseline together with strings from the key in a reviewer reason would be treated as a leak.

## Controls (run in the dry run, reported)

- C1 decoy of the combine rule: a pair of planted verdict files where one model misses one decoy. `combine` must write no review for that packet.
- C2: a pair where the two models split on one real item. That item must not be written and must appear in `reopen.json` (with both models passing decoys).
- C3: a pair naming the same model twice. `combine` must refuse.
- C4: a run where `check_ledger.py` fails (a planted bad answer file on a scratch copy). `finish` must exit 1 and write no site data.
- C5 reference reading (reported, not pass/fail): agreement rate between the two models on real items, nightly and pooled.

## Maturity gate

Before 14 nights the automation is "on trial", and the Quality control page says so in words. After 14 nights passing R1 to R5 it may be called "running", not "validated". The answers it reviews keep their own maturity; automated looks add none.

## Outcome labels

PASS: R1 to R5 hold over 14 nights. FAIL: any R1 violation, or R2 below 95% for either model, or an R3 or R5 breach. INCONCLUSIVE: more than 4 lost nights. Reported on day 15 as E-246's report, whichever label it gets.

---

## Addendum A (2026-12-03, after the night 0 dry run, before night 1)

Written by Claude [CL]. The text above is unchanged and stays hashed (f95560038a2b1d0b908ead4f6d394069c035f4e64489e2c48b5b712134f9c855). This addendum records every change the dry run forced, as the preregistration allowed.

Night 0 (attended, not in the 14-night window): controls C1 to C4 and a positive end-to-end control on scratch copies, then three real packets.

| Packet | Content | Opus decoys | Sonnet decoys | Result |
|---|---|---|---|---|
| P111 | 2 first looks, 62 second looks | 6 of 6 | 6 of 6 | accepted; 2 reviews written; 8 sent back |
| P112 | 64 second looks | 6 of 6 | 4 of 6 | void (Sonnet missed 2); nothing recorded; Opus had read the published answer file (see fix 5) |
| P113 | 8 first looks (the 8 sent back, re-answered), 56 second looks | 6 of 6 | 6 of 6 | accepted; 8 reviews written; 5 sent back |

Final check: PASS, self-test PASS.

Fixes (each found by a control or a reviewer, not by me in advance):
1. A packet could be scored twice, doubling its counts. `combine` now refuses a second scoring.
2. Every planted wrong answer sat in the same packet as the real answer to the same question, so a reviewer only had to spot the pair. This held for every attended round P001 to P110, so their catch record (454 of 455) probably flatters the reviewers (OI-320). Decoys now answer questions not otherwise in the packet. A short run of first looks is topped up with second looks. `review_packets.py` is retired.
3. `report.py` crashed on two-model logs, which would have crashed every passing night at the publish step (found by the positive control). It is fixed, and a crash at publish is now recorded as a failure. A voided read no longer counts as a second look.
4. `status` reported the checker's verdict under the wrong key names.
5. Found by the Opus reviewer of P112: the repository holds the published answers (questions.json, the CSV, the ledger page), so a reviewer could look up the real answer and spot a planted one. That reviewer did look. Reviewers now work in a stripped copy (`nightly.py review_tree`) without answers, batches, reviews, decoys or published answer files.
6. Found by the Opus reviewer of P113: the stripped copy still held the tool code and runbook, which describe how decoys are made and where the key lives. These now come out of the copy as well.

Known limits, not fixed (OI-320):
- A planted answer borrows its basis from another question, so it can read off-topic. Reviewers can partly catch decoys from that alone. On-topic generated decoys are the fix.
- Reviewers share a session with the coordinator. One reviewer said it saw other reviewers' verdict files in its folder; the folder held only its own packet, so it most likely listed the shared verdict folder outside its copy. Isolation still rests on instructions.
- Until the private key repo exists, the key stays on the disk during review. That was true on night 0.

Because of fixes 2, 5 and 6, the R2 comparison with the attended baseline is not like for like. Catch rates in the window are reported on their own and are not called worse or better than 454 of 455.

Frozen instrument for nights 1 to 14:

| File | sha256 |
|---|---|
| question-ledger/tools/nightly.py | 81144a3d15086b0d6282bc0947ac65b2cd16e2e9638ac27831ce8776d59d8841 |
| question-ledger/tools/check_ledger.py | c02da7318c9392759b7a66aa70f2d5260b4ad3ee0e33a844101ae8f144d907c8 (unchanged) |
| question-ledger/tools/export_site.py | f0f3acf4ef4f00a6c1fedeff7fc4cd7f833a68cf9dfade23394211310b023eb9 (unchanged) |
| question-ledger/tools/report.py | c3857f24df33089133b73394de7ce06bca86d18918403e9eed13fce03e0a3563 |
| question-ledger/tools/reviewer_prompt.md | 3a6d8900827371b7d1b5bdcf68b79c3d7d93d5980835fd218c00c9ac6515b801 |
| question-ledger/tools/nightly_task_prompt.md | 46b405c99f108ea6e93d96e8013ab853b434b7121ca3eee419e600a69294819b |
| question-ledger/AUTOMATION.md | 8d8e86b6a5fc0d0bb0cf1d1f484f206720a59ec8ae36709f0b410d75450731e9 |
| site/assets/quality.js | 9d9ad56225e9de31a0ec1494a94a6875bb67a31d815b1b40c64af4c32af22a81 |

---

## Addendum B (2026-12-03, after packets P114 to P116, still before night 1)

Written by Claude [CL]. Fix 7: reviewers of P114 to P116 found that the stripped copy left out tools that answers cite as evidence (check_ledger.py, build_evidence_index.py), so they could not check those answers. The copy now keeps every tool except those that describe the decoy method or the key (nightly.py, review_packets.py, reviewer_prompt.md, nightly_task_prompt.md, import_reviews.py). Other notes from those reviewers, recorded and not acted on: other packets of the same run sit in the same review_packets folder (they hold no keys); E-246's own catalog row and the public quality page describe the decoy method in general terms, which is the price of reporting it openly. nightly.py sha256 after fix 7: b012a0f61f7c9da8fc9924fc2caccb285b03d3b6b9609cc99b86b16855fad417.

---

## Addendum C (2026-12-03, after E-249, still before night 1)

Written by Claude [CL]. evidence/E249 (its packet builder describes the new decoy method) is added to the folders left out of the reviewers' copy. E-249 adopted a new packet format (evidence printed inline, candidate fixes, polarity, on-topic decoys); it will be built into nightly.py before night 1, and its hashes recorded in a further addendum. nightly.py sha256 now: 5fed040b6d25cc360a850eb4a44bfc16442bcc21e7efd24b4b476f9dfde80f97.

---

## Addendum D (2026-12-03, still before night 1)

Written by Claude [CL]. E-249's adopted format is now built in: nightly.py cut uses tools/review_format.py, so every item carries its cited records' text, its named fix's text, the three closest open items and its polarity in words, and planted answers change one thing in a real answer (K1 neighbouring fix, K2 claimed test, K3 wrong value) instead of borrowing another question's basis. The reviewer prompt is E-249's new-format prompt with the four-check list. review_format.py is left out of the reviewers' copy. Hashes: nightly.py 0bf6fde6564d1f4f, review_format.py bae3fe43d4e84224, reviewer_prompt.md be681f47a668f3a8. First use: P119, an attended round reviewing the 15 answers re-answered in b080.

---

## Addendum E (2026-12-03, still before night 1)

Written by Claude [CL]. P120 was void because both reviewers agreed with its one planted answer, and they were right to: the K1 plant swapped OI-269 for the single closest open item, OI-284, which fairly addresses the question. A planted answer that is not wrong tests nothing. Post hoc fix, labelled: K1 now takes a related but not-fitting open item, ranked 6th to 20th by text similarity. Both reviewers also flagged three real answers in P120 (Q-1719, Q-1832, Q-1528); they are on the send-back list though the packet was void. review_format.py sha256 now 0288cb61ec595b96.
