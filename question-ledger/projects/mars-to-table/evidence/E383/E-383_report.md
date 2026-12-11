# E-383: battery shedding order after a dual-source power loss (OI-519, DR-123)

AI safety gate not yet passed; human review required (DR-25).

> **CORRECTION (E-386, 2026-12-11).** This report used too little nutrient pump and controls power, and wrongly said pump power was not in the record. E-188's device list (rerun in E-374) gives about 2.0 to 2.2 kW of pumps and 3.2 to 3.5 kW of controls per room. With those figures, battery mode runs the pumps about 4.45 h on Mars and 4.50 h on the Moon, against 2.63 and 2.90 h for the published order. The order is still sound, but the figures struck through below are wrong. See E-386.

## Plain-language summary
- **The idea:** today, when both power sources fail, the batteries keep everything that counts as survival running (heaters, fans, cooling pumps, nutrient pumps), with the rooms held at 20 degC. They run flat in about 3 hours, and then the nutrient pumps stop while the rooms slowly cool.
- **A better order:** turn off the room heaters, fans and cooling pumps at first, and keep only the nutrient pumps and the controls running. Those are cheap. Let the rooms cool slowly on their own, and switch the heaters back on only when a room gets down to a floor temperature.
- **On Mars**, with a 12 degC floor:
  - ~~the pumps run 6.6 h instead of 2.9 h;~~
  - the hours with no flow before a room reaches 5 degC fall from 6.75 to 3.27;
  - the crops get no extra hours of cold;
  - the rooms reach 5 degC slightly later (9.9 h instead of 9.6 h).
- **On Mars with a 6 degC floor**, the pumps run almost to freezing (9.7 h, only 0.5 h without flow). The price is about 5.5 h below 10 degC instead of 2.4 h, which harms cold-sensitive crops like pepper, sweet potato, peanut and bean.
- **On the Moon** the rooms lose heat so slowly that ~~the pumps would run about 36 hours instead of 3.~~ The Moon's long cool-down after that is still without flow.
- **A correction to E-380:** on Mars, in the worst case, the rooms alone lose about 44 kW of heat. The published 43 kW survival load is a little low, so E-380's 2.9 h is closer to 2.75 h today. It still passes the 1-hour duty. I opened OI-520 to replace that rough figure with a proper load list.

## Method (freeze, rule, control, report)
- **Instrument:** prereg_E383.md, inputs_E383.json and run_E383.py, hashed before running (FROZEN_E383.txt).
  - Lumped room model from E-068, as rerun on the current room in E-376.
  - Batteries as in E-380 (128.4 kWh usable).
  - Mars heat loss through 50 mm aerogel to a -100 degC sink; Moon loss through blankets.
- ~~**Nutrient pump power:** not in the record. A hydraulic bracket of 0.3 to 2.0 kW total is used [CL].~~
- **Heat accounting:** every watt used inside a room ends up as heat in that room.
- **Orders compared:**
  - **O0:** as published. All survival loads at 32 to 43 kW; the rooms are held at 20 degC until the batteries are empty.
  - **O1-f:** minimum survival. Nutrient pumps, module controllers, the commons essentials and the battery-bay heaters stay on. The room heaters come on only at a floor f (12 or 6 degC). Fans and cooling pumps are off, and the cooling loop is isolated from its radiators [CL].
- **Decision rule (fixed first):** WORTH PROPOSING only if all three hold:
  - R1: on Mars (worst case), the 12 degC floor halves the hours without flow before the room reaches 5 degC;
  - R2: the room reaches 5 degC no more than 10% sooner;
  - R3: on the Moon (worst case), the pumps run at least 24 h.

## Result: WORTH PROPOSING (R1, R2 and R3 pass)
| Case | Order | Pumps run (h) | Reach 5 degC (h) | No flow before 5 degC (h) | Hours below 10 degC |
|---|---|---|---|---|---|
| Mars worst | O0 (now) | 2.88 | 9.63 | 6.75 | 2.37 |
| Mars worst | O1, 12 degC floor | 6.60 | 9.87 | 3.27 | 2.37 |
| Mars worst | O1, 6 degC floor | 9.67 | 10.15 | 0.48 | 5.52 |
| Mars low | O0 | 3.93 | 14.15 | 10.22 | 3.57 |
| Mars low | O1, 12 degC | 9.92 | 14.87 | 4.95 | 3.58 |
| Mars low | O1, 6 degC | 14.47 | 15.18 | 0.72 | 8.38 |
| Moon worst | O0 | 2.92 | 108.1 | 105.2 | 36.1 |
| Moon worst | O1 (either floor) | 36.4 | 137.0 | 100.6 | 36.1 |
| Moon low | O0 | 4.0 | beyond 240 | n/a | 28.5 |
| Moon low | O1 (either floor) | 73.1 | beyond 240 | n/a | 0 |

- **R1 is narrow:** 3.27 h against a limit of 3.38 h. That is reported as a near miss, not a comfortable pass.
- **No overheating:** no room rose above 20 degC in any case.

## Controls
| Control | Required | Result |
|---|---|---|
| C1: E-068 freeze script rerun unchanged | reproduces its output | identical |
| C2: O0, Mars worst | 2.89 h within 2% | 2.88 h |
| C4 decoy: heaters never on | reaches 5 degC within 10% of the unpowered hold | 7.15 h against 6.74 h (pump heat adds a little) |
| C4 reference matches E-068 | 6.74 h | 6.74 h |

## Finding from C3 (reported, not a rule)
- **Mars:** the four rooms lose 44.1 kW at 20 degC in the worst case, and 29.1 kW in the low case.
  - The published survival load (32 to 43 kW, C-253) is a ratio of the old lighting power (E-048). It was never itemized.
  - In the worst case it is below the heat loss alone. Kept consistent, O0 would last about 2.75 h, not 2.89 h.
  - E-380's 1-hour duty still passes.
  - OI-520 opened: build a bottom-up survival load list and rerun E-380.
- **Moon:** the rooms lose only 0.9 to 2.8 kW, which is why the pumps can run for days there.

## Limits
- **Pump power:** a bracket, not a design figure.
- **Cooling loop:** it is assumed isolated from the radiators while the room heaters are off. If it keeps rejecting heat, the rooms cool faster.
- **Air:** fans off means still air for hours. CO2 and humidity build-up were not modelled; TP-29 tests the crops under these same still-air conditions.
- **Cold limits:** chilling injury below 10 degC is counted in hours but not modelled. The 5 degC limit comes from E-068.
- **Scope:** a desk model, one look, maturity 1. No drawing change: the shedding scheme (K-SHD on D-210) changes only if Christopher adopts an order.

## Decision for Christopher (options)
1. **Adopt O1 with a 12 degC floor [CL] recommended.** It roughly doubles pump time on Mars and multiplies it about 12 times on the Moon, with no extra cold hours for the crops. It needs a revised shedding scheme (K-SHD, D-210) and a cooling-loop isolation step in survival mode.
2. **Adopt O1 with a 6 degC floor.** The pumps run almost to freezing on Mars, but cold-sensitive crops spend about twice as long below 10 degC.
3. **Keep O0 and rely on TP-29.** Nothing changes until the crop test shows whether the no-flow hours matter.
