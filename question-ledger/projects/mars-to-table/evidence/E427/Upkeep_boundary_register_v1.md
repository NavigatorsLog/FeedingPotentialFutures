# Upkeep boundary register v1: crop care or base maintenance (E-427)

AI safety gate not yet passed; human review required (DR-25).

**Decision:** DR-156. Christopher, 2026-12-18 14:42: "accept it as sized and add it to the water drawings. I would consider that base maintenance but I would also make sure that distinction is kept for others to observe and form their own opinions. There are many places that intersect this way so I would expect to see the need for distinction between base maintenance and crop maintenance repeat itself"

## Why this exists
Some upkeep serves the crops and the base at once. The thermal-mass water keeps the crops alive when the power is out, but it is also a base water store. Where such an item is counted decides whether the plant-care hours fit, so the choice must be visible and anyone must be able to count it the other way.

## Standing rule (from DR-156)
1. **Every upkeep item gets a tag:**
   - **CROP:** it only exists because of the crops;
   - **BASE:** the base would need it without crops;
   - **BOUNDARY:** it serves both.
2. **Each BOUNDARY item records the reading in force,** who chose it (a DR, or [CL] if it was Claude), and the other reading.
3. **Every crew-time result reports two totals:** one under the readings in force, and one with every BOUNDARY item counted as crop care. A reader can then form their own view without redoing the work.
4. **Changing a reading needs a decision record.** New BOUNDARY items are added here as they turn up.

## Register
| ID | Item | Hours | Tag | Reading in force | Other reading | Record |
|---|---|---|---|---|---|---|
| UB-01 | Thermal-mass UV loop upkeep: monthly sample, filter, lamp swaps | 0.41 h/week | BOUNDARY | Base maintenance (DR-156, Christopher) | Crop care: the water exists to carry the crops through a power loss (DR-134) | E-426 |
| UB-02 | Upkeep of automated crop hardware: lights, pumps, sensors and cameras in the growth rooms | inside E-421's plant-care hours (upkeep factor 1.25 central) | BOUNDARY | Crop care (E-407, E-408; Claude [CL]) | Base maintenance: hardware upkeep done by the same people and tools as other base systems | E-407, E-408, E-421; BT-1 will measure it |
| UB-03 | Greenhouse cleaning scaled from EDEN ISS | inside E-421's plant-care hours | BOUNDARY | Crop care (E-407; Claude [CL]) | Base housekeeping. E-421 found it covers different surfaces from base cleaning, so there is no double count either way | E-407, E-409, E-421 |
| UB-04 | Robot harvest cell watching | 21 h/week assumed | CROP | Crop care | none: the cell only serves the crops | E-132, TP-30 |
| UB-05 | Maintenance of other food-system hardware (power, air, coolant) | 11.1 h/week | BOUNDARY | Base maintenance, set against crew slack, not plant care (E-066 R4) | Crop care: this hardware is in the food system | E-066; Q-1478 |
| UB-06 | Make-up water silver and iodine removal media (F-W-Gn), condensate UV (UV-CD-Gn) | not yet counted | BOUNDARY | not yet set | either | E-206, E-187; to be counted |
| UB-07 | Power-free heater gas-bank refills and checks | not yet counted | BOUNDARY | not yet set | either | E-420, D-340; to be counted |

## Plant-care hours both ways (OI-543)
| Reading | Plant care, best test path | Allowance | Over by |
|---|---|---|---|
| Readings in force (UB-01 as base) | 48.64 h/week | 47.4 | 1.24 |
| Every counted BOUNDARY item as crop care (adds UB-01) | 49.05 h/week | 47.4 | 1.65 |

UB-02 and UB-03 are already inside the 48.64 hours, so the second row shows the counted change only. UB-05 as crop care would add 11.1 h/week and is shown separately because its scope is wider than plant care. UB-06 and UB-07 have no hours yet.

## Limits
- The tag for each item is my first reading [CL], except UB-01, which is Christopher's decision.
- The UB-05 figure is E-066's, from an earlier plan.
- UB-06 and UB-07 have no hours yet.
- Maturity 1.
