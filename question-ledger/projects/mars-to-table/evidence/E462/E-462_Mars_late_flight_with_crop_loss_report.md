# E-462: a late or missed Mars flight combined with a lost crop (OI-306)

Date 2026-12-19. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Basis: DR-181; both reserve options reported (DR-176).

## Plain-language summary

- **If the wheat crop is lost and the crew's departure slips, the reserve lasts:**
  - at full power: about 4 months (2.0 t), 5.5 months (2.5 t), 8 to 9 months (M2) and 9.5 to 10 months (M2 with the collapse reserve);
  - with one reactor out as well: only 2 to 7 weeks with the 2.0 t, and about 4 to 6 months even with the largest reserve.
- **Waiting for the next flight takes about 275 days.**
  - Only M2 with the collapse reserve, at full power, gets the crew there.
  - With a reactor out as well, nothing does.
- **At full power, when the wheat is lost makes no difference.** The total shortfall is the same: one replanting's worth, about 0.43 t.

## What was frozen

- prereg_E462.md, inputs_E462.json (DR-136: PASS), run_E462.py (FROZEN_E462.txt).
- **Disclosed amendment A1:** the first run stopped with a coding error before producing any result (the light table needed its Mars key). I fixed it and re-froze before the run that produced results.

## Controls

| Check | Result |
|---|---|
| C1: no crop loss gives E-457's 162 and 203 days | Pass |
| C2: wheat lost on day 0 at full power uses about 0.43 t by departure | Pass (428 kg) |
| D1 (decoy): losing a crop that isn't grown changes nothing | Pass |

## Results: days the reserve lasts after the planned departure

Wheat lost; ranges run from robots paused to robots on.

| Power state, wheat lost on day | M4 2.0 t | M4 2.5 t | M2 3.5 to 3.7 t | M2 4.0 to 4.2 t |
|---|---|---|---|---|
| Full power, any day (0, 257, 424 or 514) | 127 | 168 | 250 to 268 | **291 to 309** |
| One out, day 0 | 12 to 28 | 45 to 62 | 126 to 131 | 159 to 165 |
| One out, day 257 or 424 | 21 to 36 | 54 to 70 | 136 to 139 | 169 to 173 |
| One out, day 514 | 36 to 49 | 63 to 76 | 136 to 139 | 169 to 173 |

For comparison, with no crop lost (E-457) the reserve lasts 162 days (2.0 t) and 203 days (2.5 t) at full power.

**Reaching the next flight at 275 days:** only M2 with the collapse reserve at full power does (291 to 309 days). No case with one unit out does.

**Predictions:**
- P1 (the worst loss day is 424): wrong. At full power the day doesn't matter. With one unit out, losing the wheat early (day 0) is worst, because the shortfall overlaps the reactor shortfall for longer.
- P2 (M2 with the collapse reserve reaches 275 days at full power and M4 doesn't): right.

## Limits

- **One model, one look:** maturity gate.
- **Simplified one-unit-out case:** after the crop loss it uses the no-lag floor [CL], which overstates the loss slightly.
- **Assumptions [CL]:** the next flight at 275 days and the stay's food ending on day 514.
- **Not modelled:** rationing and replanting extra area.

## What changes

- **OI-306:** the Mars combined case is run; the record now has Mars late or missed flights combined with reactor states and with a crop loss. Still open: a Mars resupply plan and rescue timing (OI-559).

AI safety gate not yet passed; human review required (DR-25).
