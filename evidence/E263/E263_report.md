# E-263 report: where does the water go?

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04. Preregistered before running: prereg_E263.md (cd96e41b). Frozen: run_e263.py (3178c3c1); model v0.3.0 as frozen in E-262 (config.py 4fbfd6fa).

**Verdict: SINK FOUND (mechanism corrected in addendum A). About 60% of the water lost before the drinking water ran out was never reported as any flow, and it is drawn by the crops.** ~~Their transpired water is then deleted, because BioSim drops anything added to a full store.~~ Corrected: it fills BioSim's fixed crop-shelf water reservoirs (50 L per m2, about 17,000 L for 340 m2), more water than the model starts with.

## Plain-language summary

- **The planted leak checks out.** The test leak showed up at exactly the 10 litres an hour it was set to, so the accounting works.
- **The books.** The dirty-water store balanced exactly. Drinking water and grey water each lost about the same amount that no reported flow explains: by day 30, about 2,500 and 2,060 litres.
- **Who takes it.** The only module drawing equally from both is the crop system, which is set up with identical connections to each. BioSim also under-reports the crops' uptake.
- ~~**Where it goes.** The crops breathe that water out into the growth-room air. BioSim's store code adds only up to a fixed capacity and records the rest as "overflow", which simply disappears (BioSim Store.add). The growth-room vapour sat at its cap (about 11 litres, 1.6% of the air) the whole time. The dehumidifier only acts above 52% vapour, so it never ran.~~ (withdrawn, addendum A)
- ~~**So in this model the crops destroy water.** The real design condenses transpired water and reuses it (planning value 98% recovery).~~ (withdrawn, addendum A)
- ~~**Next (E-264).** Send the crops' transpiration to a separate condensate space. With almost no other gas in it, the vapour share is high from the start, so BioSim's own dehumidifier can return the water to the dirty-water store. This uses standard BioSim modules only.~~ (withdrawn, addendum A)

## Results (days 0 to 30, before drinking water ran out on day 31)

| Term | Litres per day (average) |
|---|---|
| Unexplained loss from drinking water | about 83 |
| Unexplained loss from grey water | about 69 |
| Planted leak (control) | 240.0 (exactly 10.0 L/h on every checked day) |
| Crop uptake as BioSim reports it | 22.6 from drinking water plus 18.1 from grey water |
| Oxygen generator (water split into O2 and H2, a real use) | 13.5 |
| Crew intake minus their dirty and grey water | about 1.5 |
| Water processor (in = out) | 0 loss |
| Habitat air vapour gain | about 6 |
| Dirty-water store | balanced exactly (residual 0.0) |

- **Unexplained share of the loss** (not counting the planted leak): about 4,560 of about 7,650 litres over 30 days, roughly 60%. That clears the preregistered 50% bar for "found".
- ~~**Mechanism:** confirmed in BioSim's source. Plant.java adds transpired water to the growth-room vapour store; Store.add keeps only up to capacity and counts the rest as overflow.~~ (withdrawn, addendum A)

## Deviations
- **The planted leak was too large.** At 240 L/d it drained drinking water faster than everything else, so drinking water ran out on day 31 instead of about day 56. The analysis window was therefore cut from days 0 to 54 to days 0 to 30. The leak still served as a control (exactly 10.0 L/h); only the window changed.
- **Per-store books added after the run.** The per-store closure check (which separated drinking, grey and dirty water) was added after the run, as a way of reading the same trace.

## Limits
- One run, 60 days, the old P9 model.
- ~~The over-capacity water is inferred from the source code and the flat vapour level; BioSim does not report the overflow amount for room air.~~ (withdrawn, addendum A)


## Addendum A (2026-12-04, written the same morning, after reading more of BioSim's source)

The mechanism in the first version of this report was wrong, and it is struck through above.

- **No overflow.** BioSim's room-air gas stores are built with unlimited capacity (EnvironmentStore passes Float.MAX_VALUE), so nothing is dropped as overflow.
- **The real sink: crop shelf reservoirs.**
  - Each crop shelf keeps a water reservoir sized at a fixed 50 litres per square metre of crop area (Shelf.java, waterNeededPerMeterSquared = 50).
  - Each shelf tops it up every hour from grey water first, then drinking water.
  - The P9 model grows 339.9 m2, so the shelves want to hold about 17,000 litres. The model starts with 15,000 litres of water in all.
  - Crops start in weekly batches, so new shelves keep coming online and filling for about the first 19 weeks: roughly 130 L/day, against about 150 L/day unexplained in this trace.
  - The crops do not destroy the water. They lock it up, and the crew run dry.
- **Why the vapour stayed flat.** The crops were CO2-starved for much of the run (growth-room CO2 at times near zero, E-262), so they transpired little.
- **Inferred, not observed.** BioSim does not report shelf water levels through its interface (the shelf record lists plant type, area and CO2 only), so the reservoir fill comes from the code and the arithmetic, not from a reading.
- **Effect on the verdict.** SINK FOUND stands, because the unexplained loss is still drawn by the crops and still clears the 50% bar. Only the mechanism changes.
- **What the next test changes.** Instead of a condensate space, the model has to start with enough water for the crop reservoirs plus the crew's working inventory. The size comes from the design's water inventory where one is stated, or from BioSim's 50 L per m2 where not. E-264 is designed on that basis.
