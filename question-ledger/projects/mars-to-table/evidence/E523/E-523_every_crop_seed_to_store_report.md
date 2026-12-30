# E-523: every crop from seed to store, starting with the shelf nobody could reach
2026-12-29. AI safety gate not yet passed; human review required (DR-25). Desk work and a computer model only. [CL] marks Claude's choices.

Christopher asked: how do the crew or the robot reach the plants on the third shelf, level with the ducts? What is the process for potatoes? Run through the steps for everything we grow.

## In plain words
- **Nobody reaches the third shelf. The plants come to us.** Until today that was only half true: a lift stood at the end of each row, but nothing on any drawing moved a tray along the shelf to it. That was 256 of 1,023 trays, and E-519 had missed it.
- **Now the eight trays in a row are hooked together like railway cars.** A small drive on the lift draws the row forward one place, and the lift brings the front tray down.
- **All eight old trays must come out before a new one goes in,** or the new one would be the next to come out. Seven new trays need somewhere to wait, and each room has exactly seven other lifts.
- **Sweet potatoes move off the top shelf.** Their vines are trimmed by hand. Beans and more peanuts take their place. The number of trays of each crop stays the same.
- **A potato tray is too heavy when it is wet.** Turning the water off about two days early fixes that.
- **Three machines were missing:** a drying cabinet, a small thresher and a cool root store. They still need a place in the commons.

## Part A: moving the top row
| Option | Added weight | Verdict |
|---|---|---|
| A1 powered chain under every row | 778 kg | Fails: motors 2.7 m up |
| A2 tilted shelf (decoy) | 0 | Fails, as it must: the whole row would run, and nothing goes back up |
| A3 shuttle that drives under the trays | 218 kg | Fails: a stuck one can only be fetched by climbing |
| **A4 hooked trays, drive on the lift [CL]** | **237 kg** | **Passes, adopted** |
| A5 crew on a platform (control) | 0 | Fails, as it must (E-127) |

- **Pull:** 392 N on Earth, 148 N on Mars, 65 N on the Moon for eight trays of 20 kg at friction 0.25. If the runners are dirty (0.5), 785 N on Earth. The drive gives 1,000 N and stops at 800.
- **Time:** 27 minutes of lift and robot moves to empty and refill a row, about once every one to two weeks for each room.
- **If a hook breaks:** an empty tray pushed in hooks on to the stranded row. Nobody climbs.
- **Water:** each place has its own drip, and trays drain into an open gutter, so nothing is unplugged. Moving-gutter farms and a 1984 patent work this way (SRC-411, SRC-414).

## What the 3D model caught (amendment A1)
- The robot's fork could pick a tray up from a lift but not let go of it, and at the two lifts beside the drum the arm would have cut 35 mm into the drum's frame. E-519 had tested only the lifts by the wash station.
- The robot now holds a tray by its side wall, with its arm standing in the walking lane. Every lift has a lane next to it.
- Tested at all 8 lifts and both shelves, with and without a tray: it touches nothing but leaves. Through the whole round no moving lift comes closer than 73 mm to it.
- All 1,023 trays can come out, this time with the way along the top shelf included.

## Part B: what may stand on the top shelf
Only crops that keep well and need no hands on them between planting and harvest: white potato, wheat, peanut and dry bean. Room G2 changes from 5 rows of sweet potato, 2 of bean and 1 of peanut to 6 of bean and 2 of peanut.

## Part C: the eight crops
The steps, each with its record, are in `crop_steps.json`, on the harvest page of the site and in short on sheet D-413. Of 58 steps 20 were on a sheet, 9 were written down but drawn nowhere, and 29 were settled today.

**Potatoes, for example:** one small tuber goes in on clay granules. 132 days. Water off two days early. The lift or a crew member brings the tray. The robot weighs it, sets it on the cutting table, cuts the tops, then tips it into the drum: 5 minutes on Earth, 8 on Mars, 12 on the Moon. Scuffed ones are eaten first. The rest heal their skins for 10 to 14 days in the dark at 14 °C and stay there.

| Rule | Result |
|---|---|
| S1 no step missing without a named fix | **Passes** now. Before today it failed: no drying, threshing, curing or root store, no way to start potatoes or sweet potatoes, nothing to move the top row |
| S2 no tray over 20 kg when lifted | Wet potato tray 20.3 to 22.6 kg: **fails**. After two days without water 17.6 to 19.9 kg: passes, by only 0.1 kg at worst |
| S3 stores match the crop | Passes: 13 to 15.6 °C suits both healing potatoes and stored sweet potatoes, so one store at 14 °C does for both |
| S4 peanuts dry within 3 days | Passes on paper: into the cabinet the same day |
| S5 crew time added, not hidden | 2.4 to 8.9 hours a week more (middle 4.4). All guesses |

- **Drying:** about 4.2 kg of water a day, nearly all from wheat; 0.2 to 0.4 kW on average. Room air alone would leave wheat near 14% water, too close to the 13% limit.
- **Seed:** wheat gives back 47 g a day, 1.4% of the harvest. Potatoes need 1.6 small tubers a day and about 143 resting. Sweet potatoes start from the vines cut the same day. Lettuce and kale seed comes from Earth.
- **Pollen:** the seed crops pollinate themselves; peppers want a shake.

My prediction was that at least three steps would be missing. It was five.

## What this does not show
- Nothing is built. Friction, hook strength, jams, splashing in low gravity and leaves tangled between trays need a bench test (OI-616).
- The new machines add about 0.44 t with the hooks and drives, and have no place, wiring or dust protection yet. Grain dust in air this rich in oxygen is a fire hazard (OI-615).
- Curing, drying and storage figures come from farm guides on Earth at normal air pressure.
- Saved potato tubers can carry disease from crop to crop. Healthy stock is still open (OI-412).
- Handling times, weights of the dryer and root store, and tray friction are my planning values.
