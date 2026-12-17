# E-408: automating the three biggest plant-care jobs, and a screen of small changes

AI safety gate not yet passed; human review required (DR-25).

Date 2026-12-16. Decision DR-140. Open item OI-543. Release 2026-12-16-RevFM-E-408.

## Plain-language summary

- **Automating the three biggest jobs helps, but not enough.** Plant care drops from about 85 to about **66 hours a week** (range 36 to 145). The budget left for plant care is 47 hours, so there is still a gap of about 19 hours.
- **The five small changes, if they all hold up, bring it to about 59 hours.** Still about 11 hours over. None of them could be adopted outright: each one has a possible downside that needs a test first.
- **The best cascade found: harvest sweet potato vine tips as greens.** The vines must be trimmed anyway. A NASA-funded Tuskegee test found the tips gave about 100 g of greens per plant with no significant loss of the roots. On this plan, that is about **5.7 kg of greens a week, about the same as all the kale (5.5 kg)**. So the kale trays could go, freeing their room for staples, and a chore turns into food. The catch: a field trial in Washington found that taking every tip cut the root harvest by 37 to 54%. That has to be tested before it is trusted.
- **I found a mistake in my own baseline.** E-407 timed every job by hand, but the design already has a harvest robot cell (D-410) that harvests, washes and reseeds trays. Crediting it does not rescue the budget, though: watching and looking after that robot is assumed to cost about 21 hours a week (E-132), which cancels most of what it saves. On that basis the total is about 60 hours. **The single largest unknown is now how much crew time the robot cell really needs.** It has never been measured.
- **Drawings updated (Rev FM):** the automatic salt dissolver on D-302, the straw cutter and room cameras on D-410, with HOLD 169 for sizing them.

## Decision (DR-140)

Christopher, 2026-12-16 22:16: "Let's try automating the three biggest jobs. I think it's important to look for the small changes/removals/additions as well though. Sometimes small changes can provide cascading positive impacts. While it's fair to remember that could go either way, I think looking for those cascading correction opportunities could help. Consider it"

## Method

Preregistered (prereg_E408.md) and frozen (FROZEN_E408.txt) before running; E-407's frozen task model reused unchanged; every input sourced (DR-136 check PASS).

- **A1, daily check:** cameras and telemetry reviewed from a screen, as EDEN ISS's remote team did (about 0.7 h a week for its greenhouse, SRC-88), scaled to four rooms, plus one walk-through a week [CL].
- **A2, nutrient stock:** an automatic dry-salt dissolver and injector (SRC-207, SRC-208). 15 to 40% of the hand time stays for loading salts, cleaning the filter and a weekly hand EC cross-check [CL]. The cross-check stays because EDEN ISS saw a failed sensor overdose its nutrient solution (SRC-88).
- **A3, wheat straw:** a tray cutter of the kind used for wheatgrass, which cut tray time from 2 minutes to 3 seconds (SRC-209). 20 to 50% of the hand time stays for loading trays and lifting root mats [CL].
- **Upkeep:** maintenance after automation is multiplied by 1.0 to 1.5, because automation adds its own maintenance (E-016, from SRC-88).
- **Small-change screen:** each candidate's saving from the model, and its knock-ons, good and bad. The rule was fixed in advance: adopt only if it saves at least 0.5 h a week and no knock-on contradicts a record; mark CHECK if a knock-on is uncertain; reject if it contradicts a record.

## Results

| Check | Result | Verdict |
|---|---|---|
| C1 control: E-407 reproduced | 84.8 h | PASS |
| R1 three automations, low / central / high | 48.9 to 35.6; **84.8 to 66.2**; 165.8 to 145.0 h a week | FAIL (66.2 > 47.4) |
| R1 the three lines after (central) | daily check 17.6 to 12.8; nutrient 15.3 to 4.8; wheat straw 9.1 to 3.2 h | |
| R2 screen (central saving, verdict) | wheat seed mats 4.4 h CHECK; sweet potato tips 0.9 h CHECK; kale single harvest 0.5 h CHECK; pepper not pruned 0.6 h CHECK; direct seeding 1.4 h CHECK; tray washer adds 0.5 h (missing task) | |
| R3 totals, central | automation + washer 66.7; + adopted 66.7 (none adopted); + all CHECK items 58.8 h | FAIL nominal and conservative |
| R4 decoy (skip all checks, "saves" 12.8 h) | REJECTED: it removes fault detection that E-035 and E-406 rely on | PASS |

