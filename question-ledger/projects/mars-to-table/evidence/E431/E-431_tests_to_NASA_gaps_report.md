# E-431: our test procedures mapped to NASA's 2026 gap IDs (OI-551a)

AI safety gate not yet passed; human review required (DR-25).

**Decision:** DR-159. Christopher, 2026-12-18 16:46: "Map each of our tests to NASA's gap IDs first. We are designing bigger but that doesn't mean we can't scale our more complete larger designs down to meet their more immediate needs. We do need to confirm sunlight dependencies."

**Instrument:**
- prereg_E431.md, mapper_instructions.md, the two packs and compare_E431.py, frozen in FROZEN_E431.txt before any mapping;
- one amendment, made before the second mapping arrived and before any comparison: the crop list now strips NASA's L/M suffixes.

## Plain-language summary
- **The map was made twice, blind, by two separate AI mappers using a rule fixed in advance.**
  - They agreed on 51 of the pairs they listed between them (overlap 0.63, above the 0.5 bar), and gave the same grade to 84% of the pairs both listed.
  - Neither mapped the planted fake test (reading a book aloud).
  - That earns the map maturity 2, two independent looks. It is still AI judgement, not NASA's.
- **34 of our 43 tests speak to at least one NASA gap, touching 19 of NASA's 128 gap items.**
  - The biggest clusters are fire safety (TG-0302, 9 tests), crop agriculture (ULP-9 and DN-056, 9 tests between them), food and nutrition (TG-0305, 5 tests) and water dormancy and recovery (TG-0303, 4 tests).
- **Every crop test is PARTIAL against NASA's crop gaps, never DIRECT.**
  - Our tests run on Earth benches at base pressure. NASA's crop long pole and data gap ask for crops under partial gravity, radiation and the real Moon or Mars environment, inside a working life-support loop.
  - So our tests are the ground step, not the closing step.
  - That fits your scale-down point: the way to turn PARTIAL into DIRECT is a small version of our system flown as a NASA Moon Base utilization payload. The plant production sites with controlled lighting and nutrient delivery that NASA lists for its later phases would be the place.
- **DIRECT matches exist outside crops:**
  - fire tests TP-01, TP-02, TP-11 and TP-17 on fire safety (TG-0302);
  - TP-24 tasting panel on food acceptability (TG-0305);
  - TP-22 Moon dust lock on lunar dust (TG-0801);
  - P5 Mars radiator cleaning robot on Mars dust (TG-0802);
  - P4 transformer radiation qualification on power distribution (TG-0903);
  - TP-09 impact test on micrometeoroid vulnerability (DN-041).
- **9 tests map to nothing NASA lists.** These are TP-05, TP-19, TP-23, TP-27, TP-28, TP-34, P1, P6 and BT-1. They serve our own design: escape masks, timed walks, the Earth twin, our crew-time questions. That is fine; not every test has to answer NASA.
- **30 pairs were listed by only one mapper.** They are kept in the results file as disputed, not counted.

