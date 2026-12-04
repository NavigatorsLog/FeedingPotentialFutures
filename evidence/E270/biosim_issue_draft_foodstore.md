Title: FoodStore keeps a reference to added FoodMatter, which addFoodMatterArray then zeroes

Hi, thank you for BioSim.

In `FoodStore.addFoodMatterMass`, the non-overflow path stores the incoming object (`currentFoodItems.add(pMatter)`). `addFoodMatterArray` then runs `currentFood.mass -= currentAdded` on that same object, so the stored item ends at 0 kg while `currentLevel` still counts it. In my runs a crew could never take food from a store filled by a FoodProcessor (level about 94 kg, 0 kg taken), while a store set with an initial level worked normally.

Storing a copy (`currentFoodItems.add(cloneMatter(pMatter))`) fixed it for me, and the existing tests still pass (5/5).

I may be missing context, so please treat this as a report rather than a certainty.
