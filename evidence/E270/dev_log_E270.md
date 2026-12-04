# E-270 development log

- Dev (E-269 setup, 90 days): crew food consumer actual flow from Grown_Food_Store 0.0, Earth 995.8 (cumulative); Grown_Food_Store level 93.6 kg.
- Source: FoodStore.addFoodMatterMass adds pMatter itself; FoodStore.addFoodMatterArray then does currentFood.mass -= currentAdded on the same object, zeroing the stored item. Fix: store cloneMatter(pMatter). Built; mvn test 5/5 pass.
- Runner adapted from run_e269.py (adds hourly crew food-mass counter); not run before freezing.
