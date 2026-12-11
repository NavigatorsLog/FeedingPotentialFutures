# E-376: older models moved from the pre-DR-46 room to the current room (OI-517), Rev FA

AI safety gate not yet passed; human review required (DR-25). Claude's choices are marked [CL].

## Plain-language summary
- **The fix.** Six older calculations still used the early room (4.2 m radius, 15.5 m long). I re-ran each unchanged with only the room shape swapped for the current one (DR-88):
  - E-060, power checks;
  - E-061, escape and refuge options;
  - E-062, room loads and air changes;
  - E-068, escape routes and freeze hold;
  - E-071, safety and refuge.
- **Nothing that passed now fails.** One check moved the other way: on the Moon, a module now holds 5 °C for 100 hours on insulation alone. It holds 105 to 316 hours, where it was 87 to 261.
- **One safety margin shrinks, and you should know it.** The current room holds less air, so crew sheltering in a closed growth room run out of breathable air sooner:
  - 4 crew on air volume alone: 21.9 h becomes 16.0 h;
  - worst case with the crop lights off: 10.4 h becomes 7.6 h, still above the 4 h requirement;
  - lithium hydroxide in the CO2 kit for 24 hours: 6.4 kg becomes 7.7 kg.
  - The rule still passes. The kit's drawn size note now says 7.7 kg.
- **Escape routes shorten slightly.** The longest conservative route is 23.7 min (was 24.0).
- **Drawings (Rev FA):** D-400's freeze note and D-700's escape table and refuge text now use the current room.

## What was frozen
- prereg_E376.md, frozen as a87fd392 before any run.
- The six scripts are unchanged and their hashes match.
- **Controls:** all six published outputs were reproduced exactly.
- **E-105 is excluded.** It derives the DR-46 room from the old one, so it reads the old room on purpose.

## Results
- **Rules:** no pass-to-fail. One fail-to-pass: E-068 freeze, Moon achievable.
- **Calibration checks** (E-068's match with E-061, and its K3 tray-water bridge) pass on the control and are not judged on the new room.

| | Old room | Current room |
|---|---|---|
| Refuge, 4 crew, air volume only | 21.9 h | 16.0 h |
| Refuge, worst case, lights off (need 4 h) | 10.4 h | 7.6 h |
| Lithium hydroxide for 24 h | 6.4 kg | 7.7 kg |
| Longest conservative escape route | 24.0 min | 23.7 min |
| Moon hold on insulation alone | 87 to 261 h | 105 to 316 h |
| Mars hold, 50 mm aerogel (high k) | 5.6 h | 6.7 h |
| Escape option O4 cost | 6.40 t | 6.67 t |

- **E-062:** its rules are unchanged; only the air-change rates rise.
- **Rev FA against Rev EZ, differing sheets:** D-001, D-006, D-400 and D-700.
  - The control rebuild of Rev EZ is identical.
  - The checker passes, after 610 values were registered from result files.

## Still open
- **E-073's escape-set ratios** (respirator and EAN36 set durations against the longest route) still use E-068's old 24.0 min. With 23.7 min the ratios would be slightly higher, so the drawn ones are conservative.
- **OI-517 stays open** until that is closed. The answers that cite OI-517 were reviewed this evening.

**Predictions:**
1. Wrong in a good way: one rule moved fail to pass.
2. Held (under 2%).
3. Held.
4. Held.

## Blind review
Packet P290 was accepted: both reviewers caught the planted item, and all four re-recorded answers were reviewed.
