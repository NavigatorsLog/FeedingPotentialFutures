# E-292 report: life support holds a crew of 15 for 60 days with agriculture shut down (model result)

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04. Preregistration prereg_E292.md, frozen before the run, with an amendment recorded before any result (FROZEN_HASHES_E292.txt).

**Verdict: PASS.** T21 CONFIRMED (no collector flow, 0.03 kg harvested) and R1, R3prime, R4, R5 and R6 all hold.

## In plain words
- **The setup.** Crops are shrunk 1,000 times, and the growth-room oxygen collector is switched off. Habitat oxygen can only come from the life-support oxygen maker and its store.
- **Over 60 days on Earth food:**
  - all 15 crew stayed alive;
  - habitat oxygen held at 18.8 to 19.2 kPa (peak 34.0% by volume);
  - CO2 stayed at most 0.20 kPa;
  - drinking water rose from 10,108 to 15,548 L;
  - the oxygen store grew by about 256 mol a day.
- **What it shows.** The model's life-support equipment (oxygen maker, CO2 removal, water processor, make-up water) runs the habitat without the crops.
- **Limits.** This is one model and one run, maturity 1. It is not equipment shown working. It also depends on make-up water (C-290) and the oxygen maker, which the design plans.
- **Amendment before any result.** The first launch tried to switch the collector off through BioSim's REST API, which rejected the call. The collector rate was set to 0 in this experiment's config copy instead, and no run had completed before the change.

## Use
Evidence for question ledger Q-2577 (life support with agriculture shut down).

## Files
prereg_E292.md, FROZEN_HASHES_E292.txt, run_e292.py, server.py, pkg/ (config v0.6.5-noag, params_noag.json), dev_log_E292.md, results_E292.json, run_N_r1.json, trace_E292_N_r1.json, server log.
