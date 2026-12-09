# E-339 preregistration: one load roll-up for the bigger crop plan (P10), and the Earth twin cooling re-sized on it

AI safety gate not yet passed; human review required (DR-25).

Plain-language summary: the drawings still use the food-system loads from before DR-87, and the Earth twin's cooling (HOLD 164) needs re-sizing on the new loads. This run works out the P10 loads with the same methods that produced the old ones, proves the methods first by reproducing the old numbers exactly, then re-sizes the Earth cooling with E-138's method.

Instrument (frozen and hashed before the P10 run):
- Growth loads: E-049's rule. Each crop's lighting = daily light need / (LED efficacy x delivery fraction), design = lighting + E-048's non-lighting design allowance per lit m2, target the same with the target allowance.
- Peaks: E-058's rule, every light in a crop's area on at once: peak lighting = average lighting x 24 / photoperiod (BVAD; kale 12 h); peak design = peak lighting + non-lighting design.
- Commons: E-049 R3 (galley from E-015, residue loop from the inedible biomass, mushroom room).
- Connected design load = growth design + commons (C-288's basis); peak connected = growth peak design + commons.
- Earth cooling: E-138 R2 and R4 code with only the inputs changed: heat = growth design + harvest; chillers at 50% each, three units; site design-day load = connected + harvest + chillers + fans.
- Inputs: P10 area by crop and inedible from E-213's O1 run (the plan DR-87 chose). Harvest load held at E-134's 7.72 kW [CL] because its re-size is HOLD 156; reported with a range that scales it by the lit-area ratio.

Controls (must pass before any P10 number is used):
- C1: on P9 inputs (E-046) the instrument reproduces growth design 267.8, target 147.4, commons 4.92, connected 272.7, total peak design 311.8 and peak connected 316.7 kW, each within 0.05 kW.
- C2: on its own inputs E-138's code reproduces heat 275.5, chillers 100.6, condenser heat 376.1, site 388.6 kW, within 0.05 kW.
- C3 (decoy): doubling every crop area doubles lighting and design exactly; a wrong instrument would not.

Decision rule:
- If C1 to C3 pass, the P10 values replace the pre-DR-87 values on D-202 and D-409 (and the food-system load row on D-201), and HOLD 164 is resolved as "re-sized on P10 loads (E-339)", with harvest still held under HOLD 156 and chiller selection and coolant temperature still HOLD 119 and HOLD 120. HOLD 151 stays open (panel loads not re-sized here).
- If a control fails, nothing is drawn; the failure is reported.
- Fair comparison: the P10 Earth duty is compared with E-336's first-scaling range (291.1 to 296.2 kW), reported whichever way it lands.
