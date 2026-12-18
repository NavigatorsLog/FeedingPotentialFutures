# E-421: can the plant-care crew-time gap be closed, and by what? (OI-543, DR-151)

AI safety gate not yet passed; human review required (DR-25).

Date 2026-12-18. Preregistration prereg_E421.md, inputs and script frozen before the run (FROZEN_E421.txt).

## Decision (DR-151)
Christopher, 2026-12-18 11:12: "Lets finish tackling the plant care crew time and then we will get back into the open items"

## Plain-language summary
- **Where it stands today: about 60.5 hours a week** of plant care, counting the three automations and the robot harvest cell, against a budget of 47.4. That is 13 hours over.
- **If every planned test goes well, it comes to 48.6 hours: 1.2 hours over.** "Going well" means:
  - the robot cell needs only E-132's low estimate of looking after (0.4 h per room per day);
  - the surviving small changes pass their grow tests.

  By the rule fixed in advance, that is **not closable by the tests alone, but very close.**
- **Any one of three things closes the last 1.2 hours:**
  - **Camera checks scale with the number of rooms**, not with room size. I had assumed the screen review grows with the geometric mean of rooms and area, about 10.7 times EDEN's. If it grows with the 4 rooms instead (as automatic image flagging would allow), that saves about 6.0 h.
  - **Automation needs less upkeep than assumed.** At E-016's low upkeep factor (1.0 instead of 1.25), that saves about 6.2 h.
  - **Cooking takes about 1.2 h a week less**, a 3.8% cut, which leaves more of the 90-hour budget for plant care.

  The first two are my modelling choices and need evidence before they count. The third is a galley question.
- **The robot cell's break-even:** with the small changes, looking after the cell must take no more than **0.36 h per room per day** (about 22 minutes); without them, 0.28. TP-30 measures exactly this.
- **Two of the small changes save nothing once the robot cell is counted.** Wheat seed mats and kale harvested once both speed up sowing or harvesting, and the cell already does that work. Their TP-32 grow tests (modules W and K) would test changes with no crew-time value. The changes that still count are:
  - sweet potato stuck straight into the tray: 1.4 h;
  - pepper left unpruned: 0.6 h.
- **A correction to E-409:** the "double count" I raised there is not real. E-407's cleaning line is EDEN's greenhouse cleaning scaled by area; E-132's is cleaning the cell. They are different surfaces, so 60.5 h stands. The E-409 lines are struck through and corrected.
- **The conservative budget (9 h a week) cannot be met in any combination** (best 36.4 h).

## Results against the rules
| Check | Result |
|---|---|
| C1 control: E-408 cell case reproduced | 60.5 h: PASS |
| M0 consolidated model, low / central / high (E-132 watching 0.4 / 0.75 / 1.5) | 27.6 / **60.5** / 147.3 h |
| Small changes that survive the cell (central) | seed mats 0; tips replacing kale 0.03; kale once 0; pepper unpruned 0.62; stick straight in 1.39; total 2.04 h |
| **Test path: small changes + watching at 0.4** | **48.64 h, 1.24 h over: NOT CLOSABLE BY TESTS** |
| Break-even watching | 0.356 h per room per day with the small changes; 0.283 without |
| + camera review by rooms (L3) | 42.6 h (fits, 4.8 h spare) |
| + upkeep 1.0 (L4) | 42.5 h (fits) |
| + both | 36.4 h (fits; still over the 9 h conservative budget) |
| Cooking cut needed instead | 1.24 h a week (3.8%) |
| Today's gap as a cooking cut (for scale) | 13.1 h (40%) |

## The biggest hand jobs left (central, after automation and the cell)
| Line | h a week |
|---|---|
| Daily check (screen review plus one walk a week) | 12.8 |
| Greenhouse cleaning | 8.7 |
| Sweet potato pruning | 6.5 |
| Nutrient stock (after the dissolver) | 4.8 |
| Water handling | 4.0 |
| Robot cell watching (E-132 central) | 21.0 |

## Options for Christopher
| Option | What it means |
|---|---|
| A. Measure the two model levers cheaply [CL] | Time the daily camera review per room, and the upkeep of each automated item, during the bench runs already planned (TP-29, TP-31). This turns L3 and L4 from my guesses into measurements at almost no added cost. |
| B. Drop TP-32 modules W and K [CL] | They test changes with no crew-time value once the cell is counted. W could stay only if seed mats were wanted for another reason (even stands, less handling of seed). |
| C. Ask the galley for 1.2 h a week | A 3.8% cooking cut, for example by batch cooking; outside plant care. |
| D. Record the conservative-budget shortfall | No combination meets 9 h a week; REQ-007's conservative case is not met (E-407 option D). |

## Limits
- Maturity 1.
- L3 and L4 are model choices [CL] until measured.
- The test path assumes TP-30 lands at E-132's low end, which is optimistic until measured.
- Sweet potato pruning (6.5 h) has no lever yet. Trimming vines when trays pass through the cell is an idea, not a design.

## Sources
- E-016, E-132, E-407, E-408, E-409; SRC-88, SRC-206 (EDEN ISS crew time).
