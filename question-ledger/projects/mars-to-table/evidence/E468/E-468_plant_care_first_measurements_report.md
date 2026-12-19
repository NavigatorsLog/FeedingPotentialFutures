# E-468: zero-cost first measurements for the plant-care gap (DR-186)

Date 2026-12-19. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Basis: DR-186, E-459 (galley levers), E-449 (garden assistant, TP-38), OI-543, OI-249.

## Plain-language summary

- **Two tests are ready to run at home, at no cost:**
  - **TP-39, the galley trial:** serve 8 of your usual menus twice each, once plated and once family-style, and time the serving and the washing up. It measures how much serving time family-style really saves.
  - **TP-40, the garden-assistant pilot:** photograph 6 or more plants daily for 20 days. On half the days you check the photos yourself; on the other half an AI chat sorts them first, using a fixed prompt. A helper secretly plants fake problems so both ways can be scored.
- **What they decide:**
  - TP-39 can turn E-459's guess for family-style into a measured number that counts toward the plant-care gap.
  - TP-40 only decides whether the full bench test (TP-38) is worth running. A home pilot is too small to count crew time.
- **What family-style must show to close the gap alone:** it must remove 56 to 87% of serving time. E-459 guessed 50 to 100%. If it lands lower, it needs the dough press as a partner (DR-177).

## What was frozen

- Frozen together in FROZEN_E468.txt, with no trial data in existence:
  - prereg_E468.md, inputs_E468.json (DR-136: PASS) and run_E468.py;
  - the two plans;
  - the two logs, with their schedules drawn from seed 468.
- **Disclosure:** the schedules were generated, then hashed together with the preregistration in one step. The order doesn't matter here, because the schedules carry no results.

## Results (desk only)

| Item | Value |
|---|---|
| Share f family-style must save to close the 0.83 to 1.24 h gap alone | 0.56 to 0.87 |
| Most family-style could save (all plating and serving removed) | 1.43 to 1.47 h a week |
| TP-39 schedule | 8 menus, each once plated and once family-style, order fixed |
| TP-40 schedule | 10 human-only days and 10 assistant days, order fixed |

- **Control C1 (balanced schedules):** Pass.
- **Prediction P1 (family-style alone needs f above 0.5): right** (0.56 to 0.87).

## What stays open

- **OI-249:** the full kitchen trial at the base's low pressure, for cooking times. TP-39 measures only the share of serving time saved, which carries over from sea level.
- **TP-38 on the planned benches:** it runs only if TP-40 says GO, and still needs the benches built.
- **BT-1 bench timing:** unchanged.

## Limits

- One household and one kitchen; a handful of home plants; a general AI chat.
- Thresholds are mine [CL], except the TP-38 rules carried over from E-449.
- Maturity: these are plans, not results.
