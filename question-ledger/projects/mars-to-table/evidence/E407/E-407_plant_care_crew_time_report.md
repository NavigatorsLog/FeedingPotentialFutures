# E-407: how much crew time does plant care really take?

AI safety gate not yet passed; human review required (DR-25).

Date 2026-12-16. Open item OI-539. Release 2026-12-16-RevFL-E-407.

## Plain-language summary

- **The old budget was too low, but not 20 times too low.** The design budgeted 33.6 crew hours a week for plant care. Building the work up task by task, using the times EDEN ISS actually measured in Antarctica, gives about **85 hours a week** (range 49 to 166).
- **It does not fit the work week.** The two food specialists have 90 hours a week in total (REQ-007). Cooking takes about 33 hours of that and processing about 10, which leaves **47 hours for plant care**. To fit, about **44% of the plant-care time** has to be automated or designed out. At the strict 45-hour reading, almost 90% would have to go.
- **Most of the time is not the plants themselves.** The three biggest items are the daily walk-through check of the rooms (about 18 h), mixing nutrient stock (about 15 h) and clearing wheat straw after harvest (about 9 h). These are good targets for automation.
- **One check failed, and that is a warning.** The task-by-task total came out lower than an estimate scaled from commercial plant factories. That suggests the task list is missing work: EDEN ISS did not record repairs, and tray washing, growing-media handling, record keeping and sampling are not in it either. The true number is probably higher than 85 hours.
- **The planted error was caught.** A copy of the model with a deliberate unit mistake (minutes read as hours) gave about 2,500 hours a week and was flagged.

## Method

Preregistered (prereg_E407.md) and frozen (FROZEN_E407.txt) before running; every input sourced (DR-136, check PASS).

- **Tray events per week** for each crop come from the P10 tray plan (E-400): trays x 7 / cycle days. In total about 80 trays a week are sown and harvested.
- **Task times per tray** come from EDEN ISS (SRC-206, Zabel et al. 2019, Table 2): sowing, transplanting, pruning, harvesting the food, and clearing the inedible plant. Each P10 crop is timed using the EDEN ISS crop that is handled most like it [CL], for example wheat as arugula (a densely seeded tray) and potato as radish (a root crop lifted from the tray).
- **Maintenance** comes from SRC-206 Table 3 (174 hours over a 286-day season for 12.5 m2), scaled item by item to four rooms and 355 m2 [CL]. Nutrient dosing and watering are automatic in the design (E-035), so water hauling is counted at zero to four rooms' worth.
- **Two independent looks:** small analog greenhouses per square metre (BIOS-3, EDEN ISS, MDRS) and commercial plant factories per kilogram, adjusted for staple crops (E-016, E-018).

## Results

| Check | Result | Verdict |
|---|---|---|
| C1 control: Table 3 items sum to the printed total | 174.25 h = 174.25 h | PASS |
| C2 control: E-016's plant hours reproduced | 29.62 h | PASS |
| L1 task model, low / central / high | 48.9 / **84.8** / 165.8 h a week (tasks 29 / 41 / 64; maintenance 20 / 44 / 102) | |
| L2 small analogs per m2 | MDRS 373, EDEN ISS 477, BIOS-3 663 h a week | |
| L3 plant factory per kg | 110 to 140 h a week | |
| D1 nominal (90 h): plant-care allowance | 47.4 h; central 84.8 h | **FAIL** |
| D2 conservative (45 h): allowance | 9.0 h | **FAIL** |
| D3 share to automate or remove | 44% (nominal), 89% (conservative); even the low case (48.9 h) is just over | |
| D3 largest lines (central) | daily check 17.6 h, nutrient stock 15.3 h, wheat straw 9.1 h | |
| D4 consistency band (L3 low to L2 high) | 109.8 to 663.2; central 84.8 is below it | **FAIL (flag)** |
| D5 decoy (min:s read as h:min) | 2,513.6 h, flagged | PASS |

## What it means

- **OI-539 is confirmed, and resized.** The plant-care budget (33.6 h) is below even the low case. The earlier 18 to 24 times comparison per square metre overstated the gap, because small research greenhouses carry a large fixed overhead. The task-based figure is about 2.5 times the budget (1.5 to 5).
- **The whole food system is over the work week.** Plant care 84.8 + cooking 32.8 + processing 9.7 = about 127 h a week against 90 h. This is a REQ-007 compliance problem, not just a planning number.
- **D4 says the model is probably still low.** A preregistered check failed. The most likely reason is missing tasks rather than a wrong number [CL]: repairs (not tracked by EDEN ISS in 2018), tray washing and sterilising, potato media handling, seed preparation, record keeping and sampling. The other possibility is that plant-factory labour includes packing and shipping, which a base would not need. These two cannot be told apart from the desk.
- **Automation credit was not given.** The design's tuber drum (E-141) and tray train bring trays to a work station. Those should shorten harvests, but no measured time exists, so none was credited.

## Limits

- Maturity 1. EDEN ISS grew vegetables, not staples. Several task times are the operator's estimates, not measurements. The crop proxies, events per cycle and maintenance scaling are Claude's choices [CL].
- Per-tray times were not adjusted for tray size (P10 trays 0.33 m2) or plant count.

## Options for closing the gap (decision needed: OI-543)

- **A. Automate the three largest lines** (camera and sensor walk-through in place of the daily check, pre-mixed or machine-mixed nutrient stock, a straw-clearing step on the tray train). Fits the nominal budget on paper. Costs mass, power and maintenance (E-017: automation adds about 2.9 t).
- **B. Change the crop mix** toward crops with less handling per kilogram (fewer wheat trays, more potato). Saves labour, but changes nutrition and yields, which several earlier experiments depend on.
- **C. Measure first** on the TP-29 bench (timed sowing, harvest, tray turn-around and straw clearing on real trays) before committing to A or B. Slower, but replaces the EDEN proxies with this design's own numbers.
- **D. Record a REQ-007 shortfall** and carry it openly. Honest, but scores poorly against the competition rule.

## Files

prereg_E407.md, inputs_E407.json, run_E407.py, FROZEN_E407.txt, results_E407.json.

## Sources

SRC-206 (new): Zabel, Zeidler, Vrakking, Dorn, Schubert (2019), Crewtime in a Space Greenhouse based on the Operation of the EDEN ISS Greenhouse in Antarctica, ICES-2019, https://elib.dlr.de/128530/ (Tables 2, 3 and 5). Also SRC-88 (Zeidler et al. 2021), SRC-93 (Prince et al. 2024), SRC-86 (Spread), E-016, E-018, E-035, E-141, E-400; REQ-007 (SRC-01).
