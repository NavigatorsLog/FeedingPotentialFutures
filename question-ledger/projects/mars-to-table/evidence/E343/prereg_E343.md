# E-343 preregistration: correct a false claim about the commons panel converter

AI safety gate not yet passed; human review required (DR-25).

Written 2026-12-09 before any correction is made.

## The claim being corrected (mine, E-342 day)
"The commons panel converter is still rated 15.3 kW against a feeder carrying 17.6 kW (HOLD 155)." It appears in Q-0359's basis, the E-342 report, E-342's catalog row, OI-439's status and README line 7. Two blind reviewers agreed with Q-0359 without catching it.

## Instrument
- What D-205 prints: the Rev EN manifest for D-205.
- The panel converter table's source: E180/results_DR69.json, rows.

## Decision rule
- If D-205's panel converter row PNL-C1 shows 17.5 kW (E-177's commons feeder on the earlier plan) and no 15.3 kW appears on D-205, the claim is false. Then:
  - strike it everywhere it appears, without deleting it, and state the correct fact (the panel converter table carries the earlier plan's E-177 commons load and stays under HOLD 155 with the other converters for the bigger plan);
  - re-answer Q-0359 on its merits without the claim;
  - re-record every answer the edits make stale;
  - send all first looks to two blind reviewers with decoys.
- If D-205 does show 15.3 kW for the converter, the claim stands and nothing is edited.
- The E-340 report's "C1 15.3 kW" is E-150's own converter-load output, correctly attributed. It gets a clarifying note only.
