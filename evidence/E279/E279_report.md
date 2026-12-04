# E-279 report: where the arrival water goes, mission days 0 to 60

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04. Preregistration prereg_E279.md (5d349c23), frozen before the runs with the runner and model (FROZEN_HASHES_E279.txt).

**Verdict: DRAIN FOUND, as preregistered.**
- **The crops are the largest pathway in all three runs:** 90 to 95% of the water to explain over the first 60 days.
- **Within the crops, most of the loss is water carried out in harvested plants that BioSim's food chain never returns.** That is about 6,500 L in 60 days, roughly 110 L a day.

## In plain words
- **The growth rooms take about 33,000 litres in 60 days.** Most of it comes back: the plants breathe out about 25,400 litres and the condensate loop returns 99.8% of that.
- **What does not come back is the water inside the harvested crops,** about 7,000 litres in 60 days. The food processor returns only about 460 litres. The crew get a few hundred litres back through the food they eat. The rest, about 6,500 litres, vanishes in the model's food chain.
- **A smaller part,** about 800 to 2,700 litres, is taken up by the plants and never counted anywhere.
- **The crew themselves are not the drain.** They give back slightly more than they drink, thanks to water in food.
- **The oxygen maker uses 800 to 1,440 litres,** smaller than the crops.

## Ledger, mission days 0 to 60 (litres)
| Term | r1 | r2 | r3 |
|---|---|---|---|
| Potable + grey at arrival | 4,121 | 4,124 | 7,513 |
| Fall in potable + grey | 4,118 | 4,122 | 6,372 |
| Make-up water added | 3,588 | 3,588 | 3,588 |
| **Water to explain** | **7,706** | **7,710** | **9,960** |
| Crops (shelf draw minus condensate and processor return) | 7,310 | 7,313 | 8,919 |
| Crew (drink minus grey, dirty and recovered vapour returned) | −406 | −406 | −399 |
| O2 maker (potable in) | 802 | 803 | 1,440 |
| Water processor (in minus out) | 0 | 0 | 0 |
| Dirty and condensate store build-up | 0 | 0 | 0 |
| Pathways sum | 7,706 | 7,710 | 9,961 |
| **Crops share** | **94.9%** | **94.8%** | **89.6%** |

**Inside the crops (r1):**
- Shelf draw 33,177 L; plants took up 35,342 L; shelf level −2,165 L.
- Transpired 25,455 L, of which condensate returned 25,410 L.
- Harvest water 6,995 L, of which the processor returned 457 L, so **6,538 L was not returned**.
- Uptake − transpiration − harvest water − plant water rise = 2,685 L, which is uncounted.
- Runs r2 and r3 match: harvest water 6,992 and 6,994 L; processor return 457 and 463 L; uncounted 2,549 and 792 L.

## Either way
- **Three runs,** and the sanity check holds: pathways equal the water to explain within 1 L.
- **The model:** E-278's setup, with make-up water and precursor CO2 as allowances.
- **Not yet traced: where the harvested-plant water goes inside BioSim.** BioSim's FoodProcessor returns only the inedible part's water. Whether the edible part's water is carried into food the crew never fully use, or dropped, is the next question. The crew's net return (about 400 L) is far smaller than 6,500 L.
- **Earlier record.** This is the same sink family as C-277 (E-052 A2: food processor water output zero) and OI-92.

## Next [CL]
- **E-280: trace and fix the food-chain water.**
  - Log the processor's biomass in, food out with its water content, the inedible water returned and the dry waste.
  - Test returning all non-food water from harvested biomass, as the design does through residue processing (E-161 family).
  - One change, three runs, against these three.


## Addendum, 2026-12-04 (E-280)
The 6,538 L "not returned" was not lost inside the food processor or the food chain. BioSim passed on at most 9.7 kg of each shelf harvest to the biomass store and dropped the rest with its water (1,000 kg/h divided by 103 shelves). E-280 raised that rate: every kilogram arrived, and the drinking-water low point went from 0 to 20 L up to 8,800 to 11,700 L. My wording "the food chain never returns" pointed at the wrong place; the loss happens at the hand-off from shelf to store.
