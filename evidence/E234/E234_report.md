# E-234 report: splitting the base line M-01 by subsystem (OI-270)

AI safety gate not passed; human review required (DR-25). Desk bookkeeping by Claude [CL], 2026-12-02. Maturity 1.

## Plain-language summary

The base line M-01 (about 201 t on the Moon, 209 t on Mars) is now broken into 14 subsystems, and the pieces add back to it within 0.005 t on the Moon and 0.04 t on Mars. On the Moon the biggest shares are the pressure vessels and room volume (26%), the reactor fleet (22%), heat rejection (16%) and crop growth hardware (12%). On Mars heat rejection is the second biggest (21%) because Mars charges more per kW of heat. **But the run is VOID by its own rule:** one control was set too tight. It required the chain to round to E-157's 200.9 t on the Moon; this run lands 0.002 t higher, which rounds to 201.0 t, the figure E-157 says was actually published. So the split below is a disclosed after-the-fact result, not a preregistered one.

## How it was kept honest

- The base parts were re-run from E-046's own pipeline in a scratch copy, with one added line that saves the parts. That copy reproduced the published base exactly (control C1 pass: 117.1188 t Moon, 126.4959 t Mars).
- The growth-hardware part splits exactly into area mass, lighting fixtures, volume, power and heat-rejection charges (R4 pass, difference 0.000 t).
- Decoy (C3 pass): leaving out the DR-61 step that removes the power charge, so power is charged twice, misses M-01 by 23.4 t (Moon) and 26.8 t (Mars).
- C2 **failed** as frozen (see summary), so the run is VOID. Disclosed: I had seen the base sums and roughly added the chain steps before writing the rules.

## Result (post hoc, disclosed)

| Subsystem | Moon t | Moon % | Mars t | Mars % |
|---|---|---|---|---|
| Structure and volume (base volume, DR-44 vessels, DR-46 tier) | 52.90 | 26.3 | 52.90 | 25.3 |
| Power generation (reactor fleet 44 t, net of the removed power charges) | 43.62 | 21.7 | 43.57 | 20.8 |
| Thermal (heat-rejection charge, loss heat, spine fan coils, emergency loop and radiator) | 31.33 | 15.6 | 44.51 | 21.3 |
| Crop growth hardware (BVAD 70.2 kg/m2) | 23.86 | 11.9 | 23.86 | 11.4 |
| Kitchen and food stores | 13.41 | 6.7 | 13.91 | 6.7 |
| Power distribution (switchboards, cables, converters, panels, enclosures) | 11.59 | 5.8 | 11.59 | 5.5 |
| Crew time | 11.15 | 5.5 | 4.99 | 2.4 |
| Lighting fixtures | 3.59 | 1.8 | 3.59 | 1.7 |
| Power storage (ride-through batteries and bays) | 3.50 | 1.7 | 3.67 | 1.8 |
| Automation and robots | 2.69 | 1.3 | 2.75 | 1.3 |
| Biomass loop (includes the oxidizer) | 1.40 | 0.7 | 1.61 | 0.8 |
| Air (O2 backup) | 1.04 | 0.5 | 1.08 | 0.5 |
| Consumables (fertilizer) | 0.61 | 0.3 | 0.61 | 0.3 |
| Spares (OGA and oxidizer only) | 0.48 | 0.2 | 0.48 | 0.2 |
| Rounding in published chain steps | 0.005 | 0.0 | -0.04 | 0.0 |
| **M-01** | **201.17** | | **209.07** | |

Every line, with its source, is in results_E234.json.

## What this changes

- The register now shows where the mass sits. Structure, power and heat together are about 64% on the Moon and 67% on Mars, so trimming crop hardware alone cannot move the total much.
- Crop hardware (23.9 t) is a generic per-area factor, not a sum of parts. The in-room items E-233 costed separately (sumps, standby pumps) may already be inside it.

## Limits

- VOID run; the split is post hoc and needs a second, independent look before it carries weight.
- Only the last P9 total is split; the P10 changes (M-02 to M-06) stay as their own lines.
- Putting a charge under one subsystem is bookkeeping [CL]; the volume charge, for example, serves every room.
- The Mars fan-coil step (E-168) is taken equal to the Moon's [CL].

## What would make this stronger

A rerun with the C2 control written against the published 201.0 t, done by someone who has not seen this result, and the same split applied to the P10 lines.
