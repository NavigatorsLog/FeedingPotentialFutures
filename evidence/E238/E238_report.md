# E-238 report: catalogue data for the tank, bottle and dryer brackets (OI-270)

AI safety gate not passed; human review required (DR-25). Desk estimate by Claude [CL], 2026-12-03. Maturity 1.

## Plain-language summary

E-233 weighed the crop CO2 tank, the freeze-protection drain tanks and bottles, and the residue dryer using my own judgment ranges. I looked up real catalogue items (Earth hardware, not flight hardware) and rebuilt those ranges from them. The low end barely moves (-0.05 t). The high end rises about 0.48 t, mostly because a drain tank that has to hold some pressure weighs far more than an open one, and the record does not say which kind ours are. That is just under the 0.5 t the project treats as worth changing the published numbers for, so **by the rule set in advance the published range stands** (Moon 206.8 to 208.8 t, Mars 215.5 to 217.5 t). E-238's wider range (Moon 206.7 to 209.3 t, Mars 215.4 to 218.0 t) is recorded as a check. One control **failed as written** because I compared against a figure stored to two decimals; against the unrounded figure it matches (disclosed below).

## What changed, line by line (Moon, kg)

| Line | E-233 bracket | E-238 bracket | Basis |
|---|---|---|---|
| M-10 CO2 tank (287 kg CO2) | 200 to 600 | 201 to 498 | Steel CO2 cylinders weigh 1.40 to 1.73 kg per kg of CO2 (SRC-163); composite about half of steel (SRC-166) |
| M-13 N2 bottles (8 x 2.6 L) | 0.5 to 1.6 kg/L | 0.5 to 0.7 kg/L | 3 L, 300 bar composite cylinders weigh 1.9 to 2.1 kg (SRC-164, SRC-165) |
| M-13 drain tanks (1,620 L) | 0.25 to 0.6 kg/L | 0.2 to 0.9 kg/L | Open 200 L stainless tank 40 kg (SRC-168) to 3 bar stainless vessel 180 kg (SRC-169) |
| M-15 residue dryer | 20 to 80 | 50 to 200 | Earth units of this throughput 168 to 200 kg (SRC-170, SRC-171) x flight lightening 0.3 to 1.0 [CL] |

Totals added after E-181: Moon 1.95 to 4.52 t (was 2.00 to 4.04), Mars 1.95 to 4.54 t (was 2.00 to 4.06).

## Checks

- R2 (set in advance): change the published range only if either end moves more than 0.5 t. Moves: -0.05 / +0.48 t (Moon), -0.05 / +0.48 t (Mars). **Range stands.**
- C1 (control): fed E-233's own brackets, the script had to reproduce E-233's added range within 0.001 t. As frozen it compared against the stored, rounded values (2.0 / 4.04 t) and **failed** (1.9994 / 4.0367 t). Post hoc, disclosed: against E-233's unrounded sum (1.9995 / 4.0366 t) it matches within 0.0001 t. This is the second time a control here failed on rounding (E-234 was the first); controls should compare against unrounded values.

## What this tells the design

- The single biggest open question in the freeze-protection mass is whether the drain tanks are pressurised. Open tanks keep M-13 near 0.35 t; pressure-rated tanks push it toward 1.5 t. That is a design decision for OI-270.
- The dryer was under-bracketed in E-233: Earth equipment for 61 kg/day of water weighs 170 to 200 kg.
- All catalogue values are Earth hardware read from search-result text, not from full datasheets or flight designs.
