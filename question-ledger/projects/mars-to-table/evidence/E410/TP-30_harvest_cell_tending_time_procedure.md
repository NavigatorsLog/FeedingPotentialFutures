# TP-30: measuring how much crew time the harvest robot cell needs

AI safety gate not yet passed; human review required (DR-25). Written under DR-141 (option A first) after E-409 found no published measured tending times for handling or harvest robots (NOT SHOWN). Frozen before any hardware exists; hash in FROZEN_TP30.txt. [CL] marks Claude's choices.

## Plain-language summary
- E-132 assumed the crew spend 0.75 hours per room per day watching, cleaning and maintaining the harvest robot cell. Over four rooms that is 21 hours a week, now the largest single line in the crew-time budget (E-408).
- Nobody publishes a measured number for this kind of machine (E-409). So it has to be measured on a working demonstrator of the cell.
- This procedure fixes, before anything is built, what counts as tending time, how it is logged, what result counts as a pass, and what the comparison is.
- **Cost:** not estimated. A demonstrator (DV-189) costs money and needs Christopher's approval under the zero-cash mandate. Nothing here approves spending.

## What is measured (the instrument)
Every minute a person spends on the cell is logged in one of four fixed categories, the same ones for the whole test:

| Category | Counts | Does not count |
|---|---|---|
| S. Supervision | watching the cell's screen or camera feed on purpose; answering an alarm; recovering a stop (jam, dropped tray, failed pick, lost position); restarting software | passive glances while doing other work |
| C. Cell cleaning | cleaning the cell's grippers, cutter, wash station, drum, rails and floor zone | cleaning the growth room, trays on their racks or the crop |
| M. Maintenance | scheduled service (lubrication, blade or filter change, calibration); repairs; waiting time while a repair is done | design changes to the demonstrator |
| L. Loading | putting in or taking out anything the cell cannot move itself (crates, bins, seed, wash supplies) | |

- **How logged:** the operator logs start and stop of each event on a tablet form with the category and a cause code. A fixed overhead camera records the cell zone continuously.
- **Check on the log [CL]:** an auditor who is not the operator reviews a randomly drawn 20% of operating days from the video and logs every person-in-zone minute independently. Reported: the share of video minutes that appear in the operator's log. If less than 90% of audited minutes are logged, the operator's log for that week is replaced by the video audit for every day of that week.
- **Why split categories:** E-409 found that E-132's "supervision and cleaning" share may overlap the greenhouse cleaning already counted in E-407 (8.7 h a week). Logging cell cleaning separately settles that.

## Test article and setting
- A demonstrator of the D-410 cell: gantry, tray handling, at least the harvest and wash stations, running on real crop trays.
- Tray rate: the E-132 rate of 2.2 to 2.9 trays per room per day, at the rate for one room [CL]. If it serves more rooms' worth, results are scaled per tray, and the per-tray rate is reported.
- Crops: those the demonstrator can handle. Each crop's share of the test days is reported; the result is reported per crop and pooled.
- **Operating day:** one day of scheduled operation (the independent unit for the rate). Days are consecutive and none may be dropped after the fact; a day with a fault counts in full.

## Fair comparison (control)
- **Hand baseline [CL]:** on 4 days drawn at random from the test calendar, the same trays are worked by hand with the cell switched off, and the hand time is logged in the same way. This checks that the trays and crops in the test are typical: the hand time per tray must be within E-407's low-to-high range for that crop, or the test calendar is reported as untypical.
- **Planted faults (decoy):** on 6 days drawn at random and kept from the operator, the test director plants a known fault (a tray placed out of position, a blocked wash nozzle, a dull blade). Each must appear in the log with its recovery time. A planted fault missing from the log voids that week's log in favour of the video audit, as above.

## Length and the decision rule (fixed now)
- **Length:** 28 operating days after a shakedown of up to 14 days. The shakedown is reported in full but does not count, and nothing in this procedure may change after it; if anything changes, the 28 days restart.
- **Result:** mean crew minutes per operating day for each category and in total, with a 90% interval from resampling whole days (bootstrap, 10,000 draws) [CL].
- **Verdicts, per room-equivalent per day (total of S, C, M and L):**
  - **E-132 SUPPORTED** if the 90% upper bound is at or below 1.5 h (E-132's high) and the mean is at or below 0.75 h;
  - **E-132 LOW** if the 90% lower bound is above 1.5 h;
  - **E-132 HIGH** if the 90% upper bound is below 0.4 h;
  - **WITHIN RANGE** otherwise, with the side of 0.75 h reported.
- **Budget check:** the measured total, scaled to four rooms and with cell cleaning (C) kept apart from E-407's greenhouse cleaning, is put into the E-408 cell case. Reported as fitting or not fitting the 47.4 h allowance. Reported whichever way it lands.
- **Extension:** if the verdict is WITHIN RANGE and the budget check is undecided because the interval straddles the allowance, 14 more operating days are run once. No other extension.

## People (minimum three)
| Role | Does | Must not |
|---|---|---|
| Operator | runs and tends the cell; logs every event | see the planted-fault schedule |
| Test director | draws the random days; plants faults; runs the hand baseline | operate the cell on test days |
| Auditor | logs video minutes for the drawn audit days | see the operator's log for a day before logging it |

## Maturity
- One campaign gives maturity 2 at most (one measured look).
- "Measured" may be used for the tending time only after a second campaign with a different operator and at least one more crop gives a verdict in the same band.

## What it does not cover
- Low gravity and pressure: the Earth demonstrator measures tending in ordinary gravity and air. E-132 found the Moon drum 2.46 times slower; any gravity effect on stops and cleaning is a separate question.
- Long-term wear past the 28 days: the maintenance rate is the 28-day rate, labelled as such.

## Gate
TP-30 cannot start until a demonstrator exists (DV-189). Building one is a spending decision for Christopher.
