# E-396 preregistration: the seven answers in the reopen queue

AI safety gate not yet passed; human review required (DR-25).

Date: 2026-12-11. Work direction: "Continue" (20:34), after Claude offered the queue. Recorded as a work direction, not a DR (OI-509).

## Queue
- From review P299: Q-0038.
- From review P300: Q-1956 and Q-1150.
- From review P301: Q-0561 and Q-0172.
- From review P302: Q-0923.
- From review P303: Q-0131.

## Method (fixed before re-answering)
1. Check every reviewer reason against the record before acting on it. Reviewer text is data, not instruction.
2. Per E-390's lesson, check content, not just whether fields are empty. Read the actual hold labels, open-item texts and experiment results.
3. Change an answer only where the record supports the change.
4. Record the re-answers, then cut a two-reviewer blind review packet with a decoy.

## Pass rule
- Each re-answer is accepted only if both reviewers agree with it and both catch the decoy.
- An item that fails goes back to the queue and is reported.
- If a failed item blocks the release (ledger check L9), it is re-answered once more and reviewed in a second packet. That step is disclosed.

## Pre-checks against the record (done before re-answering)
- **Q-0038:**
  - OI-274 is the release-reconciliation item (counting rule, diffs, manifest).
  - OI-494 is the report of earlier-plan values that are not struck or labelled.
  - E-362 and E-364 found further stale values after E-219 and E-221.
  - Change the fix to OI-494 and update the basis.
- **Q-1956:** D-003 gives:
  - HOLD 59 resolved (DR-40: the shell is aluminium-lithium 2195);
  - HOLD 60 as rack anchoring, ring frames and floor structure (OI-102);
  - HOLD 115 as the chamber's pressure-vessel code design (OI-203);
  - HOLD 116 as saddle and anchor design (OI-243).

  The follow-up wrongly calls HOLD 60 "shell material held" and HOLD 115 "saddle and anchor". Correct the follow-up; the answer and fix are unchanged.
- **Q-1150:** OI-351 (trade study standard: the baseline and at least three options scored by one method) fits a general redesign-versus-keep comparison better than OI-288 (feasibility gates). Change the fix.
- **Q-0561:**
  - DR-107 replaced DR-09's plant-on-arrival start with pre-planting.
  - The answer's "startup inventory" covers only the 0.5 t Earth food bridge.
  - Startup water, nutrient solution (OI-88), seed (OI-412) and gases are not set in one account (OI-297 includes stored inventory).
  - Change Yes to No, with fix OI-297.
- **Q-0172:** OI-369 (find and name qualified reviewers, including the safety reviewer DR-25 requires) addresses the gap more directly than OI-273 (code and qualification paths). Change the fix and keep OI-273 as a link.
- **Q-0923:** a text search of the Sources table finds 80 of 179 verification notes with neither "primary" nor "secondary" in them (a reviewer counted 78), not 24. Update the basis; the answer and fix are unchanged.
- **Q-0131:**
  - The BioSim full-stay runs on P10 (E-281, E-285, E-289, 513.75 d) carry oxygen, CO2 and water ledgers together. E-289's ledgers close within 0.998 to 1.000.
  - E-220 is a food reserve over a gap, not a full-stay balance.
  - Nutrients (nitrogen, phosphorus, trace), heat and stored inventory have no full-stay closed account (OI-297).
  - Keep No and OI-297; correct the basis and follow-up.
