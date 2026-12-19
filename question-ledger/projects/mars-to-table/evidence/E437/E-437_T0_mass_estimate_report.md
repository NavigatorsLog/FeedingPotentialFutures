# E-437: T0 crop research payload mass

AI safety gate not yet passed; human review required (DR-25).

**Decision:** DR-162. Christopher, 2026-12-18 17:35: "Mass estimate first"

**Instrument:** prereg_E437.md, inputs_E437.json and run_E437.py, frozen in FROZEN_E437.txt before running. A rough mental pre-figure was disclosed in the prereg. DR-136 inputs rule: PASS.

## Plain-language summary
- **T0 weighs a few hundred kilograms, most likely about 440 to 520 kg with its water.** That puts it in NASA's "hundreds of kilograms" cargo class.
- **Two independent estimates agree:**
  - from our own design's hardware per square metre, with a penalty for being small: 67 to 524 kg;
  - from real sealed plant chambers that have been built (NASA's ISS Biomass Production System and Germany's EDEN ISS greenhouse): 436 to 466 kg.
  - The two ranges overlap at about 440 to 520 kg.
- **It fits easily.** At most it is about a quarter of one 2-ton logistics pallet, or roughly a quarter to a half of a small early lander's cargo. It passes the bar set in advance (under 1,000 kg).
- **Sealing costs mass.** NASA's open Veggie unit weighs only about 28 kg per m², but it borrows the cabin's air, so it can't measure the plants' gas exchange. That is why it was shown only as a floor and never used as an estimate.
- **The check passed, just.** Extending the built-chamber line up to a full 658 m² greenhouse gives about twice that design's mass per m², right at the 2x limit. So the line probably runs high, and T0 may come in lighter than 440 kg.

## Results
| Look | Low | High | NASA class |
|---|---|---|---|
| A: our hardware (57 kg/m2) x small-scale factor 1 to 8.5, plus water 10 to 40 kg | 67 kg | 524 kg | tens of kg to 100s of kg |
| B: built sealed chambers, log-log line BPS (523 kg/m2 at 0.104 m2) to EDEN subsystems (339 kg/m2 at 12.5 m2), read at 1 m2 (426 kg dry), plus water | 436 kg | 466 kg | 100s of kg |
| Overlap | about 436 kg | about 524 kg | 100s of kg |
| Floor (decoy, not an estimate): VEGGIE, open, 27.6 kg/m2 | | | |

- **R2 fit:** PASS. The highest figure, 524 kg, is under 1,000 kg. That is 0.03 to 0.26 of one 2 t logistics pallet.
- **R3:** the looks overlap. Maturity is 1.
- **Control:** look B's line read at 658 m2 gives 236 kg/m2, against the DLR GHM's 120 kg/m2 (hardware plus structure), a ratio of 1.97. That is inside the 0.5x to 2x limit, but only just. Look B likely errs high.

## What this means for NASA's near-term base
- **Delivery:** T0 can ride as a few-hundred-kg item in pressurized logistics, either a mated carrier or a pallet, alongside a crew's supplies. Unloaded, it fits the "100s of kg" class that NASA's cargo mobility is to move (FN-M-501 and FN-M-502).
- **Scale:** it is the same order as APH-class facilities (APH's mass is not published), but with about six times its growing area (1 m2 against 0.17 m2).

## Limits
- Look A's range is wide because the small-scale penalty is a single number from one facility (EDEN). Look B rests on only two built chambers.
- EDEN's subsystems include things a habitat-hosted T0 would not need, such as its own outer cooling and a service section. That is another reason look B may run high.
- Water is Claude's choice [CL].
- Launch packaging and spares are not included.
- Maturity 1.

## Next steps (OI-553)
- Crop timing (B from E-436): how many wheat generations fit in a 135-day run or in continuous Phase 3 presence.
- Then a T0 test plan, frozen before any hardware.

## Sources
- SRC-274 Morrow et al., SAE 2005-01-2843: VEGGIE 0.17 m2, 4.7 kg.
- SRC-275 Zabel, Bamsey, Schubert, ICES-2014-120: BPS 54.4 kg, 0.104 m2.
- SRC-71 EDEN ISS service section (DV-117).
- SRC-72 DLR lunar Greenhouse Module (DV-119).
- SRC-257 NASA HSMD-400 Volume 02: cargo classes.
- C-143 (E-012): growth hardware per m2.
