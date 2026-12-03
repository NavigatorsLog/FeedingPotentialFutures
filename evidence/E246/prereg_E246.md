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
