# E-425 and E-426: TP-35 price check and the thermal-mass UV loop (OI-549)

AI safety gate not yet passed; human review required (DR-25).

**Decision:** DR-155. Christopher, 2026-12-18 13:56: "It'd be reasonable to grab a quote - helps in many layers to understand material cost reality. Proceed with OI-549 after that"

## Plain-language summary
- **The soak test would cost about $3,500 to $7,000 for what has published prices (E-425).**
  - The silver measurements alone are up to $4,200; the materials are about $1,000.
  - Particle counts, film coupons, electropolishing and swabs aren't priced yet.
  - Nothing was ordered and no one was contacted. Full detail: TP-35 price check v1.
- **The UV loop fits easily (E-426).**
  - Each room's water passes a mercury-free UV-C LED unit once a day, about 2.4 L/min.
  - The chosen unit gives 47 mJ/cm2 against the 40 needed.
  - It uses about 30 W per room (120 W per base, 2.9 kWh a day), under half of the 273 W limit I set.
  - It adds about 13 kg per room, so panels plus loops come to 2.83 t against 3.17 t allowed.
  - That 30 W ends up as heat in the water, which slightly helps the thermal store.
- **Crew time is the one cost that matters.**
  - The monthly sample, a filter change on the same visit, and one lamp swap per room per stay come to about 0.41 h a week.
  - That adds to the plant-care gap in OI-543, which is already 1.24 h over at best, unless this upkeep is counted as base maintenance rather than plant care.
- **The checks did their job:**
  - the smaller ULR4B unit can't give the dose at this flow (28.5 mJ/cm2), as expected;
  - a mercury lamp gives plenty of dose but fails the no-mercury rule.

## E-426 results against the frozen rules
| Rule | Result |
|---|---|
| R1 dose at 2.38 L/min | ULR6B 47.0 PASS; ULR4B 28.5 FAIL (decoy caught); Klaran WR2 NOT SHOWN (no published dose); mercury lamp 167.8 PASS |
| R2 no mercury | Mercury lamp FAIL (decoy caught); the others PASS |
| Chosen | ULR6B: 22 W, mercury-free, 10,000 h LED life |
| R3 mass | 13.1 kg per room; panels plus loops 2.832 t against 3.17 t: PASS |
| R4 energy | 119.8 W per base against 273 W: PASS |
| R5 crew time | 0.41 h a week (sample 0.23, filter 0.15, lamp swaps 0.03) |

**Turnover sensitivity:**

| Water passes the lamp every | Units per room | Power per base |
|---|---|---|
| 12 h | 2 | 240 W |
| 3 days | 1 | 99 W |

**Survival:** the loop is first to shed. After a stop longer than 7 days, a composite sample is taken within 7 days of restart.

## Limits
- One datasheet dose point, scaled linearly with flow. Real dose depends on the water's UV transmittance, which the monthly samples can watch.
- The ULR datasheet lists empty weights of 0.25 and 0.35 kg without saying which unit is which. I used the heavier figure.
- The mercury lamp's figures are mine [CL]: it is the decoy, and only R2 decides its result.
- The pump, filter, hoses, pressure drop and pump efficiency are my allowances [CL]. No pump is chosen yet.
- The 272.7 kW base load is from the earlier crop plan; the current plan's load is higher, so the energy test is stricter than needed.
- Not drawn yet. The loop goes onto the water drawings (D-300, D-400) once Christopher accepts it.
- Maturity 1.

## Follow-up
- **OI-549:** sized. It stays open for Christopher's approval and for the drawing update.
- **OI-543:** the 0.41 h a week is noted as new upkeep.
- **TP-35:** priced. Running it needs Christopher's approval of the spending.

## Sources
- SRC-234 to SRC-245: see TP-35 price check v1.
- SRC-246 NSF/ANSI 55-2024 (ANSI blog): Class A systems deliver 40 mJ/cm2.
- SRC-247 WaterWorld, UV Disinfection Systems: dose and flow rate are nearly linear.
- SRC-248 ULR1B to ULR6B UV-C LED reactor datasheet: ULR4B 40 mJ/cm2 at 1.7 L/min and 15 W; ULR6B 40 mJ/cm2 at 2.8 L/min and 22 W.
- SRC-249 Klaran WR2 UVC LED reactor datasheet: 2 L/min, 8 W typical, 280 g.
- SRC-250 Luminor GUV-4S brochure: LED life 10,000 hours.
