# E-266 development log

- Dev runs (not evidence) with record-only counters (biosim_counters2.patch): crop CO2 14,000 to 26,000 umol/mol; leaf conductance up to 0.97; vapour-pressure deficit 0 from about hour 96; potato wet biomass ~2,400 kg on ~11 m2 by day 20.
- Recorded saturated and actual vapour pressure seen by the plant: saturated 0.933 kPa at 23 degC (should be ~2.81); 0.933/0.611 = 1.527 = the exponent, which led to MathUtils.exp returning Math.abs(a).
- My first sed for the fix also changed MathUtils.abs to Math.exp; caught by grep before any run, reverted, rebuilt. Final patch changes exp only.
- Runner not run before freezing.
