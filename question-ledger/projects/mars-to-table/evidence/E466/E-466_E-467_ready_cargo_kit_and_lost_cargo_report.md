# E-466 and E-467: the ready cargo kit, and losing one Mars cargo landing (DR-184)

Date 2026-12-19. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Basis: DR-183 (Mars timing accepted for now, ready cargo kit), DR-176 (both reserve options), E-456, E-233, E-457. Module tags follow DR-156.

## Plain-language summary

- **The ready kit has four parts:**
  - seeds and cultures;
  - a spare power chain;
  - a full set of base spares;
  - food for a crew that missed its ride home.

  Without the food it weighs 1.6 to 3.0 t.
- **The big finding: a crew that misses its ride home needs food for much longer than the record assumed.** The record treated the next ship's landing as the end of the problem. But the crew still cannot leave until the next departure window, about 514 days later. The farm feeds only one crew, so feeding the extra 15 people takes 10.9 to 11.5 t of Earth food. Their seats home are a mission-side question.
- **Where cargo flies decides whether a lost landing is survivable:**
  - **A1, a stay's cargo flies in the crew's own window:** a lost landing leaves the crew short. Food runs out 170 to 351 days before departure, and the next spare power chain is 780 days away, against a repair limit of 248 to 330 days. This fails.
  - **A2, a stay's cargo flies one window early and must be confirmed landed before the crew launches:** a loss is known about 505 days before launch, so the crew waits one window instead of going. This passes for the stay's own cargo.
  - **The ready kit:** it flies in the next crew's window, so its loss is not known in time. It passes only if split over two landers, each carrying a full kit (A3). That doubles its mass.

## What was frozen

- prereg_E466.md, inputs_E466.json (DR-136: PASS) and run_E466.py (FROZEN_E466.txt), fixed before the run. No amendments.
- **Instrument:** masses and days already in the record (E-456, E-233, E-457, E-285, DR-183 timing). There are no new sources.

## Controls

| Check | Result |
|---|---|
| C1: kit module masses reproduce their sources | Pass |
| C2: 2.0 t at 12.29 kg a day lasts 163 days (E-457: 162) | Pass |
| D1 (decoy): heater-out, repaired on site in hours (E-417), gets no module | Pass |

## E-466: the ready cargo kit

| Module | Tonnes | Tag (DR-156) | Covers | Source |
|---|---|---|---|---|
| K1 seeds and starter cultures | 0.05 [CL] | CROP | a crop line lost (E-462 wheat) | E-465 |
| K2 spare power chain | 0.3 to 1.41 | BASE | a power chain lost (E-456) | E-456 |
| K3 one full set of base spares | 1.24 to 1.56 | CROP and BASE (one set in E-233) | the base's spares used up | E-233 |
| K4 food for a crew that missed its return | 10.89 to 11.49 | CROP; their seats home are BOUNDARY | 514 days from the next ship's landing to the next departure | E-457, E-285, DR-183 [CL] |
| **Kit without K4** | **1.59 to 3.02** | | | |
| **Kit with K4** | **12.48 to 14.51** | | | |

- **How K4 is sized:** a stranded crew of 15 needs its whole diet as Earth food, because the farm is sized for one crew. That is 12.29 kg a day divided by the share of food that comes from Earth (crops supply 42 to 45%, E-285), giving 21.2 to 22.4 kg a day for 514 days.
- **Completeness rule: met.** Every failure in the record that the base cannot recover on site before the next crew lands has a module.
- **Not in the kit:** medicine and crew-health items are mission-side (BOUNDARY), with no mass in the record. The spares list itself is still open (OI-270), so K3 is a whole set, not a chosen list.

## E-467: losing one Mars cargo landing

Days the reserve lasts if it must replace the lost Earth food (12.29 kg a day):

| Reserve | M4 2.0 t | M4 2.5 t | M2 3.5 to 3.7 t | M2 4.0 to 4.2 t |
|---|---|---|---|---|
| Days | 163 | 203 | 286 to 303 | 326 to 344 |
| Stay days left uncovered of 514 (A1) | 351 | 311 | 211 | 170 |

| Lost landing | A1: in the crew's window | A2: one window early, confirmed first | A3: A2 plus the kit split over two landers |
|---|---|---|---|
| Stay food | Fails: 170 to 351 days short | Passes: known 505 days before launch; the crew waits one window (DR-165) | Passes |
| Spares or spare power chain | Fails: next spare in 780 days against a 248 to 330-day repair limit | Passes: re-fly or wait before launch | Passes |
| Ready kit | Fails | Fails: its loss is not known in time | Passes, at double the kit mass |
| **Arrangement** | **Fails** | **Fails (kit only)** | **Passes** |

## Predictions

- **P1 (the kit without K4 is 1.6 to 3.0 t, and K4 alone is over 10 t): wrong by a hair.** The upper end came out 3.02 t. K4 is 10.9 to 11.5 t, as predicted.
- **P2 (A1 fails, A2 passes for stay cargo, the kit passes only under A3): right.**

## Choices this raises [CL]

1. **Cargo rule:** adopt A2, so every stay's cargo flies one window early and is confirmed landed before the crew launches. It fits DR-165, and NASA's reference plan pre-deploys cargo too (SRC-335).
2. **The kit:**
   - fly two full kits (A3: 3.2 to 6.0 t without K4);
   - or split only K1 and K2 across two landers, the small parts that restore the farm and power, and accept that K3 or K4 could be lost.
3. **The stranded crew:** the 514-day wait after the next ship lands is a new gap. Whether a missed return gets its own seats home and 11 t of food is a mission-side question (new OI-562).

## Limits

- K1 is an illustrative mass. K3 is a whole spares set, because the spares list is not yet chosen (OI-270).
- K4 assumes the farm feeds only one crew, and uses BioSim's crop share (E-285).
- Assumes one landing lost at a time, and windows exactly 780 days apart with the 275-day trip.
- Maturity 1: one desk look.
