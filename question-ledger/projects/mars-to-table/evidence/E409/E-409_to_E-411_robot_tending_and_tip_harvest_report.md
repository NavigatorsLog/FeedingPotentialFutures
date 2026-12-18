# E-409 to E-411: robot-cell tending time (desk check and test procedure) and the sweet potato tip harvest test

AI safety gate not yet passed; human review required (DR-25).

Date 2026-12-17. Decision DR-141. Open items OI-543, OI-544. Release 2026-12-17-RevFM-E-411 (drawings unchanged at Rev FM).

## Plain-language summary
- **Nobody publishes how much crew time a handling or harvest robot really needs.** I searched with fixed queries and a fixed rule written before looking (E-409). Of 11 sources screened, only one gave measured human time for a growing system with handling, the EDEN ISS greenhouse, and it has no robot. The rule needed at least three sources, so the verdict is **NOT SHOWN**. E-132's 21 hours a week is still an unchecked guess.
- ~~**A possible double count turned up.** E-132's guess bundles "supervision and cleaning" together, and E-407 already counts 8.7 hours a week of greenhouse cleaning. If some of that is the same work, the true total is lower: somewhere between about 46.5 and 60.5 hours a week. The 46.5 figure is a bound, not an estimate, and it would only just fit the 47.4-hour budget. Nobody can tell which end is right without measuring.~~ Corrected in E-421 (2026-12-18): E-407's cleaning line is EDEN greenhouse cleaning scaled by area, and E-132's is cleaning the cell, so they cover different surfaces and the overlap is taken as nil; 60.5 h stands.
- **So I wrote the measurement (TP-30, E-410).** It logs robot-cell time in four separate buckets (watching, cell cleaning, maintenance, loading), checks the log against video, and plants hidden faults to catch an incomplete log. The pass rule is fixed now. It needs a working demonstrator of the cell, which costs money.
- **And the sweet potato test (TP-31, E-411).** It uses 12 paired channels, one with ordinary pruning and one with tips harvested every two weeks. Roots are weighed blind, and the rule for adopt, adopt with offset or reject is fixed now. It needs bench space, which costs money.
- Nothing has been built or bought. Both tests wait on your approval of their cost.

## Decision (DR-141)
Christopher, 2026-12-17 06:54: "Do both starting with A"

## E-409: desk check of E-132's robot tending time
Preregistered (prereg_E409.md) and frozen (FROZEN_E409.txt, 14:55 UTC) before any search. The screening table and script were hashed before the run.

| Check | Result | Verdict |
|---|---|---|
| C1 control: reproduce E-132 | 11.2 / 21.0 / 42.0 h a week | PASS |
| D1 decoy (vendor "zero labor" brochure) | excluded as a claim | PASS |
| R1 evidence base (3 or more measured sources, 2 or more system types) | 1 source, 1 type | **NOT SHOWN** |
| R2, R3 | not run, by the rule | |

**Screened and excluded, with the reason:**
- An inspection robot and a forest survey robot: measured, but sensing only, with no handling.
- Farm robot supervision economics (Maritan 2023): model scenarios, not measured.
- A container farm time study (Growcer): measured, but manual, with no separate monitoring hours.
- Two harvest robot field trials (strawberry harvest-aid, Harvey pepper): no human time reported.
- Two harvest robot companies (Four Growers, Harvest CROO): claims only.
- ISS maintenance records: measured, but not a handling system.

**For information only (not a verdict):** EDEN ISS measured about 0.71 h a day of maintenance and remote housekeeping for its 12.5 m2 greenhouse, close to E-132's 0.75. It has no robot, and its maintenance is already counted in E-407's lines, so it cannot stand in for the cell.

~~**Double count (stated in the preregistration):** E-132 does not split supervision from cleaning. If all of its "supervision and cleaning" share duplicated E-407's greenhouse cleaning, the E-408 cell case would fall from 60.5 to 46.5 h a week. Watching the robot is not cleaning, so the true overlap is smaller. TP-30 logs cell cleaning separately to settle it.~~ Corrected in E-421 (2026-12-18): the two cleaning lines cover different surfaces (greenhouse versus cell), so the overlap is taken as nil.

## E-410: TP-30, measuring the cell's tending time
TP-30_harvest_cell_tending_time_procedure.md, frozen (FROZEN_TP30.txt).
- **Instrument:** an event log in four fixed categories (supervision, cell cleaning, maintenance, loading). A blind auditor checks it against video on a random 20% of days. If under 90% of the audited minutes are logged, the video audit replaces the log for that week.
- **Independent unit:** the operating day. 28 days after a shakedown, with no dropped days.
- **Fair comparison:** 4 random hand-baseline days check that the trays are typical. 6 hidden planted faults must all appear in the log.
- **Rule:** mean and 90% interval per room per day against E-132's 0.4 / 0.75 / 1.5 h band, then the budget check against 47.4 h. Reported either way. One 14-day extension only if undecided.
- **Gate:** needs the DV-189 demonstrator, which is a spending decision.

## E-411: TP-31, the sweet potato tip harvest
TP-31_sweet_potato_tip_harvest_procedure.md, frozen (FROZEN_TP31.txt).
- **Comparison:** the design's ordinary pruning against tips harvested every 14 days from day 42 (as in SRC-210), in 12 coin-tossed channel pairs. Each channel has its own tank (TP-29 A1).
- **Primary measure:** storage root dry mass, weighed blind under coded labels. Two planted bags of known mass check the scorer.
- **Rule:**
  - ADOPT if the mean root ratio is at least 0.95, its lower bound is at least 0.90 and tips yield at least 80 g a plant.
  - ADOPT WITH OFFSET if the lower bound is 0.80 to 0.90, and only if the freed kale area covers the loss.
  - REJECT if the mean ratio is below 0.85 or tips yield below 50 g.
  - Otherwise NOT SHOWN, with 6 more pairs planted once.
- **Also logged:** crew minutes per tip harvest (this feeds the crew-time budget) and a simple taste score.
- **Gate:** bench space and cost; it can share TP-29's proposed bench room.

## Limits
- Maturity 1 for E-409 (a desk screen).
- TP-30 and TP-31 are procedures, not results. Their sample sizes, thresholds and audit shares are Claude's choices [CL], listed in inputs_E410.json and inputs_E411.json.
- The search used 8 fixed queries. A source outside them may exist, and the result is NOT SHOWN under this protocol, not "no data exists".

## Follow-up
- **OI-543:** the robot tending time stays unmeasured; TP-30 is how it gets measured.
- **OI-544:** TP-31 is ready for the tip harvest test. The other candidate changes (seed mats, kale single harvest, unpruned pepper, direct seeding) still need procedures.

## Files
E409: prereg_E409.md, FROZEN_E409.txt, inputs_E409.json, screening_E409.json, run_E409.py, results_E409.json. E410: TP-30, FROZEN_TP30.txt, inputs_E410.json. E411: TP-31, FROZEN_TP31.txt, inputs_E411.json.

## Sources
- E-132, E-407, E-408; SRC-88, SRC-206 (EDEN ISS); SRC-210 (NTRS 19910018751, tips biweekly from day 42 in NFT, roots not affected); SRC-211.
- Screened and excluded: arXiv 2404.12785 (AutoInspect), arXiv 2506.20315 (forest robot), Maritan et al. 2023 Smart Agric. Technol. 100110, Growcer research summary, arXiv 2107.13063, arXiv 1706.06203, the Beckhoff Four Growers case study, Harvest CROO, NTRS 20210022903.
