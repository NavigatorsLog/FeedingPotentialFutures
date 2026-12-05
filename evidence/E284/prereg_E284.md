# E-284 preregistration: do BioSim's crop parameters match the published crop model?

AI safety gate not passed; human review required (DR-25).
Date: 2026-12-04. Frozen before I read the published parameter table. Hashes in FROZEN_HASHES_E284.txt.

## Plain-language summary
BioSim grows crops with the Modified Energy Cascade (MEC), a published NASA crop model. E-283 found BioSim's crops yield 21 to 57% of the design's figures per square metre. In BioSim's code, once a crop starts forming its edible part (after day tE), a fixed fraction of each day's growth goes to the edible part (XFRT). BioSim uses 0.4 for wheat, 0.3 for potato, 0.4 for sweet potato, 0.4 for dry bean, 0.25 for peanut, 0.9 for lettuce and 0.45 for tomato. These look to me like whole-life harvest indices rather than the after-tE fraction. My unverified recollection is that the published values are near 1.0 for wheat and the tubers. If that is right, BioSim under-predicts edible yield by design of its parameters, not because the design is optimistic.

I am freezing what I compare and how before reading the source, so a recollection cannot steer the reading.

## Stage 1: desk comparison (instrument fixed now)
- **BioSim side:** biosim_mec_params.json, extracted from the BioSim source at commit 9a45d55 (XFRT, tE, tQ, tM, PPF, photoperiod, BCF, CUEmax, edible and inedible water content).
- **Source side:** the MEC parameter tables in the NASA Baseline Values and Assumptions Document (BVAD, the edition I can reach) and/or Jones and Cavazzoni's MEC papers, whichever gives the per-crop XFRT and timing table. Each value is transcribed with its table and page, before any comparison is computed.
- **Rule M1:** a parameter is MISMATCHED if BioSim's value differs from the source by more than 10% (or by more than 1 day for timing).
- **Rule M2:** the XFRT hypothesis is SUPPORTED if XFRT is MISMATCHED, with BioSim lower, for at least three of the five main crops (wheat, white potato, sweet potato, dry bean, peanut).

## Stage 2: rerun with source values (runs only if M2 is SUPPORTED)
- **One change:** set XFRT in BioSim to the source values for every crop (a parameter patch in the jar), nothing else.
- **Setup:** as in E-283 (A2, CO2 allowance on, v0.6.4, Earth food corrected, closed-loop O2), three runs.
- **H1:** per-crop edible yield per square metre per day (mature harvests, run r1 and each run) moves to within 25% of the design figure for at least three of the five main crops.
- **H2:** crop calories per day (days 200 to 300) at least 1.5 times the E-283 values (9,262 to 9,744).
- **R1 to R6 as before;** verdict PASS only if all runs pass all six.
- **Control:** E-283 C runs (the same setup with BioSim's own XFRT).

## Stated in advance
- **If the source supports BioSim's values, M2 fails** and I report that the gap lies elsewhere: conditions, or the design's yields. Stage 2 then does not run.
- **The stage 2 allowance is still a stand-in** for the residue CO2 return, so a Stage 2 PASS would remain an allowance-supported model result, not a design result.
- **Stage 2 runs of one build are near-identical** (about one look).
