# E-423: thermal-mass tank construction (OI-547)

AI safety gate not yet passed; human review required (DR-25).

**Decision:** DR-153. Christopher, 2026-12-18 12:30: "Proceed to OI-547"

**Instrument:** prereg_E423.md, inputs_E423.json and run_E423.py, frozen in FROZEN_E423.txt before the run. DR-136 inputs rule: PASS.

## Plain-language summary
- **Cosmic rays will not make the water radioactive enough to matter.**
  - Even if the water sat on the Moon forever, it would reach about 0.4% of the drinking-water guidance levels. Over one 514-day stay it is about 0.2%.
  - Two independent ways of working it out agree within a factor of 2.
  - A deliberately high decoy case fails the same rule, so the rule can fail.
- **Keeping silver in this water forces a choice we can't make yet.**
  - Silver is NASA's usual drinking-water germ killer. Titanium walls strip out over 95% of it.
  - Stainless steel keeps it, but stainless panels for the base's 13.7 t of water weigh about 5.5 t, against 3.2 t allowed.
  - HDPE plastic panels and thin film bags fit the mass, but nobody has measured whether they keep silver. That would need a soak test.
- **Without silver, three wall choices pass every rule:**
  - titanium, 2.3 t;
  - HDPE plastic panels, 2.8 t;
  - a thin film bag lying in each floor bay, 0.5 t. This is the only one inside the low end of the allowance, but the bay must form a tray.
- **Without silver, the water is kept clean by keeping it dark and sealed and slowly circulating it through an ultraviolet lamp.** This also suits the plants: they need silver below 10 ug/L, and stored water with silver in it would have to pass the silver removers every time it was drawn.
- **Checking costs about 0.23 crew hours a week:** one sample a month from each room's loop. This adds to the plant-care time gap in OI-543 unless it is counted elsewhere.
- **Seals:** potable-grade EPDM, peroxide-cured [CL]. The water's whole-stay dose is over 10,000 times below where plastics and rubbers start to change.

## Part A: activation (verdict PASS)
| Item | Value |
|---|---|
| Route A: tritium at saturation (lunar soil 430 dpm/kg x 3) | 21.5 Bq/kg |
| Route B: tritium at saturation (cross section x cosmic-ray flux) | 12.0 Bq/kg |
| Control C1: ratio of routes (pass if 10 or less) | 1.79, PASS |
| Beryllium-7 at saturation (route B) | 8.9 Bq/kg |
| Fraction of guidance levels at saturation (rule: PASS if 0.01 or less) | 0.0039, PASS |
| Same over one 514-day stay | 0.0019 |
| Tritium after one stay / guidance level | 1.6 / 10 000 Bq/L |
| Decoy D1, fusion-coolant flux | 1.1 million times the guidance levels; caught (FAIL) |

Short-lived products such as oxygen-15, nitrogen-13 and carbon-11 decay within about an hour of being made, so a few hours' wait after any draw removes them. That wait is my addition [CL], not part of the frozen rule.

## Part B: shell and seals
Panels are 0.5 x 1.2 m [CL], each holding 24 L, which makes 573 per base. The cross-section diagonal is 0.502 m, which passes the 0.56 m hatch end-on. Water pressure at 40 mm depth is only 65 Pa on the Moon, 148 Pa on Mars and 392 Pa on Earth, so wall thickness is set by handling, not by pressure.

| Shell | t per base | G1 no fill | G2 radiation | G3 silver | G4 hatch | G5 mass (3.17 t) |
|---|---|---|---|---|---|---|
| S0 foam-baffled bladder (decoy) | 0.81 | FAIL (caught) | PASS | not known | PASS | PASS |
| S1 316L stainless, electropolished, 0.8 mm | 5.53 | PASS | PASS | PASS | PASS | FAIL |
| S2 titanium grade 2, 0.5 mm (decoy under silver) | 2.32 | PASS | PASS | FAIL (caught) | PASS | PASS |
| S3 HDPE rotomolded, 3 mm | 2.78 | PASS | PASS | not known | PASS | PASS |
| S5 film bag in floor bay, 0.3 mm | 0.52 (inside 0.67 t low end) | PASS | PASS | not known | PASS (folds) | PASS |

The radiation margin is 12,270 times: a 20 kGy onset against 1.63 Gy, which includes the 10x storm allowance.

## Part C: treatment and the pairings that pass
| | S1 stainless | S2 titanium | S3 HDPE | S5 film bag |
|---|---|---|---|---|
| T1 silver about 400 ug/L | FAIL (mass) | FAIL (silver) | needs a silver soak test | needs a silver soak test |
| T2 dark, sealed, UV loop | FAIL (mass) | PASS | PASS | PASS |

Sampling under either option: one composite sample per room per month, checked for:
- bacteria against 50 CFU/mL;
- total organic carbon;
- particles, which catch shedding, the foam lesson.

Each panel's own port is used when a composite fails and whenever a panel is drained. Crew time is 0.23 h a week.

## Limits (not hidden)
- Not counted in the mass:
  - the UV loop's pump, lamp and hoses;
  - the floor-bay tray that a film bag needs. That tray belongs with the floor structure under OI-535.
- The gauges and the 1 kg fittings allowance are my choices [CL]. The densities are handbook values.
- The activation figures use the lunar surface for all three sites, with generous allowances (x3 composition, x3 cross section, x3 secondaries [CL]).
- Be-7's cross section is a stand-in from nitrogen.
- The silver figures come from one NASA test on metal coupons at realistic area-to-volume ratios. Plastics were not in it.
- How fast microbes grow in still, dark water on each wall material is not known. The monthly sample is how that gets caught.
- Maturity 1 (desk work).

## Follow-up
- **OI-547:**
  - activation is checked and passes;
  - seals are named (potable-grade EPDM, peroxide-cured);
  - the choice of treatment (T1 or T2) and shell (S2, S3 or S5) is Christopher's.
- If T1 is chosen, a silver soak test of HDPE and film coupons comes first.
- If T2 is chosen, the UV loop's mass and energy come next.

## Sources
- SRC-224 Wallace, Wallace, Gazda and Lewis, Effects of Material Choice on Biocide Loss in Orion Water Storage Tanks, NTRS 20150021766: titanium over 95% silver loss, stainless steel under 5%.
- SRC-225 Energiforsk 2025:1106, Thresholds for radiation sensitivity of polymers in combined radiation-thermal environments: degradation from radiation alone is just noticeable beyond 20 kGy.
- SRC-226 NTRS 19730004159 (Apollo 16 deep core): tritium 430 +/- 25 dpm/kg at 0 to 1.5 cm.
- SRC-227 LISA Pathfinder radiation monitor, arXiv 1711.07427: proton flux above 70 MeV of 0.47 per cm2 sr s at phi 400.
- SRC-228 IAEA EXFOR entry 22707: 16O(n,X)3H cross sections up to 39 MeV, largest 13.5 mb.
- SRC-229 Muirhead, Button-Denby and Smyth, ICES-2020-522: ionic silver at about 400 ug/L proposed for future spacecraft potable water.
- SRC-230 Health Canada, radiological parameters technical document: Be-7 half-life 53.3 days, calculated concentration 5000 Bq/L.
- SRC-231 WHO Guidelines for drinking-water quality, 4th edition with addenda, Annex 6 Table A6.1: tritium 10 000 Bq/L.
- SRC-232 GENIUS background study, arXiv hep-ex/9811040: 14N to 7Be about 9 to 13 mb.
- SRC-233 Polymers 18(1):114 (MDPI 2026): peroxide-cured EPDM gains crosslinks under gamma dose where sulfur-cured EPDM breaks down.
