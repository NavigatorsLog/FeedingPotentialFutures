# E-299 preregistration: time to the low-oxygen floor on D-611 (OI-338)

AI safety gate not passed; human review required (DR-25). Written 2026-12-05 before e299_blowdown.py was run.

**Question.** The D-611 table gives minutes until a hole brings a volume down to "the low-oxygen pressure floor", but it states no floor. On a stated floor, how long are those times, and do the escape rules still hold?

**What is already known (disclosed, so it cannot be "discovered").**
- R-07 side check SC-1 used choked flow, Cd 0.6, 295 K and a fixed oxygen fraction. With the 127 mmHg floor named on D-612 it gives 13.7 / 68.5 / 1.1 min for a 10 mm hole (module / whole system / spine segment) at 34% O2. The sheet gives about 440 / 2,250 / 34.
- The sheet's 440 min would need a floor near 44.1 kPa.
- History found today:
  - E-074 (Rev V) introduced the 25 mm and 100 mm rows with no recorded calculation.
  - E-081 (Rev AC) added the 10 mm row by scaling with hole area (70 x 6.25 = about 440).
  - So all 9 cells are one number scaled by volume and hole area. Reproducing them is **one** check, not nine.
- After seeing 44.1 kPa, I noticed it lies near a 10,000 ft (3,048 m) altitude-equivalent floor. That idea came after the data, so it is tested here as candidate F2 and labelled post hoc. It cannot count as confirmation of anything.

**Instrument (frozen; e299_blowdown.py, hashed below).**
- **Flow:** choked flow from one volume through one sharp hole to Mars ambient (about 0.6 kPa). The flow stays choked down to every floor tested.
- **Gas:** air-like, gamma 1.4, R 287, 295 K.
- **Two limiting cases:** isothermal (walls hold temperature, the right case for slow leaks) and adiabatic (no heat from walls, faster, the bound for fast leaks).
- **Discharge coefficient:** swept 0.6 to 1.0.
- **Composition:** no gas make-up. A leak removes the mix, so the O2 fraction stays fixed: 34% normal, and 36% as the most make-up could raise it (material limit).
- **Floor:** inspired PO2 = (P - 47 mmHg) x O2 fraction.

**Candidate floors (fixed now) [CL].**
- **F1:** 127 mmHg, NASA-STD-3001 mild-hypoxia lower limit, named on D-612.
- **F2 (post hoc, see above):** the inspired PO2 of air at 10,000 ft in the US Standard Atmosphere. The FAA supplemental-oxygen practice starts near this altitude.
- **F3:** the same at 14,000 ft (FAA: crew oxygen required at all times above this).

**Controls.**
- **C1 known answer:** the model's choked mass flux must match the textbook air value 0.0404 A P / sqrt(T) (SI, Cd 1) within 0.5%.
- **C2 independent method:** a step-by-step numerical integration must match both closed-form solutions within 1%.
- **C3 resolution:** report the full range of floors that would pass R1. If that range is wide, R1 cannot tell the floors apart, and that is reported as the instrument's limit.

**Decision rules.**
- **R1 (does a floor reproduce the sheet?):** yes if some Cd in 0.6 to 1.0, isothermal, puts the 10 mm module cell within +/-25% of 440 min. All other cells follow by scaling.
- **R2 (escape consequence, design hole only):** for each floor and fraction, flag any 10 mm cell shorter than:
  - the 24.0 min longest escape route (D-610), or
  - the 10 min leak-search limit (E-074 R15, "retreat at 10 min").

  Use the shortest time over Cd 0.6 to 1.0 and over both thermal cases. The 25 mm and 100 mm holes are beyond design and are reported only.
- **R3 (keep the table as drawn?):** keep it only if F1 (the floor the design names) passes R1. Otherwise the table is restated on whichever floor Christopher adopts. The options and tradeoffs go to him; I do not pick the floor.

**Expectation (stated in advance).** F1 fails R1 (known from SC-1). F2 likely passes, because it was chosen after seeing the number. R2 will flag the spine segment under F1.

**Reporting.** All three floors, both fractions, both thermal cases and the Cd range are reported whichever way they land. Maturity: model numbers level 3 (recomputed). The floor choice is a design decision, not a finding.
