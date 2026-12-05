# E-283 development log

AI safety gate not passed; human review required (DR-25).

1. From the E-282 A2 r1 log: edible calories harvested 3.84 million kcal against grown calories eaten after arrival 3.49 million (about 91%, plus 382 kg still in store), so the processor and food store are not the loss.
2. Per crop, mission days 200 to 500: BioSim makes 17 to 36% of the design's calories per day for the main crops (wheat 23%, white potato 23%, sweet potato 17%), and lettuce makes 2.06 times.
3. Lamp power is ample in BioSim units (wheat needs about 1.3 W/m2 at full PPF against roughly 358 W/m2 available per shelf), so light is not the limit.
4. The log has 2,413 deaths, all "from low CO2 at 0.0 days". Age-0 harvests carry 0 kg. Wheat completed 74 mature harvests on 13 shelves in 646 days, about 5.7 per shelf against about 10 possible.
5. Plant.java: a low-CO2 stress buffer (capacity 52 x 400) drains when the plant's running mean CO2 is below 400 ppm. A seedling's mean comes from only a few readings, so a dip at planting kills it (healthCheck draws a random number against an S-curve risk).
6. Growth-room CO2 is below 400 ppm on 118 to 176 daily readings during the mission. The CO2 store falls from about 5,000 mol at arrival to about 30 mol by day 55 and stays there. Before arrival (allowance on) the band holds 100%.
7. Design records: E-019 found crops short of CO2 unless inedible biomass is oxidized; C-273 says the base needs a CO2 source; E-193 keeps a residue route. In the model, the food processor discards the inedible part (its dry-waste output comes out negative), so that carbon never returns.
8. Runner edited so the allowance runs at all hours; mission draw and hourly sub-400 share logged; log counts computed by the same function for E-283 and the E-282 controls. Preregistration frozen; three runs launched.