**The small-change screen, with its knock-ons:**

| Change | Saves (central) | Good knock-ons | Bad knock-ons |
|---|---|---|---|
| Wheat on pre-seeded mats | 4.4 h | even stand | mat mass from Earth (not sized); mat material goes to the residue loop |
| Sweet potato tips as greens | 0.9 h, plus 5.7 kg greens a week | chore becomes food; could replace all kale trays and free their area | root yield: -12% (not significant, hydroponic) to -54% (field) |
| Kale harvested once, not four times | 0.5 h | fewer handlings | yield per tray may fall (no source) |
| Pepper not pruned | 0.6 h | less handling | yield effect unknown |
| Sow straight into the final tray | 1.4 h | no transplanting | seedlings occupy growth trays longer (less food per m2) |
| Automatic tray washer | adds 0.5 h | counts a missing job honestly | washer mass, water, power; **the robot cell already has a wash station (D-410)** |

## Post hoc (after results, not preregistered)

- **Largest lines left after automation (central):** daily check 12.8 h, cleaning 8.7 h, sweet potato pruning 6.5 h, wheat sowing 6.3 h, nutrient 4.8 h, wheat harvest 4.4 h. Maintenance is now 47% of the total.
- **Crediting the existing robot cell** (it harvests, washes and reseeds; E-132, D-410) in place of hand times for harvest, residue and sowing: central about **60.5 h** (37 to 126), of which robot watching is 21 h. That 21 h is an assumption from E-132 (0.75 h per room per day), and E-132 itself said measuring it is the most valuable next test.
- **Correction to E-407.** E-407 said it gave no credit for the tuber drum or tray train. It also gave no credit for the harvest cell's harvesting, washing and reseeding, which E-407's limits should have named. The two estimates (about 66 h without the cell, about 60 h with it) land close together, because the robot watching cancels most of the saving.

## What it means

- Option A is worth doing; it is the largest single cut found (about 19 h central). On its own it does not close the gap.
- The remaining gap (about 11 to 19 h) sits mainly in robot watching, cleaning and the remaining daily check. All three are guesses scaled from other places, not measurements of this design.
- The sweet potato tip harvest is the clearest cascade. It changes a cost into food and could remove a whole crop's handling. The yield risk could go either way, so it needs a grow test first.

## Limits

Maturity 1. Automation residual shares, the camera review scaling and the small-change savings are Claude's choices [CL]. Hardware for the dissolver, cameras and cutter is not sized (HOLD 169).

## Follow-up

- **OI-544 (new):** size the salt dissolver, room cameras and straw cutter (HOLD 169), and test the CHECK candidates; first the sweet potato tip harvest (root yield with and without biweekly tips, on the bench).
- **OI-543 (continues):** measure robot-cell watching time and greenhouse cleaning time; these now decide whether REQ-007 can be met.

## Files

prereg_E408.md, inputs_E408.json, run_E408.py, FROZEN_E408.txt, results_E408.json; post hoc: posthoc_lines_E408.py/.json, posthoc_cell_E408.py/.json. Drawings Rev FM (D-302, D-410).

## Sources

- SRC-88 Zeidler et al. 2021 (EDEN ISS crew time; remote housekeeping 21.75 CM-h in 30 weeks; sensor failure overdose).
- SRC-207 Netafim NutriSolve fertilizer dissolving system (less labor; only the filter needs cleaning, daily or as needed).
- SRC-208 Hydrobuilder fertigation guide (manual fertigation 30 to 60 min a day per room).
- SRC-209 Hamill MicroGreens Harvester (wheatgrass among its crops; 2 min by hand to 3 s per tray).
- SRC-210 Tuskegee/NASA, biweekly shoot tip harvests of hydroponic Georgia Jet sweet potato (NTRS 19910018751).
- SRC-211 Washington State University, sweetpotato greens trial (root yield 37 to 54% lower with all tips taken every 2 weeks).
- E-016, E-035, E-132, E-406, E-407; D-302, D-410.
