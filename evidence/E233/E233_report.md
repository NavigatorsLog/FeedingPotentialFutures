# E-233 report: costing the post-E-181 hardware lines (OI-270 step 2, continued)

AI safety gate not passed; human review required (DR-25). Desk estimate by Claude [CL], 2026-12-02. Maturity 1.

## Plain-language summary

Of the nine lines E-232 left without a mass, two turned out to be already paid for by terms in the base formula: the coolant loops (covered by the heat-rejection charge per kW) and the nutrient salts (a fertilizer term, which also closes the M-16 trace). The oxidizer itself is also already in the base; only its scrubber and fan may be extra. The rest now carry a low-to-high range from sizes the record already has. Together they add **2.0 to 4.0 t on the Moon and 2.0 to 4.1 t on Mars**, so the totals become about **206.8 to 208.8 t (Moon)** and **215.5 to 217.5 t (Mars)**. By the rule set in advance this is **MATERIAL**: even the low end is about twice the size of the E-230 error the project already corrected. The biggest single piece is spares (about 1.2 to 1.6 t), which the record has carried as a known gap since E-156; without spares the low end would be 0.76 t and would not pass the rule. That sensitivity was not part of the rule and is reported for honesty.

## How it was kept honest

- Frozen before the run (FROZEN_HASHES_E233.txt): inputs with every bracket marked [CL], the script, a copy of the base formula and E-066's results.
- Disclosed in the preregistration: I added the brackets up roughly before writing the rule (about 2 to 4 t). The 0.5% threshold comes from the project's own practice (E-230 was about 0.5% high and was corrected), not from that sum.
- Controls: C1 E-066's chosen spares read back as 1,295.6 kg (pass). C2 a planted 500 kg line marked outside the boundary was left out (pass). C3 with the fertilizer term removed from a copy of the base formula, the salts line was costed (610 kg) instead of counted as inside, so the inside check can fail (pass).

## Result (preregistered)

| Line | What | Moon low to high (kg) | Source of sizes |
|---|---|---|---|
| M-08 | Galley sump 126 L, pump, instruments, piping | 42 to 114 | E-187 |
| M-09 | Ethylene side-stream filters (4 rooms), mill purge, their power | 44 to 95 | E-189 |
| M-10 | Crop CO2 store tank (287 kg usable) and optional first fill | 200 to 887 | E-190, DR-74 |
| M-11 | Oxidizer scrubber media, fan, relief valve (core already in base) | 0 to 43 | E-194 |
| M-12 | Coolant half-loops | inside base (heat-rejection charge) | E-195 |
| M-13 | Freeze protection: 8 N2 bottles, 8 drain tanks (1,620 L), valves | 434 to 1,048 | E-196 |
| M-14 | Standby condensate pumps and shutoff valves | 19 to 76 | DR-79, E-066 |
| M-15 | Residue dryer, and its 1.73 kW if it must be added | 20 to 212 | E-203, DR-81 |
| M-16 | Nutrient salts | inside base (fertilizer term) | E-186 |
| M-19 | Spares (E-066 R2, Rev P) | 1,241 to 1,562 | E-066 |
| | **Added** | **2.0 to 4.0 t** (Mars 2.0 to 4.1 t) | |

Verdict: **MATERIAL** (controls valid).

## Limits

- Tank, bottle, housing, valve and dryer masses are judgment brackets [CL], not sizing.
- Spares are E-066's Rev P count for the food system; not redone for the current design.
- The BVAD growth-hardware factor (70.2 kg/m2) may already cover in-room items such as sumps and pumps; if so the low end falls. Not tested here.
- The drain tanks (M-13) are the second largest line; a smaller drain design or reusing the nutrient tanks could cut them, which is a design question, not a costing one.
- No line is above maturity 1. These ranges are for planning, not for any claim of fit.

## What would make this stronger

Size the drain tanks, CO2 tank and dryer from vendor data; redo spares on the current design; check BVAD's factor scope; and have a second, independent pass recompute every line from the cited records.
