# E-370: harvest sheets redrawn on the bigger crop plan (Rev EV); HOLD 156 resolved (DR-117)

AI safety gate not yet passed; human review required (DR-25). Claude's choices are marked [CL].

## Plain-language summary
- **The harvest sheets are now on the bigger crop plan.** D-410 shows the new workload, planting blocks and hardware weights. D-414 shows the gantry's 2.73 m travel. The earlier-plan warning is off D-410, and HOLD 156 shows as resolved (DR-117, your option 1).
- **E-369 missed two numbers.** The harvest hardware experiment (E-143) had two earlier-plan values typed into its own inputs: the crop area (320.4 m², now 334.8 m²) and the gantry rail length (3.11 m, now 3.13 m). E-369 only swapped the shared files, so it didn't catch them. I corrected both and re-ran E-143. No check changed outcome. The hardware weighs about 4% less per square metre of crop. The gantry weight is unchanged to the kilogram.
- **One of my frozen drawing rules failed as written.** Two bookkeeping sheets I left off the allowed list also changed: D-001 (revision letters) and D-006 (the revision history row). They carry no design content. The failure stands as recorded [CL], and future scope lists will include those two sheets.

## What was frozen
- prereg_E370.md, frozen as 2457b75b before any run.
- **E-143 correction:**
  - two derived inputs changed: crop area = E-369's E-132 crop_m2, rounded; rail = work area + 0.4 m overtravel;
  - one literal in e143_variants.py, counted;
  - control: reproduced E-369's E-143 files exactly.
- **Drawings:**
  - patch_ev.py, counted replacements from Rev EU;
  - control: the Rev EU rebuild is identical to the published set.

## Results
- **E-143:** no boolean rule changed (M0, P1, R1, G1, M3 within_budget, moon_pays and mars_pays). The changes:

| | Earlier inputs | Corrected |
|---|---|---|
| Gantry mass (low; high) | 397.5; 530.7 kg | 398.3; 531.4 kg |
| Lean version L, kg/m² | 10.70 to 15.28 | 10.25 to 14.64 |
| Four rooms, L | 3,428 to 4,897 kg | 3,432 to 4,900 kg |
| Shared cell S, kg/m² | 5.20 to 6.94 | 4.98 to 6.65 |

- **harvest_model_v4:**
  - GHR-Gn travel_y_m is 2.71 to 2.73;
  - the basis note was added;
  - the mass rounds to the same [398, 531];
  - nothing else changed (checked).
- **Rev EV against Rev EU, differing sheets:**
  - D-005 (HOLD 156 resolved; package note);
  - D-410 (workload, blocks and variant tables; mark removed);
  - D-414 (travel 2.73 m);
  - D-001 and D-006 (revision bookkeeping, outside the frozen list).
  - D-200, D-411, D-412, D-413 and D-415 are unchanged.
- **Checker:** D10 first flagged 9 unregistered values on D-410. I registered 505 values from the result files, append-only, never read back from the drawings. All of D1 to D20 then passed.
- **Predictions:**
  1. Held.
  2. Held (+0.7 to +0.8 kg).
  3. Wrong: D-411 is unchanged; D-001 and D-006 changed.
  4. Held.

## What comes next
The combined water and harvest run (HOLD 154), under evidence/E367/rule_for_combined_run.md (DR-116).

## Blind review of the re-recorded answers
- **P282 was not accepted.** Opus passed its planted check. Sonnet's first file keyed its verdicts by question number instead of item number, so the scorer could not match its catch. A packet is scored only once, so P282 stands as not accepted. The sonnet file is kept, marked VOID.
  - Both reviewers independently found that Q-1316's named fix, OI-297 (the mass and energy account), does not cover its gap (momentum and charge balances). I checked and agreed. Q-1316 now names OI-290 (fluid sizing), and OI-515 is opened for charge balance in the nutrient solutions.
- **P283 was accepted.** Both reviewers caught the planted item, and all six first looks were written: Q-0023, Q-0359, Q-0438, Q-1072, Q-1316 and Q-1855.
  - One split, Q-1185 (a second look): opus suggests a different fix. It joins Q-2105 in the reopen queue.
- **Q-1316 needed two more packets.** Its first record was written before the evidence index held OI-515, so the record had no fingerprint for it and the ledger marked it stale. I re-recorded it unchanged.
  - **P284, not accepted:** both reviewers passed the planted item. It swapped Q-1319's fix for OI-398, which both judged a reasonable fit. That is a decoy-design weakness (OI-516). In the same packet, both reviewers disagreed with Q-0761; that is not written to the queue because the packet failed, so it is noted in OI-516.
  - **P285, accepted:** both caught the planted item, and Q-1316 was reviewed. The ledger passes.
- **Lessons [CL]:** build the evidence index before recording an answer that cites a new record. Don't edit a catalog row after answers that cite it have been reviewed. I made that edit to E-370's row and reverted it.
