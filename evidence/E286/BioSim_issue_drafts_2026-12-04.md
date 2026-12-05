# BioSim issue drafts (for Christopher to post if he chooses)

AI safety gate not passed; human review required (DR-25). Drafted by Claude [CL], 2026-12-04, from experiments E-266 to E-285 on BioSim commit 9a45d55.

Before posting, check the repository's issue list. I could not reach it from my workspace. The FoodStore copy issue duplicates issue 4 in your earlier drafts Doc, and the exp and waterProducer drafts were given to you earlier.

---

## 1. Shelf harvest delivery is capped at flowRate / numberOfShelves; the rest is discarded
**Where:** `BiomassProducerDefinition.pushFractionalResourceToBiomassStore`, called from `Shelf.harvest` with `shelfFraction = 1/numberOfShelves`.

**What happens:** each shelf's harvest is pushed as `min(mass, maxFlowRate * shelfFraction, desiredFlowRate * shelfFraction)`. The remainder, with its water, is not stored anywhere. With a 1,000 kg/h biomass producer and 103 shelves, any harvest above about 9.7 kg was truncated. In our runs that was about 91% of harvested mass.

**Workaround:** a very large biomassProducer rate.

**Suggestion:** deliver the whole harvest at harvest time, or keep the undelivered remainder on the shelf.

## 2. XFRT values look like harvest indices, not the MEC after-tE fraction
**Where:** `Plant.java` multiplies post-tE growth by `getProtectedFractionOfEdibleBiomass()`, which returns each crop's `getFractionOfEdibleBiomass()`.

**What happens:** BioSim uses wheat 0.4, white potato 0.3, sweet potato 0.4, dry bean 0.4, peanut 0.25 and tomato 0.45. NASA BVAD (TP-2015-218570 Rev2, Table 4-112) gives XFRT as 1.00, 1.00, 1.00, 0.97, 0.49 and 0.70. The edible yield comes out about 2.5 times low.

**Effect of the fix:** with the BVAD values, crop calories matched an independent desk estimate.

**Note:** BiomassStore also uses the same static value to estimate water content. We changed only the growth-side method.

## 3. Food consumer asks every store for the full calorie need
**Where:** `FoodConsumerDefinition.getCaloriesFromStore` calls `takeFoodMatterCalories(amountNeeded, ...)` for each store.

**What happens:** if the first store covers part of the need, the next store is asked for the full amount again, so the crew eat more than they need. In our runs that was up to about 40% over.

**Fix we used:** pass `amountNeeded - gatheredResource`. After the fix, intake matched need to within 0.01%.

## 4. FoodStore cropType defaults to WHEAT, so plain stored food counts at 3,300 kcal/kg
**Where:** `Food.xsd` defaults `cropType` to `WHEAT`, and `SimulationInitializer.createFoodStore` uses it.

**What happens:** `calculateCaloriesSingular` has a 1,000 kcal/kg branch for UNKNOWN_PLANT, but a store loaded from config never gets that type.

**Suggestion:** probably intended. A sentence in the docs would help users entering packaged food.

## 5. (smaller) takeFoodMatterCalories sets collectedCalories = pCalories after a mass-only pare
**Where:** the first branch of `FoodStore.takeFoodMatterCalories`.

**What happens:** when an item is cut back only by the mass limit, the loop records the need as fully met. This would under-serve. It was not seen to bind in our runs; flagging it for review only.

## 6. BiomassStore partial take leaves the leftover's water unchanged (water is created)
**Where:** `BiomassStore.takeBioMatterMass`, partial-take branch.

**What happens:** the branch reduces `currentBioMatter.mass` but not its `edibleWaterContent` or `inedibleWaterContent`. Each later partial take is credited with a share of the full original water again. Downstream (FoodProcessor) returns water that was never there, and the inedible dry residue shrinks.

**Fix we used:** subtract the handed-over water from the leftover. After the fix, processor water and residue matched the harvested inedible water and dry matter exactly.

## 7. Incinerator burns a fixed O2 amount regardless of waste; FoodProcessor dry waste is negative
**Where:** `Incinerator.gatherO2` uses `O2_NEEDED_BASE` whether or not waste was received, and CO2 out equals O2 in. `FoodProcessor.createFood` computes dry waste as food minus biomass, which is always negative.

**What happens:** CO2 is made from nothing while real residue never reaches the incinerator.

**Fix we used:** dry waste = biomass - food - returned water, and O2 need = waste received x carbon fraction / 0.012 kg per mol (0.42 in our case).
