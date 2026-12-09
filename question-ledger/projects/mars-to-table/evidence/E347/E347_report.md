---
title: "E-347: the three questioned answers in the reopen queue (Q-1076, Q-0953, Q-1022)"
date: 2026-12-09
author: Christopher Blake Head, Navigator's Log R&D (drafted by Claude [CL])
status: AI safety gate not yet passed; human review required (DR-25)
---

# E-347: the three questioned answers in the reopen queue

AI safety gate not yet passed; human review required (DR-25).

## Plain-language summary
Blind reviewers had questioned three older answers. The rule, fixed first, was that a reviewer's point changes an answer only if it can be found in the record. All eight points checked out, with the line quoted in claims_E347.json. One answer went from Yes to No, and two No answers got a truer reason and the right fix. Two new blind reviewers agreed with all three.

## Instrument and rule
prereg_E347.md (hash in FROZEN_HASHES_E347.txt). Each reviewer claim was looked up in the cited record and marked confirmed or not, with the line found. Fix: the open item whose text names the gap.

## Result
| Question | Was | Now | Fix |
|---|---|---|---|
| Q-1076 Are hazards evaluated at interfaces? | Yes | No: two catastrophic interface hazards evaluated (G001, G013), five Critical habitat-interface groups not assessed (G040, G076, G083, G144, G173) | OI-303 |
| Q-0953 Are compute needs documented? | No, accepted ("every model runs on one laptop in minutes") | No: that reason rests on no record | OI-429 |
| Q-1022 Are materials selected by documented criteria? | No ("no written criteria set"), OI-289 | No, partly: D-611 writes fire and oxygen criteria (NASA-STD-6001 Test 1 and Test 4), but no selection against a full scored set | OI-351 |

Claims checked: 8; confirmed: 8; not confirmed: 0. A run where every claim holds is what a good reviewer should produce, but it is also what a lenient checker would produce; the quotes in claims_E347.json are there so a reader can check the checker.

## Blind review
P264 (3 first looks, 5 second looks, decoys caught by both): all three re-answers agreed by both reviewers. One second look split (Q-2280, hold closure by an evaluator; sonnet) and is left open in the reopen queue for the next cycle.

## Where things stand
- Ledger check PASS: Yes 856, No 2,188, N/A 111. Decoys 27 of 27.
- Reopen queue: 1 open (Q-2280).
