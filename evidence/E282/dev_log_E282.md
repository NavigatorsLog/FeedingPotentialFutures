# E-282 development log

AI safety gate not passed; human review required (DR-25).

1. Calorie measure added (crew caloriesConsumed summed hourly). A first dev run (A1, 60 days) gave a 69.6% "grown calorie share" with only lettuce harvested, which is impossible.
2. Daily check: on Earth food alone, 16.4 kg/d eaten registers 54,257 kcal/d, which is 3,300 kcal/kg.
3. Source: the SimulationInitializer creates each FoodStore with getCropType(node); the schema (etc/schema/simulation/Food.xsd) defaults cropType to WHEAT; FoodStore.calculateCaloriesSingular gives WHEAT 3,300 kcal/kg. C-271's "1,000 kcal/kg for untyped food" applies only to UNKNOWN_PLANT, which the loader never produces for a store.
4. Consequence: since E-277, Earth food entered as kg x 4.723 (15,700 kg) held 51.8 million kcal, against the design's 15.70 million. C-271's open note (OI-90: 16.4 kg/d below the expected energy) is explained, because 16.4 kg x 3,300 = 54,120 kcal = 3,608 per person.
5. Fix: enter Earth food as kcal / 3,300 (4,757.6 kg), typed WHEAT explicitly (v0.6.4). Dev 10 days: store 4,741 to 4,594 kg, calorie share 0.25%, intake 3,617 kcal per person per day.
6. Also found: BioSim crew intake (~3,617 kcal per person per day) is above the design demand (3,134). Not changed; reported.
7. Preregistration frozen; six confirmatory runs launched.
