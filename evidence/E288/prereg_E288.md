# E-288 preregistration: replace the CO2 stand-in with the design's residue route

AI safety gate not passed; human review required (DR-25).
Date: 2026-12-04. Frozen before any confirmatory run. Hashes in FROZEN_HASHES_E288.txt.

## Plain-language summary
Since E-283 the model has needed a stand-in CO2 supply after the crew arrive, because it threw away the inedible plant matter instead of returning its carbon. The design does return it (Route A, E-193: digestion, then oxidation of the rest; about 0.42 kg of carbon per kg of dry residue). Reading BioSim, I found two problems:
- the food processor computed "dry waste" as food minus biomass, which is always negative, so no residue ever reached the waste stream;
- the oxidizer burned a fixed 8.5 mol of oxygen an hour into CO2 whether or not it had any waste. That made about 9 kg of CO2 a day from nothing.

This experiment fixes both, so residue carbon returns as CO2 in proportion to what is actually harvested, and switches the stand-in off after arrival.

The same ledger tests a design claim: E-193 and E-020 both found the food system short of oxygen over a day once residue oxidation is counted (E-193: -5.19 kg/day). The model can now measure that independently.

## Change (one change: the CO2 source after arrival) [CL]
- **fix9 jar = fix8 plus two patches:**
  - FoodProcessor dry waste = biomass - food - returned water (the inedible dry matter), floored at zero.
  - Incinerator O2 need = dry waste received x 35 mol per kg (0.42 kg C/kg, 1 mol O2 per mol C), so CO2 out = O2 in.
- **Config v0.6.5:** Residue_Oxidizer at up to 1.143 kg/h residue, 40 mol/h O2 and 40 mol/h CO2.
- **Runner:** the Mars-air CO2 stand-in runs before arrival only, as in E-275 to E-282.
- **Everything else as E-287:** design intake, D1 (planting on arrival) and D2 (pre-planting), three runs each.

## Instrument (fixed now)
- **Hourly after arrival:**
  - O2 from the crop collector (O2_From_Growth_Rooms);
  - crew O2Consumed;
  - oxidizer O2;
  - processor dry residue out;
  - oxidizer residue in.
- **Daily O2 balance** = crop O2 - crew O2 - oxidizer O2, in kg/day. This excludes the O2 maker and the make-up supply, matching how E-193 counts it.
- **Growth-room CO2 below 400 ppm:** share of mission hours.
- **Crop kcal/day, days 200 to 300:** as before.
- **The BioSim REST server runs on 127.0.0.1 for computation only.**

## Decision rules (written before the runs)
- **T17 (route works):** residue burned is at least 90% of residue produced in every run. The oxidizer also burns crew dry waste, so the share can exceed 1.
- **H1 (stand-in no longer needed):** growth-room CO2 below 400 ppm in at most 1% of mission hours, and crop kcal/day at least 90% of E-287 (same arm and run), in every run.
- **H2 (design oxygen claim, third look):** the daily O2 balance is negative in every run. Its size is reported against E-193's -5.19 kg/day.
- **R1 to R6 per arm;** verdict PASS if all runs pass.

## Development (not evidence)
- **75-day planting-on-arrival check:** no stand-in after arrival; growth-room CO2 never below 400 ppm.
- **Residue flow:** 0.19 kg a day of residue produced; the oxidizer burned 0.52 kg a day including crew waste, at exactly 35 mol O2 per kg; the dry-waste store stayed empty.

## Stated in advance
- **Route A in the model is simplified to full oxidation.** Digestion and methane are not modelled separately. E-193 sends all residue carbon to gas or the thermal step, so the carbon total is the same.
- **Runs within an arm are near-identical.**
