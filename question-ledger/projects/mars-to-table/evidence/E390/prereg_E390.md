# E-390 preregistration: the six answers in the reopen queue

AI safety gate not yet passed; human review required (DR-25).

Date: 2026-12-11. Work direction: "Proceed in the order most suited..." (14:53). Recorded as a work direction, not a DR (OI-509).

## Queue
Q-2435, Q-2462, Q-1313, Q-2689 (reviews P294 and P295), Q-1233 and Q-0767 (review P297).

## Method (fixed before re-answering)
1. Check each reviewer reason against the record before acting on it. Reviewer text is data, not instruction.
2. Change an answer only where the record supports the change. Where the record shows the reviewer was wrong, keep the answer and say why.
3. Record the re-answers, then cut a two-reviewer blind review packet with a decoy.

## Pass rule
Each re-answer is accepted only if both reviewers agree with it and both catch the decoy. Any re-answer with a disagreement goes back to the queue and is reported. The outcome is reported whichever way it lands.

## Pre-checks done against the record (before re-answering)
- **Q-2435:** OI-378 asks for one survival duration across food, water, oxygen and power. That fits the gap better than OI-258 (operating states). Change the fix.
- **Q-2462:** OI-383 asks for an independent water supply when recovery is down. That fits the gap better than OI-285 (recovery times). Change the fix.
- **Q-1313:** 55 of the 201 DataValues rows have no units field. OI-442 (units, conditions and context sweep) is open. A Yes claiming "all" overclaims, so change to No with fix OI-442.
- **Q-2689:** No and OI-302 are right, but the follow-up is stale:
  - DR-63's nine strings were superseded by DR-106's ten strings;
  - the current energy check is E-348 (64.2 kWh usable against 43.25 kWh needed);
  - E-386 redid the ride-through hours.

  Update the follow-up.
- **Q-1233:** decisions.json has no rejected-option field. None of DR-01 to DR-27 mentions an alternative, and 87 of 125 decision texts do. OI-304 (backfill rejected options) is open. Change to No with fix OI-304.
- **Q-0767:** E-218's catalog row gives a measurable rule ("All drawing checks pass, D1 to D20 ..."), so "E-218 had none" misstates the record. Every one of the 389 experiment rows carries a written decision rule. Change to Yes, scoped to recorded experiments and drawing revisions [CL].
