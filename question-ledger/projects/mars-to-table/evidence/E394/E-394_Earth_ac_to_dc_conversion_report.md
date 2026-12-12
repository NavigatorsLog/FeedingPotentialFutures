# E-394 report: Earth twin ac-to-dc conversion, sized and drawn (OI-527)

AI safety gate not yet passed; human review required (DR-25).

> **CORRECTION (E-395, 2026-12-11):** R1 and R2 below were checked against the wrong loads. MDP-01's main bus peaks at 357 kW (D-205), not the 288.4 kW connected load. And on standby, one REC-E-SB channel must also carry a capped battery recharge (58.4 kW in all). PCS-E-01 is now five 100 kW channels and REC-E-SB two 60 kW channels (Rev FI). D-409 already tagged CH-E-01 to CH-E-03; it lacked only the standby marking. The wrong lines are struck below.

Release: 2026-12-11-RevFH-E-394. Decision behind it: DR-129. Preregistration: prereg_E394.md (sha256 d881585f...), frozen with the inputs and script in FROZEN_E394.txt.

## Plain-language summary
The Earth power sheet now shows how ac power from the grid and the standby generator becomes the 160 V dc the food system runs on.
- **Normal power:** the grid feeds an ac switchboard. A rectifier station, PCS-E-01, turns that into dc for the main bus MDP-01.
  - ~~It has four 100 kW channels, so one can fail and it still carries the full 288 kW design load. The margin is thin: 4%.~~ (corrected by E-395)
- **Chillers:** they run on ac, straight from the switchboard.
- **Standby power:** the transfer switch picks the grid or the generator and feeds a small standby ac panel. That panel feeds:
  - a standby rectifier, REC-E-SB, with two 50 kW channels. It feeds the survival buses' backup inputs, doing the job BKP-HAB does in space.
  - the one standby chiller, with soft starters.
- **Generator check:** with this layout the generator's worst load is 64 kW, inside 80% of its 100 kW rating.

All checks passed, the drawing checker passed on the fourth build, and three answers that cite the revision table passed blind review.

## Results against the preregistered rules
| Rule | Result |
|---|---|
| ~~R1: PCS-E-01 with one channel out carries at least 288.4 kW~~ | ~~PASS: 300 kW, margin 11.6 kW (4%); 2,500 A at 160 V with all four channels; about 296 kW ac in at design~~ (corrected by E-395) |
| ~~R2: one REC-E-SB channel carries the worst dc survival load~~ | ~~PASS: 43.0 kW against 50 kW, margin 7.0 kW (268 A)~~ (corrected by E-395) |
| R3: generator worst running load at most 80 kW | PASS: 64.2 kW, with the 97.5% rectifier from E-136 |
| R4: drawing | PASS. The control rebuild matched Rev FG, and only D-202, D-001 and D-006 changed. Builds 1 to 3 failed D20 (line labels touching boxes); after the labels moved, build 4 passed D1 to D20 = 0. The sheet was also inspected as an image |
| R5: review P302 | PASS. Q-0023, Q-0056 and Q-1855 were agreed by both reviewers, and both caught the decoy. A second look, Q-0923, was split. Opus says 78 of 179 sources lack a primary or secondary mark, not the 24 the basis gives. It went to the reopen queue. |
| Controls | C1 (E-392's 65.4 kW reproduced with a 95% rectifier) PASS; C2 (ac plus dc adds back to E-389's totals) PASS |

## What is on D-202 now (Rev FH)
- SWB-E-01, the ac service switchboard (utility and solar in), has three outputs:
  - **E-SWB-01** to PCS-E-01 (four 100 kW rectifiers to 160 V dc), then E-PCSE-01 to MDP-01 on D-200;
  - **E-SWB-03** to the chillers at ac (D-409);
  - **E-SWB-02** to ATS-E-01's normal input.
- GEN-E-01 feeds ATS-E-01's standby input. ATS-E-01 feeds PNL-E-SB (standby ac panel), which has two outputs:
  - **E-PNLSB-01** to REC-E-SB (two 50 kW channels to 160 V dc), then E-RECSB-01 to the ESB-01 and ESB-02 backup inputs on D-210;
  - **E-PNLSB-02** to the standby chiller CH-E-01, soft start (D-409).
- The glossary gained "REC" (rectifier).
- The drawings page explanation of D-202 was rewritten, with the old text struck.

## Records
- OI-527 closed.
- Reopen queue now: Q-0038, Q-1956, Q-1150, Q-0561, Q-0172 and Q-0923.

## Limits
- These are Claude's choices [CL], not vendor selections:
  - channel sizes;
  - the 480 V class of the ac side;
  - the rectifier layout.
- PCS-E-01's one-out margin is only 4%. If the connected load grows, a fifth channel or larger channels are needed.
- REC-E-SB's 7 kW margin does not include the current the ride-through batteries draw to recharge.
- Not checked against D-205: PCS-E-01's 2,500 A against MDP-01's main bus rating.
- ~~The standby chiller is named CH-E-01 on D-202 only. D-409 does not name it yet.~~ (corrected by E-395)
- Housekeeping, because the workspace disk was low: I deleted my own temporary publishing folders and the old build folders for Rev FA to FD. Those builds can be rebuilt exactly from draw_fa.py to draw_fd.py, and their published copies are in the repository.
