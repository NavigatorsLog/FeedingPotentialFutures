# E-291 report: agriculture-shutdown test confounded by leftover growth-room oxygen

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04. Preregistration prereg_E291.md (a62f2247), frozen before the run (FROZEN_HASHES_E291.txt).

**Verdict: FAIL.** T20 FALSE (the "agriculture really off" check failed); the life-support rules R1 and R3prime to R6 all held.

## In plain words
- **The setup.** With every crop shrunk 1,000 times (0.36 m² in total, 0.03 kg harvested in 60 days), the 15 crew stayed alive. Habitat oxygen held at 18.8 to 19.2 kPa, CO2 stayed at most 0.20 kPa and drinking water rose from 10,108 to 15,571 L.
- **Why it still fails.** The growth-room oxygen collector kept moving 6.7 kg of oxygen a day into the store, about 400 kg in total. That was the oxygen already in the growth-room air, not oxygen made by crops. My check wrongly treated collector flow as crop production. Part of the habitat's oxygen came from that leftover air, so the test does not cleanly show life support working on its own.
- **E-292 repeats the test with the collector off.**

## Files
prereg_E291.md, FROZEN_HASHES_E291.txt, run_e291.py, server.py, pkg/ (params_noag.json), dev_log_E291.md, results_E291.json, run_N_r1.json, trace_E291_N_r1.json, server log.
