# E-423 preregistration: thermal-mass tank construction (OI-547, DR-153)

AI safety gate not yet passed; human review required (DR-25).

Frozen before any result is computed. Thresholds marked [CL] are Claude's choices.

## Questions
1. **Activation:** can cosmic rays make the stored water radioactive enough to matter?
2. **Shell and seals:** which tank wall materials meet the E-416 rules and the mass the base already allows?
3. **Treatment and sampling:** how is the stored water kept clean, and what does checking it cost in crew time?

## Part A, activation (rule fixed now)
- **What I measure with:** two independent routes, with no shared inputs.
  - **Route A:** the tritium measured in the top of the lunar soil, which has sat in the same sky for hundreds of millions of years, times 3 for water's extra oxygen [CL].
  - **Route B:** the cosmic-ray proton flux, times 2 pi of sky, times 3 for secondaries [CL], times the oxygen-to-tritium cross section, 3 times the largest measured value [CL].
  - Beryllium-7 is figured by route B only.
- **Rule:**
  - **PASS** if, at saturation (an indefinitely long stay), the larger route gives tritium/10 000 plus Be-7/5 000 of at most 0.01, that is 1% of the drinking-water guidance levels.
  - **MARGINAL** at up to 0.1; **FAIL** above that.
- **Control C1:** the two routes agree within a factor of 10 for tritium. If they don't, report that and use the larger one.
- **Decoy D1:** a fusion-coolant neutron flux of 1e10 per cm2 per s must FAIL the same rule; if it passes, the rule is broken.
- The Moon is used for all three sites. Mars has about 20 g/cm2 of air overhead, and Earth far more [CL].

## Part B, shell and seals
- **Panels:** 0.5 x 1.2 m [CL] at the E-401 water depth, bolted, sized to pass the 0.56 m hatch end-on. One sample port and one drain each (E-416).
- **Gates:**
  - **G1:** no fill or foam inside the water.
  - **G2:** the polymer onset dose is at least 100 times the stay dose with the 10x storm allowance [CL].
  - **G3:** applies only if silver is kept in the water: the wall loses no more silver than stainless steel, 5% or less [CL]. If there's no evidence either way, the result is "not known".
  - **G4:** the panel's cross-section diagonal is no more than 0.56 m, or the bag folds.
  - **G5:** the shell plus fittings for 13.73 m3 is no more than 3.17 t per base, the E-401 upper tank allowance. The result also says whether it fits the 0.67 t lower end.
- **Candidates:**
  - S0 foam-baffled bladder (a decoy, which must fail G1);
  - S1 electropolished 316L stainless steel, 0.8 mm;
  - S2 grade 2 titanium, 0.5 mm (a decoy under silver, which must fail G3);
  - S3 rotomolded HDPE, 3 mm;
  - S5 a film bag, 0.3 mm, lying in a floor bay.
- **Seals:** potable-grade EPDM, checked by G2.

## Part C, treatment and sampling
- **Options:**
  - **T1:** silver kept in the stored water at about 400 ug/L. It would be removed by the existing F-W-Gn units before any water goes to plants (limit 10 ug/L).
  - **T2:** no lasting biocide. The water is kept dark and sealed, and each room's panels are joined into a slow loop through an ultraviolet unit.
- **Each option is paired with each shell;** a pairing must pass G1 to G5.
- **Sampling:** one composite sample per room per month from the loop or a manifold, checked against 50 CFU/mL, total organic carbon and a particle check. That costs 15 min per room [CL]. Each panel's own port is used when a composite fails and when a panel is drained.
- **Crew time** is reported in hours per week against OI-543.

## Reported either way
Every gate result, both routes, the control and the decoys, and the passing pairings. The choice of treatment and shell goes to Christopher.
