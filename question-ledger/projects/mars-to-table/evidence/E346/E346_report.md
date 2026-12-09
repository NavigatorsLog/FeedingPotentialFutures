---
title: "E-346: the 67 'no test has been run' N/A answers (OI-445)"
date: 2026-12-09
author: Christopher Blake Head, Navigator's Log R&D (drafted by Claude [CL])
status: AI safety gate not yet passed; human review required (DR-25)
---

# E-346: the 67 "no test has been run" N/A answers (OI-445)

AI safety gate not yet passed; human review required (DR-25).

## Plain-language summary
67 answers said N/A because no physical test has run. A fixed rule, written and hashed before reading them closely, sorted each one: does the question need a run to exist (N/A stands), or does it ask about a rule or plan that should exist now (judge it now)? 52 stand as N/A. 15 were re-answered: 13 to No (the rule or check is not written yet, each with its open item) and 2 to Yes as a written rule (aborted runs are reported; repeats must be fresh specimens).

## Instrument and rule
prereg_E346.md (hash in FROZEN_HASHES_E346.txt), frozen before the item-by-item read. Reading used [CL]: practice now = could be Yes today from paperwork alone; run-conditional = asks about a built article, a run, its data or its result. Unclear items take the answer route of a named sibling.

## Controls
- Q-1117 classified practice now: PASS (independent).
- Q-2898 classified run-conditional: PASS (independent).
- Q-2946 classified practice now: PASS, but NOT independent: it is the sibling that decided Q-2942 to Q-2949. Disclosed.

## Result
| Class | n |
|---|---|
| Run-conditional, N/A stands | 52 |
| Practice now, re-answered | 15 (13 No, 2 Yes at E2) |

Re-answered: Q-2990 (No, OI-268), Q-2996 (No, OI-370), Q-2997 (Yes), Q-3001 (No, OI-379), Q-3006 (Yes), Q-3011 (No, OI-268), Q-2771 (No, OI-349), Q-2870 (No, OI-370), Q-2942 (No, ~~OI-379~~ OI-274 after P261), Q-2943 to Q-2945 and Q-2947 to Q-2949 (No, OI-274).

## Seven unclear calls (decided by sibling) [CL]
Q-2990 (sibling Q-2989), Q-2768 to Q-2770 (Q-2767, N/A stands), Q-2771 (Q-2826), Q-2870 (Q-2982), Q-2942 to Q-2949 (Q-2946).

## Inconsistency noticed, not fixed here
Q-2767 says "there is no validation evidence yet", while Q-2766 and Q-2826 say some models are compared with analog data (E-007, E-011, E-037). Q-2768 to Q-2770 follow Q-2767 by the rule. Logged for OI-445 follow-up rather than changed outside the preregistered rule. Also Q-1753 answers a run-conditional question No (OI-316); out of scope (it was not an N/A).

## Blind review
- **P261** (15 first looks, 5 second looks, 2 planted decoys per reviewer, all 4 caught): 17 items agreed by both, 1 split, 2 disagreed by both. Accepted.
  - Q-2942 (split): the opus reviewer was right; my basis said the impact list was in OI-379, which holds none. Fix moved to OI-274, as its siblings.
  - Q-0615 (second look, both): fix OI-267 (common-cause review) did not fit; moved to OI-376 (formal FMEA with a single-point-failure list).
  - Q-0942 (second look, both): fix OI-291 (model credibility files) did not fit; moved to OI-346 (backup tool per critical workflow).
- **P262** (3 first looks, 5 second looks, decoys caught by both): the three P261 corrections were agreed by both reviewers. Both reviewers disagreed with three older answers drawn as second looks:
  - Q-1212 ~~Yes~~ No: a few vehicle fit screens do not show the project is prepared for outside specifications to change; fix OI-278 (interface control sheets).
  - Q-1163 ~~Yes~~ No: losses are counted (E-136) but none is marked avoidable, and E-046 did not support the milling claim; fix OI-263.
  - Q-0396: fix moved from OI-274 to OI-379.
  Two of these were overclaiming Yes answers from early releases, found by the random second looks: the sampling is doing its job.
- **P263** (3 first looks, 5 second looks, decoys caught by both): the three P262 re-answers were agreed by both reviewers. Two more older answers were questioned on second look and are left **open in the reopen queue** for the next cycle rather than fixed without review:
  - Q-0953 (both): its accepted reason ("every model runs on one laptop in minutes") cites no record; OI-429 is the likely fix.
  - Q-1022 (split, opus): D-611 does write fire and oxygen material criteria, so "no written criteria set" is too strong; OI-351 or OI-393 may fit better than OI-289.

## Where things stand
- Ledger check PASS: Yes 857, No 2,187, N/A 111. Decoys 27 of 27 caught.
- Reopen queue: 3 open (Q-1076, carried from P260 before E-346; Q-0953 and Q-1022 from P263).
- OI-445: the 67 are sorted; 52 N/A stand by the frozen rule. Stays open only for the Q-2767 / Q-2766 inconsistency noted above.

## Maturity
The rule is one look (this experiment) plus two blind reviewers per change. The sorting of the 52 that stood was not itself sent to review, only the 15 that changed; a reviewer could still find a standing N/A that should be judged now.
