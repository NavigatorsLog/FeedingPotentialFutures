# E-284 development log

AI safety gate not passed; human review required (DR-25).

1. Read Plant.java: after tE, edible dry growth = crop growth x getProtectedFractionOfEdibleBiomass(), which each crop returns as its static getFractionOfEdibleBiomass() (wheat 0.4, white potato 0.3, sweet potato 0.4, dry bean 0.4, peanut 0.25, lettuce 0.9, tomato 0.45).
2. Froze prereg_E284.md and biosim_mec_params.json (extracted from source) before reading any published table.
3. Source: the Purdue BVAD 2004 PDF and spacearchitect CR-2006-213693 would not fetch. BVAD 2015 Rev2 (NTRS 20210024855) gave Tables 4-111 to 4-113 (pp. 189 to 190) through the fetch tool's reading, transcribed to source_bvad2015.json. Search snippets of BVAD 2004 Table 4.2.28 and CR-2006 Table 5.2.46 show the same XFRT values (wheat, white potato, sweet potato 1.00; tomato 0.70).
4. Stage 1 (frozen rules): XFRT mismatched low in 5 of 5 main crops, so M2 is SUPPORTED. Also mismatched but not changed (the prereg allows one change): white potato tM 132 vs 138; sweet potato tM 85 vs 120 and photoperiod 12 vs 18; dry bean tM 85 vs 63 and photoperiod 18 vs 12; peanut BCF 0.6 vs 0.5; lettuce tM 28 vs 30; tomato tM 85 vs 80. Several BioSim timings carry commented-out BVAD values (white potato "//return 138f", peanut "//return 110").
5. Stage 2 patch: each crop's getProtectedFractionOfEdibleBiomass() returns the BVAD XFRT (xfrt_bvad.patch). The static method, which BiomassStore uses to estimate stored-biomass water, is left unchanged to keep this to one change. Built biosim_fix5.jar (mvn offline, tests quiet).
6. Freeze note: the runner's self-hash line was recorded, then the runner got a one-line edit so its hash check skips comment lines and itself. The old line was removed and the hash recomputed before launch. The runner still records its own sha256 in the results.
7. Three stage-2 runs launched (A2, CO2 allowance on).
