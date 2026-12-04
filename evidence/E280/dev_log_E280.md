# E-280 development log

AI safety gate not passed; human review required (DR-25).

1. Source read (E-279 follow-up): BiomassProducerDefinition.pushFractionalResourceToBiomassStore caps each shelf's harvest push at min(harvest, maxFlowRate x shelfFraction, desiredFlowRate x shelfFraction), and Shelf.harvest passes shelfFraction = 1/numberOfShelves. Anything above the cap is not stored anywhere, so it is lost.
2. Size from the E-279 L r1 server log: 221 harvests, 87 above 9.7 kg; 15,219 kg harvested, at most 1,433 kg could pass (a 0.906 loss share). Wheat: 49 harvests, mean 238 kg, at most 243 kg passed in total.
3. Earlier record search (catalog): no earlier entry for this limit. The one hit (E-269) was the word "biomassProducer" in a config listing.
4. A first quick check skipped the runner's CO2 controller, so crops died of high CO2 at tick 0. It was not representative and was discarded.
5. A second check used the real runner (75-day precursor, hash check off, MISSION_D 0): 291.02 kg delivered of 291.02 kg harvested, including wheat harvests of 108 and 123 kg. Mechanism confirmed in development only.
6. Preregistration frozen; three confirmatory runs launched.
