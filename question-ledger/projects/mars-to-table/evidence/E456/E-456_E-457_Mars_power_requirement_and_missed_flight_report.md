# E-456 and E-457: the Mars power requirement for two reactors out (OI-556); a late or missed Mars flight against the 2.5 t (OI-306)

Date 2026-12-19. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Basis: DR-174 (Mars reserve M4: 2.0 t, with the 0.50 t collapse reserve on top).

## Plain-language summary

- **Getting reactors back in time:**
  - If two reactors fail together, the 2.0 t lasts if both are working again within about 250 to 265 days (310 to 330 with the collapse reserve).
  - If one reactor is already lost for the whole stay, the second has to be back within about 130 to 175 days (225 to 270).
- **NASA's reactor design isn't meant to be repaired.** Its Stirling engines are built to run 10 years without maintenance and are not fault tolerant. So the only parts we could realistically fix on Mars are the cable and the power converters. A spare set weighs 0.3 to 1.4 t.
- **Covering two reactors out to departure without relying on a repair:**
  - more food: 1.5 to 1.7 t;
  - a fifth reactor: 11.3 to 12.4 t;
  - four bigger reactors: 12 to 22 t.
  - Food is lighter by about 10 t.
- **A late departure:**
  - At full power, the reserve covers 162 days (2.0 t) or 203 days (2.5 t) after the stay's regular food runs out.
  - After a whole stay with one reactor out, that drops to 44 to 95 days.
  - After two out, nothing is left.
- **A crew that misses its ride home waits about 275 days for the next flight. No reserve size we've looked at covers that, even at full power.**
  - Reaching 275 days at full power takes 0.9 t more on top of the 2.5 t.
  - The 1.5 to 1.7 t of extra food that covers two reactors out would cover this too.
  - If the next flight is also missed (about 1,055 days), no food reserve can cover it. It needs a rescue or a farm that grows more.

## What was frozen (FROZEN_E456.txt, before the run)

- prereg_E456.md, inputs_E456.json (every value carries its source text; DR-136: PASS), run_E456.py.
- **Instrument:** the E-220 food model as used in E-453, generalised so each crop's harvest follows its average light over its own growing cycle. A constant light from day 0 gives the E-220 formula exactly (C1).

## Controls

| Check | Result |
|---|---|
| C1: constant two out reproduces E-453 (3,510 kg to departure, 314 days on 2.0 t, robots paused) | Pass |
| C2: no time out needs nothing | Pass |
| D1 (decoy): a "failure" that leaves full light needs nothing | Pass (a weak decoy, built in) |
| C3: late departure at full power matches the hand figure (budget / 12.29 kg a day) | Pass (162 and 203 days) |
| D2 (decoy): a late flight to an empty base needs no food | Pass (true by construction, weak) |

## E-456 results (robots paused to robots on)

| Requirement | 2.0 t (M4) | 2.5 t (with collapse reserve) |
|---|---|---|
| R1 S-a: two fail together on landing day; both must be back within | 248 to 264 days | 311 to 330 days |
| R1 S-b: one lost all stay (uses 1.10 to 1.32 t); a second, failing in the worst week, must be back within | 130 to 173 days | 227 to 269 days |
| R2: two lost for good is covered only if it happens on or after day | 200 to 216 | 134 to 154 |

**R3: mass of each way to cover two out to departure:**

| Option | Added mass | Notes |
|---|---|---|
| O1 spare power chain (cable, plus converter chain) | 0.30 to 1.41 t | Fixes cable or converter faults only; then R1's repair times apply |
| O2 fifth reactor | 11.3 to 12.4 t | Two out leaves the light of today's one out |
| O3 four larger reactors (1.5x rating each) | 12.1 t (0.6 scaling) to 22.0 t (linear) | |
| O4 more food (E-453 two out minus 2.0 t) | 1.51 to 1.73 t | No repair needed |

- **Why repair can't be relied on:** NASA's 40 kWe design uses 8 Stirling convertors in synchronized pairs. It is described as not single-fault tolerant but able to meet minimum power, with a 10-year life (SRC-320), and its engines are built long-life and maintenance-free (SRC-321). So I can't count on a failed reactor or convertor being repaired on Mars.
- **Rule (fixed before the run):** recommend the lightest option that covers two out to departure without relying on a repair the maker doesn't design for. **The rule picks O4: about 1.5 to 1.7 t more food.** O1 is worth adding as a cheap extra for cable and converter faults.
- **Predictions:**
  - P1 (O4 is the lightest): right.
  - P2 (S-a with 2.0 t between 250 and 330 days): right at 264 days with robots paused. With robots on, it is 248 days, just under the range.
- **What this means for DR-174:** M4 assumed two out would be prevented on the power side. This run finds the power side costs 10 to 20 t more than food unless repairs work. So covering two out by food (the old M2) comes back as the lighter path. That decision is Christopher's.

## E-457 results

The stay's regular Earth food is 12.29 kg a day for 15 crew. I assumed [CL] it is sized to run out on day 514.

**L1: days the reserve lasts after a late departure:**

| Power state through the stay | 2.0 t | 2.5 t |
|---|---|---|
| Full power | 162 | 203 |
| One out (starting from a full reserve on departure day) | 132 to 136 | 165 to 170 |
| One out all stay, then a late departure | 44 to 61 | 77 to 95 |
| Two out all stay | 0 | 0 |

**M1: a crew that misses its return:**
- If the next flight arrives about 275 days after the planned departure [CL], no case is covered, even at full power (P3 right).
- Reaching 275 days at full power needs 1.38 t more than 2.0 t, or 0.88 t more than 2.5 t.
- With O4's extra 1.5 to 1.7 t on top of the 2.5 t, the total of 4.0 to 4.2 t lasts about 325 to 345 days at full power. That covers the wait.
- If that next flight is also missed (about 1,055 days), the wait needs about 10.5 to 11.0 t more than the reserve. Food alone can't do that; it needs a rescue or a farm that grows more.

## Limits

- **One model, one look:** nothing here strengthens a public claim (maturity gate).
- **No failure rates:** the record has no reactor failure rate, so I can't say how likely two units out is. A probability needs FSP reliability data.
- **Assumptions [CL]:** the next-flight timing and "stay food runs out on day 514" are my assumptions. No Mars per-flight food margin has been decided; DR-91 covers the Moon only.
- **Not modelled:**
  - rationing;
  - growing more calories after a failure;
  - repair times for cable and converter faults.
- **Weak decoys:** D1 and D2 are built-in cases, not real tests.

## What changes

- **OI-556:** requirement set (repair-time limits above). The lightest way to meet it is food (O4), and that needs Christopher's decision.
- **OI-306:** the Mars late-flight case is run. A missed return isn't covered. The fix is O4, or a rescue-timing rule.
- **New OI-559:** FSP failure likelihood and the missed-return rescue assumption. Both are needed to say how likely these cases are.

AI safety gate not yet passed; human review required (DR-25).
