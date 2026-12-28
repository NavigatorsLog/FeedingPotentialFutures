# E-475: escape times at the drawn room sizes (D-611, D-400, finding F1)

Date 2026-12-28. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Desk model only: nobody has drilled an escape.

## Plain-language summary

- **The drawings gave the crew too much time.** The times on D-611 were worked out for a 1,000 m3 room. The room we drew is 743 m3, and equipment takes up some of that.
- **A 100 mm (4 inch) hole:** 0.9 to 2.9 minutes until the oxygen is too low without a breathing set, not 1.7 to 3.9.
- **A 25 mm (1 inch) hole:** 14 to 46 minutes, not 27 to 62.
- **A 10 mm hole:** 87 to 290 minutes, not 170 to 390.
- **One printed rule is not safe.** D-611 says to leave no later than 3 minutes after the alarm. With a 100 mm hole the air can be gone before then. That line comes off the drawing. What stays is DR-93: leave at the alarm.
- **For the smaller holes, crew have time to get out of the room and shut the hatch.** For a 100 mm hole they may not, even if they move at once.
- **New: the floor and ceiling need openings.** About two thirds of a room's air sits under the floor and above the ceiling. If it can't flow into the room, a 100 mm hole leaves only 0.3 to 0.9 minutes.

This came from the drawing review of 2026-12-21 (finding F1). That review sat in the project folder for a week before Claude logged it.

## New times (minutes to the DR-93 escape floor: 100 mmHg inspired oxygen, 34% O2)

| Hole | One growth room | Commons C1 | Whole base, every hatch open | One spine segment |
|---|---|---|---|---|
| Air volume | 520 to 743 m3 | 488 to 697 m3 | 2,732 to 3,903 m3 | 78 m3 |
| 10 mm | ~~170 to 390~~ 87 to 290 | 82 to 270 | ~~840 to 1,930~~ 460 to 1,500 | 13 to 30 (unchanged) |
| 25 mm | ~~27 to 62~~ 14 to 46 | 13 to 43 | ~~130 to 310~~ 73 to 240 | 2.1 to 4.8 (unchanged) |
| 100 mm | ~~1.7 to 3.9~~ 0.9 to 2.9 | 0.8 to 2.7 | ~~8.4 to 19~~ 4.6 to 15 | 0.1 to 0.3 (unchanged) |

- **Why a range of air volumes:** the larger number is the empty vessel as drawn. The smaller takes off 30% for equipment, the rule used in E-061 and E-062 [CL]. E-084 used 10%. Nobody has measured it.
- **The empty growth room alone:** 120 to 290, 20 to 46 and 1.2 to 2.9 min. With 30% equipment: 87 to 200, 14 to 32 and 0.9 to 2.0 min.
- **The whole-base column only applies with every hatch open.** The design keeps them closed.

**D-400 note 10 (hatch valve open, room and corridor segment emptying together, 100 mm hole):** ~~about 3.8 min~~ 1.0 to 3.2 min. The 3.8 used the escape floor that DR-93 retired.

## Can the crew leave one room in time?

Conservative time to leave: the alarm, 30 s to react, the full 17.5 m room at a slow walk, and 60 s for one hatch. Putting on a breathing set is not included.

| Hole | Time to leave (likely / slow) | Shortest time to the floor | Clears? |
|---|---|---|---|
| Growth room, 10 mm | 4.4 / 10.5 min | 87 min | Yes |
| Growth room, 25 mm | 1.5 / 3.6 min | 14 min | Yes |
| Growth room, 100 mm | 0.9 / 2.3 min | 0.9 min | **No** |
| Commons, 100 mm | 0.9 / 2.3 min | 0.8 min | **No** |
| Spine segment, 10 mm | 1.3 / 3.1 min | 13 min | Yes |
| Spine segment, 25 mm | 0.9 / 2.07 min | 2.09 min | **Only just: about 1 second to spare** |
| Spine segment, 100 mm | 0.8 / 1.9 min | 0.1 min | **No** |

- **Reaction, walking and hatch times are assumptions.** Treat this table as a guide to what to drill, not as proof.
- **The breathing sets hang at the room exits.** In a fast leak the crew has to reach the exit before they can put one on. How long that takes has never been measured.
- **The 23.7 minute walk to the habitat is the fire route.** A 25 mm hole does not leave that long. It doesn't need to if the crew leaves the room and shuts the hatch, because the hatch isolates the leak.

## Rules

| Rule | Result |
|---|---|
| R1 leave one room in time | 10 and 25 mm clear (spine 25 mm by about 1 s); 100 mm does not |
| R2 keep "never later than 3 min" | **Fails.** For a 100 mm hole it needs 5.3 min and has 0.9. For a 25 mm hole in the spine it needs 4.9 and has 2.1. The line is struck |
| R3 time for the habitat walk | 10 mm yes in rooms; 25 and 100 mm no in rooms; spine never. Decides nothing for a leak |
| R4 D-400 note 10 | 1.0 to 3.2 min |
| R5 openings through floor and ceiling | at least 0.045 m2 (about 21 cm square) for each vessel; sealed, a 100 mm hole leaves 0.3 to 0.9 min |

## Checks

| Check | Result |
|---|---|
| C1 old volumes give all nine printed times | Pass, exactly |
| C2 corridor model gives E-134's 5.08 and 3.81 min | Pass: 5.084 and 3.810 |
| C3 second calculation within 3% | Pass: 0.8% at most |
| C4 planted old time is caught | Pass; the clean table is not flagged |

**Not a blind test for every cell.** Claude had already seen the growth room and whole-base times earlier the same day while checking the plan. The commons, corridor, time-to-leave and openings results were not seen first.

**Predictions.** Leaving takes about 2.5 min: partly right (2.3 min at 100 mm, but 3.6 and 10.5 min for smaller holes, because the alarm itself takes longer). 10 and 25 mm clear and 100 mm does not: right. The 3 minute rule fails: right. Corridor 1.0 to 3.2 min: right. Openings under 0.1 m2: right.

**If the volume inside the wall lining is used instead** (about 697 m3, D-400 note 1): 0.8 to 2.7 min at 100 mm and 13 to 43 at 25 mm. The choice of volume matters less than the hole coefficient.

## What is still open

- **OI-573:** what to do in a fast leak. Go straight for the hatch, or reach for a set? It needs a person with medical and safety training, and a drill (DV-162).
- **OI-574:** draw the floor and ceiling openings, and measure how much of the room the equipment fills.
- **D-400 calls the 100 mm hole "the design hole" and D-611 calls it "beyond design".** One of them is wrong (OI-573).

## Maturity

- **The times: 4.** Two calculations, a control that reproduced the printed sheet, and a decoy.
- **The time to leave a room: 1.** It rests on assumed walking, reaction and hatch times.

## Files

prereg_E475.md, inputs_E475.json, run_E475.py, e299_blowdown.py (unchanged, ba9ac623), results_E475.json, FROZEN_E475.txt.