## Consensus map (both mappers listed the pair; the lower grade is kept)
| Test | What it tests | NASA gap items |
|---|---|---|
| TP-12 | Recovered nutrient quality (closes HOLD 146, OI-99) | ULP-10 (partial); DN-056 M (partial); TG-0702 (partial) |
| TP-13 | Coolant drain-down completeness (closes HOLD 147, OI-138) | TG-0301 (partial) |
| TP-14 | Burning dried raw residue with no biogas (closes HOLD 149, OI-99) | TG-0702 (partial) |
| TP-15 | Silver and iodine removal cartridge (closes HOLD 150, OI-99) | TG-0303 (partial) |
| TP-01 | Materials flammability at 56.5 kPa and 37% oxygen (part of OH-01; D-61 | TG-0302 (direct) |
| TP-03 | Flour dust explosibility and limiting oxygen (closes OH-05; D-611) | TG-0302 (partial) |
| TP-04 | Battery cell thermal runaway, no propagation (part of OH-01; SF-41) | TG-0302 (partial) |
| TP-06 | Methane flammable limits at 34% O2 and 56.5 kPa (part of OH-01; SF-43) | TG-0302 (partial) |
| TP-08 | dc arc detection and aluminium joints in cabin air (closes HOLDs 126 a | TG-0903 (partial); TG-0302 (partial) |
| TP-02 | Water mist and smoke eater above 34% O2 (part of OH-01) | TG-0302 (direct) |
| TP-16 | Condensate recovery fraction, measured (closes HOLD 36, OI-84) | DN-056 M (partial); ULP-9 (partial); TG-0303 (partial) |
| TP-17 | Smoke detection at cabin pressure (closes the detector part of HOLD 14 | TG-0302 (direct) |
| TP-07 | Produce microbiology on recycled water (D-611) | ULP-9 (partial); TG-0305 (partial); TG-0303 (partial) |
| TP-10 | Harvest motors, drives and cables run to fault at 37% O2 (closes HOLD | TG-0302 (partial) |
| TP-18 | Timed cooking trial, all dishes (closes HOLD 123, OI-249) | TG-0305 (partial) |
| TP-11 | Moving-machine nonmetals near Moon and Mars gravity (closes the nonmet | TG-0302 (direct) |
| TP-09 | Spine and shell impact (D-611; cannot run until HOLD 60 closes) | DN-041 L (direct); DN-037 L (partial) |
| P2 | Power-free heater burner qualification (closes HOLD 57, OI-144) | TG-0301 (partial) |
| P3 | Vessel proof test and relief (closes HOLD 65, OI-102) | TG-0306 (partial) |
| P4 | Transformer and rectifier radiation qualification (maker; closes the r | TG-0903 (direct); TG-0201 (partial) |
| P5 | Mars radiator cleaning robot in Mars dust (closes HOLD 143, OI-121) | TG-0802 (direct); DN-052 M (partial) |
| P7 | SIS-01 proof test procedure and interval (desk first; closes HOLD 22, | TG-1003 (partial) |
| TP-20 | Crop grow-out yield at base pressure (closes the yield basis of PC-16; | DN-056 M (partial); ULP-9 (partial); TG-0305 (partial) |
| TP-21 | Crop oxygen output at base pressure (PC-19; IR-10) | DN-056 M (partial); ULP-9 (partial) |
| TP-22 | Moon dust lock purge and interlock (PC-05; HOLDs 113, 114; G187) | TG-0801 (direct) |
| TP-24 | Tasting and acceptability panel (PC-17, PC-14) | TG-0305 (direct) |
| TP-25 | Potato glycoalkaloid and lettuce nitrate lab method (REQ-038, G108) | TG-0305 (partial) |
| TP-26 | Moon low-light crop survival and yield (PC-02; E-200 plan v8) | DN-056 M (partial); ULP-9 (partial) |
| TP-29 | TP-29 Nutrient pump stop in the dark: crop tolerance to loss of flow ( | ULP-9 (partial) |
| TP-30 | TP-30: measuring how much crew time the harvest robot cell needs | TG-0501 (partial); TG-1005 (partial) |
| TP-31 | TP-31: does harvesting sweet potato vine tips as greens cost root yiel | DN-056 M (partial); ULP-9 (partial) |
| TP-32 | TP-32: grow tests for four small plant-care changes (wheat seed mats, | DN-056 M (partial); ULP-9 (partial) |
| TP-33 | TP-33: how much worse than the lab is a blanket fitted the way the Moo | TG-0301 (partial) |
| TP-35 | TP-35: tank wall soak test (silver, leaching, growth) | TG-0303 (partial) |

## NASA gap items our tests touch
| ID | Title |
|---|---|
| DN-037 L | Lunar regolith micrometeoroid and ejecta shielding properties |
| DN-041 L | Spacecraft vulnerability to micrometeoroid and debris impacts at lunar velocitie |
| DN-052 M | Martian dust optical and thermal properties |
| DN-056 M | Integration of crops into the physical-chemical architecture of life support sys |
| TG-0201 | Extreme Environment Avionics |
| TG-0301 | Systems to Survive and Operate through Extended Periods of Lunar Shadow |
| TG-0302 | Fire Safety Upgrades for Surviving Exploration Mission Environments |
| TG-0303 | Dormancy Recovery for Habitat Water Storage, Distribution, and Reclamation |
| TG-0305 | Food and Nutrition Capabilities for Long-Duration Missions |
| TG-0306 | Advanced Structures and Materials to Enable Mass-Efficient Habitats |
| TG-0501 | Robotic Inspection, Maintenance, and Repair |
| TG-0702 | Waste Management |
| TG-0801 | Lunar Dust-Tolerant Systems and Dust Mitigation |
| TG-0802 | Mars Dust-Tolerant Systems and Dust Mitigation |
| TG-0903 | Power Management and Distribution between Surface Elements |
| TG-1003 | Integrated System Fault/Anomaly Diagnosis, Decision Support, and Response |
| TG-1005 | Safe Human-Robot Interaction and Teaming |
| ULP-10 | Biological Science for Infrastructure Applications |
| ULP-9 | Crop Plant Agriculture |

## Limits
- The mappers worked from shortened gap texts (about 400 to 800 characters each).
- The decomposition workbooks' use cases were not mapped.
- Our claims were not mapped, only test procedures.
- Agreement between two AI mappers is not NASA's view.
- Maturity 2 for the map's existence and shape, not for any claim that a test closes a NASA gap.
