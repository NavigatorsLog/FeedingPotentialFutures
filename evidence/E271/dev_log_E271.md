# E-271 development log

- Schema Food.xsd requires waterProducer on FoodProcessor (minOccurs 1); SimulationInitializer.configureSimBioModule has no waterProducer case (switch has no default), so it is silently skipped.
- Fix adds the case (WaterProducer, WaterStore outputs). One-tick check: E-270 build Water producer connections [], fixed build [Grey_Water_Store]. mvn test 5/5.
- Runner adapted from run_e270.py (adds hourly processor water counter, connected outputs only); not run before freezing.
