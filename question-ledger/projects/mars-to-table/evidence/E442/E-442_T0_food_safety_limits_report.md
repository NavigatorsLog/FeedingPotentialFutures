# E-442: NASA food-safety limits for eating T0 lettuce

AI safety gate not yet passed; human review required (DR-25). Decision: DR-165. Instrument: prereg_E442.md, inputs_E442.json and run_E442.py, frozen in FROZEN_E442.txt before running. DR-136 inputs rule: PASS.

## Plain-language summary
- **NASA has no food-safety standard written for space-grown produce yet.** It judges Veggie lettuce against its limits for ISS food that isn't heat-treated, the closest match. T0 uses those same limits.
- **The limits, per gram of fresh lettuce:**

| Test | Any one sample over | Or two samples in a lot over |
|---|---|---|
| Aerobic bacteria (plate count) | 20,000 | 10,000 |
| Enterobacteriaceae | 100 | 10 |
| Salmonella | 0 (none allowed) | |
| Yeasts and moulds | 1,000 | 100 |
| Aspergillus flavus | | 10 |

- **Sampling:** five 25 g samples per harvest take about 11 to 19% of a T0 lettuce harvest (0.66 to 1.15 kg fresh). That is inside the 20% cap set in advance.
- **The rule works.** Veggie-like counts pass. A decoy set with every sample under the single-sample limit, but two over 10,000, correctly fails.

## Eat / no-eat rule for TP-36 (Christopher to confirm)
1. The Earth twin's matching lettuce harvest is tested first. It must pass every limit above.
2. The flight lettuce shows no visible mould or damage, and is wiped with sanitizing wipes before eating. NASA proposed precautionary wiping for Veggie.
3. Five flight samples are frozen and returned. They are tested against the same limits, and the result is reported whichever way it lands.
4. If any returned flight lot fails, later flight lettuce is not eaten until the cause is found [CL].

## Limits
- Plate counts need a lab. Unless an on-board rapid test is added, the flight decision rests on the Earth twin plus wiping.
- The water content of lettuce is Claude's range [CL].
- Maturity 1.
