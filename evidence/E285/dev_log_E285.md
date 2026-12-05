# E-285 development log

AI safety gate not passed; human review required (DR-25).

1. CrewPerson.calculateFoodNeeded: daily need = (a x weight + b x activity factor) kJ / 4.2, with factor = 0.5 x (intensity - 1) + 1 per scheduled activity. Our schedule averages a factor of 1.4167; the crew is age 40, 8 men at 75 kg and 7 women at 65 kg: 3,556 and 3,687 kcal, mean 3,617.2. That matches the 3,617 measured in E-282.
2. The design intake is 3,134.29 kcal per person per day (menu base 3,020 plus EVA; C-246, E-213). Scale = 0.8665.
3. Added m2t.foodScale (food only, default 1.0) to CrewPerson. fix6 jar.
4. Dev (fix6, scale 0.8665, A2, 60 days): intake 4,473 kcal per person-day, not 3,134.
5. Source: FoodConsumerDefinition.getCaloriesFromStore asks each store for the full amountNeeded, not amountNeeded - gatheredResource. When grown food partly covers a meal, Earth food serves a full meal on top. Patched (serving_fix.patch). fix7 jar.
6. Also seen, not patched: FoodStore.takeFoodMatterCalories' first branch sets collectedCalories = pCalories even when an item was pared only by the mass limit. That would under-serve, not over-serve; it is probably rare at our flow limits.
7. Dev (fix7, 60 days, parallel): scale 1.0 gives 3,617.16 (need 3,617.2); scale 0.8665 gives 3,134.27 (need 3,134.29).
8. Preregistration frozen; nine runs launched (arms F, D2, D1).
