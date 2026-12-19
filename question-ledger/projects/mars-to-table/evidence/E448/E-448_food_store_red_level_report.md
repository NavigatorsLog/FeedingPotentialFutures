# E-448: the food store's red level

AI safety gate not yet passed; human review required (DR-25).

**Decision:** DR-170. Instrument: prereg_E448.md, inputs_E448.json and run_E448.py, frozen in FROZEN_E448.txt before running. Amendment A1 is disclosed. DR-136 inputs rule: PASS.

## Plain-language summary
- **The food store is now judged by one number:** how much of a "start over from seed" gap the food on hand could cover.
  - Below half is RED; half to fully covered is AMBER; fully covered is GREEN.
  - Food the crew already needs for the rest of the stay doesn't count. Only the spare does.
- **What fully covered means:**

| Tier | Spare food needed (GREEN) | RED below |
|---|---|---|
| T1, 4 crew | 26 kg | 13 kg |
| T2, 4 crew | 65 kg | 33 kg |
| T3, 4 crew | 260 kg | 130 kg |
| Full design, 15 crew | 495 kg | 248 kg |

- **Both ways (DR-166):** with the collapse reserve aboard, every tier starts GREEN. Without it, and with nothing preserved, every tier starts RED.
- **Preserved food is how a farm earns its way out of carrying the reserve.** Stored surplus from earlier harvests counts toward the spare. That ties directly to your preservation idea, which is now its own open item (OI-555).
- **Late in a stay, less spare is needed,** because there is less time left to cover. With 40 days left, 0.2 t is GREEN.
- **The first run of my test failed on one case, because of my own coding error.** I wrote "half the reserve eaten" as a hair under half, so it fell into RED. I fixed it to exactly half and the test passed. The failed run is kept on record.

## Something you need to decide
The design already carries a **2.0 t Moon reserve** (DR-36). It is sized for losing part of the crops: with one growth unit left, it lasts 157 to 206 days against a 171-day gap. The collapse reserve covers a different case, the whole farm restarting from seed. Is the 0.50 t collapse reserve part of the 2.0 t, or on top of it? Until you choose, both are kept separate.

## Results
- **Scenario test:** the original run FAILED, 4 of 5 (test coding error). After A1, all 5 match: PASS.
- **Control:** C at 15 crew and full share equals 495 kg (E-444). PASS.

## Limits
- The bands are Claude's choice [CL].
- C rests on E-047's replant model.
- The channel needs a running count of scheduled Earth food against stores. That is a bookkeeping requirement on the base inventory.
- Maturity 1.
