---
title: "E-350: decision-number sweep, outreach decision, habitat module source, and Q-2280"
date: 2026-12-09
author: Christopher Blake Head, Navigator's Log R&D (drafted by Claude [CL])
status: AI safety gate not yet passed; human review required (DR-25)
---

# E-350: decision-number sweep and record fixes

AI safety gate not yet passed; human review required (DR-25).

## Plain-language summary
- **One decision number pointed at two decisions.** Christopher's 2026-12-03 choice to start the crops with a robotic precursor before the crew arrives was written as DR-93 but never entered in the decision log. Two days later DR-93 was used for a different decision (the oxygen floors for leaks), which keeps the number. The pre-planting decision is now logged as **DR-107**, and the four ledger answers and the readiness page that used the old label are corrected, with the old label struck. One of the four was my own answer from E-349 earlier today.
- **A sweep found no other collision** among the decisions written as separate files, and every decision number the ledger cites exists in the log. The sweep covers only the 6 decisions written as separate files; decisions written only inside reports were not swept.
- **DR-108** records Christopher's choice to wait on outreach until the Solution Summary is finished and he says go.
- **The NASA and Italian Space Agency habitat module** (agreement signed 2026-12-08) is logged as source SRC-174, and **OI-447** says to check the habitat interface requirements on D-610 against it once its specifications are published. OI-278 itself was not edited, so the answers that cite it stay current.
- **Q-2280** (can a technical evaluator wrongly close a safety hold?) keeps its Yes, now with evidence: holds are closed by changing the drawing generator with no approval step, as HOLD 155 was today.

## Instrument (prereg_E350.md, sweep_E350.py, both hashed before running)
Every DR-*.md file and heading compared with the decision log by number and title (a match needs at least half the title words in common [CL]); every decision number cited in a ledger answer looked up in the log.

## Result
| Check | Result |
|---|---|
| Decision files found | 6 |
| Match the log | 5 |
| Collisions | 1: E258/DR-93.md (pre-planting, 2026-12-03) vs log DR-93 (oxygen floors, 2026-12-05); title overlap 0.2 |
| Numbers cited in the ledger but missing from the log | 0 |
| Control: E258/DR-93.md flagged | PASS |
| Control: a matching file not flagged | PASS |

## Changes
- Decision log: DR-107 added (the 2026-12-03 text, with a note on the old label); DR-93 not edited, because answers cite it.
- Ledger: CQ-20, Q-0873, Q-1994, Q-2527 re-recorded with ~~DR-93~~ DR-107 (CQ-20 also cited DR-93 as evidence, which pointed at the wrong decision); Q-2280 re-answered with evidence.
- Readiness item T6b: ~~DR-93~~ DR-107.

## Blind review
P268 (5 first looks, 5 second looks, both reviewers caught their decoys): all five re-answers agreed by both reviewers. One second look split (Q-1322, whether the simulation's initial conditions are justified; sonnet: stated in frozen inputs but not justified) and stays open in the reopen queue for the next cycle.

## Where things stand
- Reopen queue: 1 open (Q-1322).
- Holds: 164 numbered, 70 resolved, 94 open.

## Disclosure
The overlap threshold of one half is my choice [CL]. The sweep would miss a collision between two decisions written only in report text.
