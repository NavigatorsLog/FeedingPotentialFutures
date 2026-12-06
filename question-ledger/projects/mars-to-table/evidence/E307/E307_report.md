# E-307 report: the smallest set of physical tests that checks what the design leans on most

AI safety gate not yet passed; human review required (DR-25). Desk experiment by Claude [CL], 2026-12-06, from R-08 (R08-02, R08-03) and OI-288. Preregistration hashed before any output existed (prereg_E307.md db2ffe29).

**Verdict: PARTIAL.** The cover set and the bench-first rule held. The ranking did not hold up when the weights were varied, so only the cover set is carried forward.

## Plain-language summary

- **The smallest useful test plan has two stages, and the second needs only one room.**
  - Stage 1 runs in outside labs and rigs, with no Earth twin built: six tests.
  - Stage 2 needs one room at base pressure plus one ordinary-air room beside it as the comparison: three tests. You do not need all four Earth twin rooms to test the two headline claims.
- **The test that matters most is TP-20, crop yield at base pressure.** Its own procedure says the headline claim (crops grow half the calories) has a yield margin of only about 1.4%. If yield comes in 2% low, the claim fails.
- **What failed:** my ranking of all 35 procedures depends on the weights I picked. Changing one weight can swap 3 of the top 8. So the ranking is a rough guide only. The cover set does not depend on the weights.
- **Gaps the plan cannot close yet:**
  - The spine impact test (TP-09, for OH-06) cannot run until HOLD 60 closes.
  - Two occupancy holds are not tests at all: the habitat agreeing to take the crop oxygen surplus (OH-03), and the second connector (OH-04).

## Instrument and rules

e307_features.py coded each of the 35 procedures in test procedures v7 by fixed keyword rules. It recorded holds, headline claims, whether the procedure is blocked and its scale, and counted the ledger answers that cite it. e307_rank.py scored them with fixed weights and built a greedy cover of every occupancy hold and headline claim that any procedure names.

| Rule | Result |
|---|---|
| D decoy (a fake "repaint the galley door" procedure) scores lowest | PASS (0.0) |
| S sensitivity: frozen top 8 keeps at least 6 members when any one weight is halved or doubled | **FAIL** (worst run keeps 5) |
| Baseline (rank by ledger No citations alone) | Shares 4 of the top 8; reported, no pass mark |
| C cover set uses real procedures and leaves no coverable code out | PASS: 11 procedures cover all 13 codes (OH-01, OH-05, PC-02, PC-05, PC-10, PC-11, PC-13, PC-14, PC-16, PC-17, PC-19, REQ-003, REQ-038) |
| G every occupancy hold in the cover set can be tested without an Earth twin room | PASS: OH-01 by TP-01 and OH-05 by TP-03, both at bench scale in an outside lab |

## Coding check K (Claude read each result against the text after the run)

The frozen result stands. These disagreements are shown beside it, not folded in.

1. OH-02 (biomass flame spread) was missed by the keyword rule. The procedures' own index lists TP-01 as covering it, and TP-02's room fires include dry straw. The cover set does not change, because TP-01 is already in it.
2. OH-06 (spine impact) belongs to TP-09, which the rule did not link because its heading names D-611, not OH-06. TP-09 is blocked until HOLD 60 closes, so the gap stands.
3. OH-03 and OH-04 have no procedure because they are an interface agreement and a design item, not tests.
4. TP-22 (Moon dust lock) was coded "bench", but it needs a full-size dust lock mock-up: a rig, though not a room at base pressure.
5. TP-27 (generator) and TP-28 (chamber proof) were coded "room". They test the Earth twin itself, so they matter only once a chamber is built. TP-28 must pass before anyone works in the Stage 2 room.

## The staged plan

| Stage | Test | What it checks | Where |
|---|---|---|---|
| 1 | TP-01 | Materials fire behaviour at 56.5 kPa and 37% O2 (OH-01; OH-02 per index) | Outside lab |
| 1 | TP-03 | Flour dust limiting oxygen (OH-05) | Outside lab |
| 1 | TP-25 | Potato and lettuce toxin lab method (REQ-038) | Outside lab |
| 1 | TP-26 | Moon low-light crop survival (PC-02) | Ordinary-air growth benches |
| 1 | TP-24 | Tasting panel (PC-14, PC-17) | Kitchen and panel |
| 1 | TP-22 | Moon dust lock purge (PC-05) | Full-size mock-up rig |
| 2 | TP-28 | Chamber proof before use (PC-11) | The one base-pressure room |
| 2 | TP-20 | Crop yield at base pressure (PC-16, REQ-003): the 1.4% margin | Base-pressure room plus an ordinary-air room |
| 2 | TP-21 | Crop oxygen output (PC-19) | Same rooms |
| If built | TP-27, TP-23 | Generator on survival loads (PC-13); timed escape walk (PC-10) | Earth twin, or a mock-up for TP-23 |
| Not yet | TP-09 | Spine impact (OH-06) | Waits on HOLD 60 |

## What this does not settle

It ranks tests; it does not show that any test would pass. It names no cost (OI-294) and no stop-or-abandon criteria (OI-288 stays open for those). Running any physical test costs money and is Christopher's decision.

## Ledger

- Q-0350 (minimum viable configuration): still No. The basis now names DR-84 (smallest first delivery, rooms G1 and G2 with the commons) and E-307 (the staged minimum test set). Gate criteria are still not set (OI-288).
- Q-1196 (can the demonstrator test the key assumptions): still No. E-307 now names the testable scope: six tests without a twin, and three that need one base-pressure room with an ordinary-air comparison room. But the room exists only on paper (OI-269).

## Files

prereg_E307.md, e307_features.py, e307_rank.py, features_E307.json, results_E307.json, FROZEN_HASHES_E307.txt.
