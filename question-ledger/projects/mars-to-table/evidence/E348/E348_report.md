---
title: "E-348: ten ride-through strings on the bigger crop plan (OI-446, DR-106)"
date: 2026-12-09
author: Christopher Blake Head, Navigator's Log R&D (drafted by Claude [CL]; option B chosen by Christopher, DR-106)
status: AI safety gate not yet passed; human review required (DR-25)
---

# E-348: ten ride-through strings (OI-446, DR-106)

AI safety gate not yet passed; human review required (DR-25).

## Plain-language summary
- **The problem (E-344).** The bigger crop plan raised the load the ride-through batteries carry in the minute before load shedding to 156.4 kW. With 9 strings each cell would run at 92% of its continuous rating, or 96% with cold cells, over the 90% margin.
- **Christopher chose option B: ten strings (DR-106).**
- **E-348 checked B with the original scripts, unchanged.** Ten strings pass every rule fixed in advance: cells at 83% of their rating (86% cold), the modules fit the existing bay, the heater and temperature are unchanged in effect, and the stored energy covers the survival hour with room to spare.
- **What it costs:** about 173 kg more per unit, 0.35 t for the two. The bays stay the same size but are now full: the 2 spare module slots are used.
- **Drawn on Rev EP** (D-205 mass table, D-210 battery note and bay table). OI-446 is resolved. HOLD 155 stays open for the mass roll-up only.

## Instruments (prereg_E348.md, hashed before any 10-string run)
- Current per string: E-161's formula, on E-344's bigger-plan inputs (156.4 kW, 95%, 50 cells in series, 3.0 V and 2.9 V cold).
- Bay: the E-160 script unchanged (sha256 fe09bb7b), DR-63 rerun inputs with only the string count, pack mass (1,385 x 10/8 kg, the E-159 factor DR-63 used) and the pre-shed load changed. Rack kept 5 x 4.
- Energy: E-161's R3 rule.

## Controls and decoys
| Check | Expected | Result |
|---|---|---|
| E-160 script on the DR-63 inputs reproduces its published bay results | exact | PASS |
| Formula reproduces 121.9 A (9 strings, 3.0 V) | 121.9 | PASS |
| Decoy: 11 strings must fail the slot rule (22 modules, 20 slots) | fail | fails, as required |
| Decoy: 9 strings must fail the current rule | fail | fails (92.4%), as required |

## Results
| Rule (fixed first) | 9 strings | 10 strings | 11 strings (decoy) |
|---|---|---|---|
| 1. Current at most 118.8 A (90% of 132 A), 3.0 V | 121.9 A, fail | 109.8 A (83.1% of the 132 A rating), pass | 99.8 A |
| 1. Current at most 118.8 A, 2.9 V cold | 126.2 A, fail | 113.5 A (86.0% of 132 A), pass | 103.2 A |
| 2. Modules within 20 slots | 18, 2 spare | 20, 0 spare, pass | 22, fail |
| 3. Heater at most 1 kW (Mars / Moon) | 281 / 18 W | 281 / 18 W, pass | 281 / 18 W |
| 4. Cells at most 45 degC after the worst event | 32.9 degC | 32.4 degC (+2.4 K), pass | 32.0 degC |
| 5. Usable energy at least 43.25 kWh | 57.8 kWh | 64.2 of 105.6 kWh, pass | 70.6 kWh |

Mass: pack 1,731 kg each (+173 kg), +0.35 t for both; bay shell and insulation unchanged (276 kg Mars, 192 kg Moon each). D-205's Moon electrical hardware total moves from 15,166 to 15,512 kg.

## Drawings (Rev EP)
- D-210: note 3 reads 10 strings, 105.6 kWh, about 1,731 kg (DR-60, DR-106); the bay table uses the ten-string E-160 run.
- D-205: battery packs row "ten strings, DR-106"; total hardware 15,512 kg (15.5 t in the ESM table).
- Checks: D1 to D20 PASS; frame 0 outside; the stricter source check passed all 8 changed numbers after one finding: it flagged "15.5" on D-205, which is the hardware total in tonnes by the generator's own arithmetic. That value was derived and registered (register_ep_step2.py), not read back from the drawing. Decoy 1,558 (the old pack mass) rejected.
- Two first-build faults fixed before publishing: an unregistered-value failure (values then registered from the result files) and a D-210 text overflow (the note and table header were shortened to name DR-106 rather than DR-63 and DR-106).

## Disclosures
- The results field `bay_shell_change_vs_DR63: true` is misnamed: it is true when the shell mass is the **same** as DR-63, which it is. The frozen script was not edited.
- Losing the 2 spare slots means a failed module has no empty slot to go to during a swap. That is reported, not judged; a sixth rack column would restore spares at a bay size change [CL].
- Twelve ledger answers cite the battery work (E-154, E-161). None is made wrong: their statements describe E-161's checks, which remain true and conservative. They are not re-answered.
- One look (desk study). The cell rating and the 90% margin are the same sources and choices as E-161.

## Maturity
Option B passes one preregistered check with the original instruments. Nothing here is tested hardware; TP-04 (cells) is still unrun.
