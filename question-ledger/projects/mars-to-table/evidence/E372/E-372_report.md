# E-372: galley on the bigger crop plan's menu (HOLD 157), the water run repeated, and the drain-down checked; HOLDs 154 and 157 resolved (Rev EW)

AI safety gate not yet passed; human review required (DR-25). Claude's choices are marked [CL].

## Plain-language summary
- **The galley is unchanged by the bigger plan's menu.** I re-ran the galley's timing and totals on the real portions served, for both the earlier and the bigger plan, built the same way so the comparison is fair. On the bigger plan:
  - crew time stays 4.05 h a sol;
  - water stays 148.5 L a sol;
  - cooking energy goes 13.0 to 13.1 kWh a sol;
  - the peak burst stays 13.04 kW, under the 13.52 kW cap;
  - meals are still at most 7 minutes late.
  - No check changed. HOLD 157 is resolved.
- **The water run, repeated with the re-sized galley's figures, is unchanged** (the galley's water ratio is exactly 1.0):
  - the reserve tank stays 0.70 m³;
  - condensate is 2,461 kg a day.
  - With the option B flip you accepted (DR-118), HOLD 154 is resolved.
- **A gap I found and closed: the power-free drain-down.** HOLD 154 also covers the drain-down of the coolant loops (E-196), which no earlier run had re-checked on the bigger plan. Bigger coolant flows drain slightly faster: on Mars with the gas push, about 8 to 11 minutes. No check changed.
- **Drawings (Rev EW):** D-300, D-301, D-302, D-510 and D-511 now show bigger-plan values, and their earlier-plan warnings are gone. One value on D-300 stays on the earlier plan, labelled where it sits: straw and bran to the mushroom room, which waits on the residue loop (HOLD 158).

## What was frozen
- prereg_E372.md, frozen as 5a7e5018 before any run.
- **Amendment A1** (c4dca95b) was written before any portioned result was looked at. The control caught that I had named the wrong totals script (e144_run.py). The published file came from E-145's check_e145g.py. I switched scripts, and the void outputs are kept unread.
- **Amendment A2** (8a37e7a9) was written before E-196 ran on new inputs. It adds the drain-down, which the hold's own text names.
- **Controls:** each reproduced exactly:
  - the galley model;
  - the timing results;
  - the totals (apart from G8, a drawings-presence check that needs a drawings folder);
  - E-196.
  - E-371 had already reproduced the water controls.

## Results
| | Earlier menu, portioned | Bigger plan menu, portioned |
|---|---|---|
| Crew time per sol (most) | 4.06 h (5.13) | 4.05 h (5.13) |
| Water per sol | 148.5 L | 148.5 L |
| Cooking energy per sol | 13.0 kWh | 13.1 kWh |
| Peak burst, 13.52 kW cap | 13.04 kW | 13.04 kW |
| Latest meal | 7 min | 7 min |

- **Galley must-keep rules:** none changed (caps, R1, R2, burst margins, C3, checks G1 to G7).
- **Timing controls C1 and C2:** they fail on the control exactly as published since E-146 and E-148. The preregistration judges them on the control only, not as a pass condition. My comparison script also made them one; I followed the preregistration and say so here.
- **Drain-down (E-196) on E-366's flows:**
  - no rule or choice changed;
  - gravity-only drain on Mars 92 to 155 min (was 99 to 158);
  - gas push on Mars 7.7 to 11.6 min (was 8.2 to 11.8).
- **Rev EW against Rev EV, differing sheets:**
  - D-001 and D-006 (revision bookkeeping);
  - D-005 (HOLDs 154 and 157 resolved);
  - D-300, D-301, D-302, D-510 and D-511.
  - D-321 is unchanged: it does not print the drain times.
  - The control rebuild of Rev EV is identical. The checker passes D1 to D20, after 3,786 values were registered from result files.
- **Predictions:**
  1. Held (well under 5%).
  2. Held.
  3. Held (0.70 m³).

## Findings
- **The galley model never used the menu's solved portions,** on either plan. It used each dish's nominal recipe. On the earlier menu the portioned and nominal models differ by at most 0.01 h of crew time and 0.06 h of mill time a sol. D-510 to D-512 now rest on the portioned model.
- **The drawn D-321 sheet** (coolant loops, Rev ET) had been called bigger-plan since E-366, while its drain-down source was still the earlier run. It prints no drain times, so nothing on it was wrong.

## What remains on the earlier plan
- Room air (HOLD 152).
- The residue loop (HOLD 158, including D-300's straw and bran line).
- Heater gas (HOLD 159).

## Blind review
Packet P286 was accepted: both reviewers caught the planted item, and all seven re-recorded answers were reviewed. Both reviewers disagreed with Q-1551 (a second look): E-213 does not show capabilities being deferred, and OI-27 is not a deferral. Q-1551 joins Q-2105 and Q-1185 in the reopen queue.
