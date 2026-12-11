# E-371: combined water and harvest run on the bigger crop plan (HOLD 154): the galley must be re-sized first; HOLD 154 stays open

AI safety gate not yet passed; human review required (DR-25). Claude's choices are marked [CL].

## Plain-language summary
- **The water design holds on the bigger plan with the re-sized harvest fed in.**
  - The water leaving in food rises 2.5%, from 13.0 to 13.3 kg/d.
  - The reserve tank stays 0.70 m³, about 7.1 days.
  - The drains and treatment checks come out as before.
- **The galley stress test moves a drawn size.** Raising the galley's water use by half changes no design rule. But it steps the reserve tank from 0.70 to 0.80 m³, and its fill and alarm levels move with it. The rule frozen this morning says the galley (HOLD 157) must then be re-sized before the water sheets are redrawn. So HOLD 154 stays open, and no sheets are redrawn.
- **I found an error in yesterday's E-367 report.** One check under a condensate option the design does not use (option B: can the make-up line feed room G3 at its design flow?) moved from fail to pass on the bigger plan. It was already in E-367's run, and E-367's report said no design rule had changed. My comparison there looked only at the top-level rules. The E-367 record is corrected by strike-through.
- Under the frozen rule, that favourable change also has to come to you.

## What was frozen
- prereg_E371.md, frozen as 2729d264 before any run. It is governed by rule_for_combined_run.md (878557620abb236a, DR-116).
- The scripts are unchanged; hashes were checked in the run.
- **Control leg:** all five result files were reproduced exactly from the original inputs.
- **Harvest inputs, from E-369:**
  - room output from E-141's lumps;
  - harvest intervals and blocks for E-186;
  - food water = 13.0 x 10.135 / 9.888 kg/d [CL], the same weighting E-185 uses to split it between rooms.

## Results
- **Calibration controls** (E-185 C1, E-186 C1, E-187 C1) pass on the control leg.
  - My comparison script also grouped three aggregate flags with them. Those read false on the control leg exactly as in the published originals, because they include checks that failed as frozen and were settled afterwards. The preregistration lists only the three C1 checks, so I judge by it, and say so here.
- **Design rules:** 70 compared. 69 are unchanged. One flipped: E-185 option B, K2 for G3, from fail to pass. Option B is not the design.
- **Galley stress (x1.5):** no design rule changes. 134 drawn sizes were compared and some changed:
  - reserve tank 0.70 to 0.80 m³ (A and C options 0.69 to 0.75 m³ gross);
  - the tank's level volumes;
  - option B's large tank, slightly.

| | Earlier plan | E-367 | This run | Galley x1.5 |
|---|---|---|---|---|
| Food water (kg/d) | 13.0 | 13.0 | 13.3 | 13.3 |
| Reserve tank (m³) | 0.70 | 0.70 | 0.70 | 0.80 |
| Reserve autonomy, 700 L (d) | 7.48 | 7.14 | 7.11 | 7.42 |

**Predictions:**
1. Held (+2.5%).
2. Held.
3. Wrong: one option-level rule flipped.
4. Half: no rule changed, but the reserve tank, not the sump, moved.

## What follows
- **The galley (HOLD 157) is re-sized first**, by the frozen rule. That means re-running E-144, E-148 and E-215 on the bigger plan's menu, then re-running this water run with the galley's own figures.
- **The option B flip needs your call:** accept it as a favourable change, as you did for the harvest in DR-117, or keep the hold open on it.
