# E-237 report: post-E-181 lines put under subsystems, and a second look at the P10 split (OI-270)

AI safety gate not passed; human review required (DR-25). Desk bookkeeping, 2026-12-03. Part A one look by Claude [CL]; part B two independent AI looks.

## Plain-language summary

Every line inside the mass boundary now sits under a subsystem.

- **Part A:** the hardware and spares added after E-181 were put under subsystems by a mapping written down before any sums were taken. They add back exactly to E-233's range. The full totals by subsystem are now ranges: Moon 206.8 to 208.8 t, Mars 215.5 to 217.5 t. Spares (1.2 to 1.6 t) are a new subsystem. Thermal picks up the freeze-protection drain tanks and standby pumps (0.45 to 1.12 t), and crop hardware picks up the CO2 store and ethylene filters (0.23 to 0.96 t).
- **Part B:** a second analyst who had not seen E-236 redid the P10 split from the records and matched it on every subsystem to the nearest kilogram. So the P10 split now also has two independent looks (maturity 2).

## How it was kept honest

- The mapping for part A, part B's rules, the brief for the second analyst, the script and a copy of E-236's results were all hashed before either part ran (FROZEN_HASHES_E237.txt).
- Part B decoy: an E-236 copy with the reactor power-share removal left out had to disagree, and it did.
- Flag set in advance: since DR-61 the reactor fleet is a fixed 44 t, so E-233's per-kW power charges (on the ethylene filters and the dryer, 0.01 to 0.14 t Moon, 0.01 to 0.16 t Mars) may count power twice. They are kept as published and listed separately.

## Result (preregistered)

Part A: A1 the subsystem sums equal E-233 exactly (Moon 1.9995 to 4.0366 t; Mars 2.0006 to 4.0569 t). PASS.

| Subsystem (Moon) | Post-E-181 lines, kg | Total with base and P10, t |
|---|---|---|
| Structure and volume | 0 | 53.21 |
| Power generation | 0 | 43.66 |
| Thermal | 453 to 1,124 | 33.48 to 34.15 |
| Crop growth hardware | 231 to 959 | 25.17 to 25.90 |
| Kitchen and food stores | 47 to 129 | 13.45 to 13.54 |
| Power distribution | 20 (M-07 panel) | 11.61 |
| Crew time | 0 | 11.13 |
| Spares (growth rooms and commons, E-066) | 1,241 to 1,562 | 1.24 to 1.56 |
| Biomass loop | 20 to 123 | 1.50 to 1.61 |
| Power, per-kW charge (flagged) | 8 to 140 | 0.01 to 0.14 |
| Others (lighting, storage, automation, air, fertilizer, base spares, rounding) | 0 | 13.32 |
| **Total** | | **206.78 to 208.82** |

On Mars, thermal is 47.42 to 48.09 t and the total is 215.47 to 217.53 t.

Part B: B1 the independent split adds to the P10 lines (3.586 / 4.375 t from rounded values); B2 every subsystem difference is 0.000 t; B3 decoy disagrees. **AGREE**; E-236 moves to maturity 2.

## Findings added to OI-308 (not fixed here)

4. E-233's per-kW power charges (ethylene filters and dryer) may double count against the fixed fleet, like item 3.
5. E-231's power-share removal for the P10 lines scales E-156's charge, which was built on 272.7 kW including commons load, while the base charge it offsets used 267.8 kW; the net is about -0.02 t. This is the same cause as item 2.
6. Naming: E-231's "habitat and thermal losses" line is heat rejection on losses only, with no habitat structure in it.

## Limits

- Part A's mapping is one judgment [CL]; for example, the standby condensate pumps could sit under crop hardware instead of thermal.
- All values are desk values. The ranges rest on E-233's brackets and Rev P spares.
