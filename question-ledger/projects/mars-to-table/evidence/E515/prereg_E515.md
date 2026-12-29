# E-515: does each grown food come in when the menu needs it, or does a good calorie total hide a shortage?
Written 2026-12-29, before the calculation is run. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices.

**Why:** outside AI review R-12, item A-009: "A positive calorie balance can conceal a shortage of a particular food." A search of the catalog found crop totals set against the menu (E-215, E-213) and weekly sowing (C-166, C-249), and no check food by food and sol by sol.

**Instrument:** the 14-sol plan and grams per serving of the 36 dishes on the bigger crop plan (E-372, `p10p/model.json`), 15 people; the P10 daily harvest per person (white potato 495.6, sweet potato 397.38, wheat 245.75, mushroom 70.98, pepper 39, lettuce 25.7, kale 15, dry bean 18, peanut 12 g; E-213 option O1). Each crop is picked every N sols as one batch of N daily shares. Food is eaten oldest first. All starting days of the picking week are tried. White flour is counted as wheat at 75% extraction (recipe model). [CL]

**Seen before freezing, disclosed:** the menu's grams per sol for each crop (printed while finding the data). The averages are within about 1% of the harvest, so the balance rule below is expected to pass without room to spare.

**Decision rules**
- R1 Balance: over 14 sols the harvest of each crop covers at least 99% of what the menu uses.
- R2 Freshness: picking once every 7 sols, with the smallest starting stock that keeps every meal supplied, no lettuce, kale, pepper or mushroom is eaten later than the LOW end of its published storage life. Low and high ends, days: lettuce 7 and 21, kale 10 and 14, pepper 7 (ripe) and 21, mushroom 3 and 10.
- R3 If R2 fails for a crop, the longest picking interval of 7, 4, 3, 2 or 1 sols that passes is adopted as a picking rule for that crop [CL].
- R4 Loss: repeat R1 with 5% and 10% of each crop lost after harvest [CL]. Any loss that breaks R1 is reported as a gap.
- R5 Reported, no pass mark: dishes that cannot be made before the first harvest if planting starts on arrival (first harvests at 28, 85, 90, 104 and 132 days); dishes hit when one week's picking of one crop is lost.
**Controls:** C1 a flat menu picked daily must give food no older than 1 sol. Decoy D1: lettuce picked every 28 sols must fail R2.
**Prediction:** R1 passes; R2 fails for mushroom and passes for kale; R4 fails at 5% for every crop, because the menu was solved to use the whole harvest.
**Limits known now:** storage lives are for Earth cold rooms at 0 to 10 degC, read from extension tables by extract; the galley cold store is set at 1 to 4 degC, colder than pepper likes; a sol is treated as a day.
