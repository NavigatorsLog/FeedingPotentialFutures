# E-377 and E-378: reopen queue cleared, escape-set margins on the current route, OI-517 closed (Rev FB)

AI safety gate not yet passed; human review required (DR-25). Claude's choices are marked [CL].

## Plain-language summary
- **The reopen queue is cleared (E-377).** I checked each of the six answers reviewers had flagged against the record before changing it:
  - **three named the wrong fix:** Q-2105 now names OI-388, Q-1185 names OI-249 and Q-3060 names OI-380;
  - **two claimed too much and are now No:**
    - Q-1551: no study has looked at deferring or removing nonessential capabilities, so OI-518 is opened for one;
    - Q-2786: only about a quarter of catalog values name the experiment that made them, so OI-324 is the fix;
  - **one had a stale date:** Q-0056.
- **Escape sets measured against the current route (E-378).** The escape respirators and air sets are now measured against the current room's longest escape route, 23.7 min instead of 24.0. Every margin rises slightly:
  - EAN36 sets: 2.27 and 1.94 times the route;
  - filtering respirator: 3.80 times.
  - No rule changed. D-610 and D-700 are redrawn, and OI-517 is closed.
- **The blind reviews:**
  - packets P291 and P292 covered 30 re-recorded answers;
  - P293 re-checked three answers both reviewers had disagreed with: Q-2108 and Q-2467 now name OI-292, and Q-2786 names OI-324;
  - all three packets were accepted and the ledger passes.
- **Two older answers are flagged for the next round:**
  - **Q-3187 matters.** It says a fault shared by both essential power buses is ruled out, but both buses take their power from the same two sources (MDP-01 and the habitat backup), so "ruled out" claims too much.
  - **Q-2321** names the wrong fix for how the reserve food is stored.

## What was frozen (E-378)
- prereg_E378.md, frozen as 6490a939 before any run.
- **E-073** has one counted change: the route goes from 24.0 to 23.7 min, and the new hash is f4df5562. **E-071** is unchanged, in E-376's current-room sandbox.
- **Controls:** both outputs were reproduced exactly with 24.0 min.

## Results (E-378)
- **Rules:** no rule changed outcome.
- **Margins:**
  - EAN36 60 min: 2.24 to 2.27 (case A), 1.91 to 1.94 (case B);
  - filtering respirator: 3.75 to 3.80;
  - the 40% O2 45 min set stays below 1.5 in case B (1.45).
- **Rev FB against Rev FA, differing sheets:** D-001, D-006, D-610 and D-700, inside the frozen list. The control rebuild is identical and the checker passes.
- **Predictions:** 2 of 2 held.
