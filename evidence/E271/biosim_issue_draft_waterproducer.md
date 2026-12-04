Title: SimulationInitializer ignores waterProducer, so FoodProcessor water goes nowhere

Hi, thank you for BioSim.

`etc/schema/simulation/Food.xsd` requires a `waterProducer` on FoodProcessor, but `SimulationInitializer.configureSimBioModule` has no `waterProducer` case, so the element is skipped and the processor's water output has no stores. In my runs the water in processed biomass was discarded (about 1,600 L over a 513-day, 15-crew scenario).

Adding a case like `greyWaterProducer` but with `WaterProducer` / `WaterStore` (calling `setWaterOutputs`) connected it for me, and the existing tests still pass (5/5).

I may be missing context, so please treat this as a report rather than a certainty.
