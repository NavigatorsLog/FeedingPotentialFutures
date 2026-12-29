# E-485: the room tables, worked out again for the refitted crop plan

Date 2026-12-28 to 29. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Desk work, no hardware. Not for construction.

## Plain-language summary

- **The room tables now match the crops that are really on the racks.** Light, heat, air, water, cooling, wiring, plant food and harvest are redone for all four growth rooms and drawn on 15 sheets (Rev FV).
- **Nothing that worked before stopped working.** Of 266 pass-or-fail checks, none got worse.
- **G4 works harder and G3 a little less.** G4's cooling exchanger grows from 72.2 to 76.4 kW. G3's two essential feeders drop to a 500 A breaker and lighter wire.
- **G1's fans now run a bit faster than its heat needs,** so the air over the plants reaches 0.20 m/s. On heat alone it would be 0.19.
- **Fifteen of the original scripts were lost in the workspace reset. I rebuilt the calculations and proved them first.** I built them from one crop plan, froze them, then tested them on another plan. Of 1,080 numbers, 8 were off, all in the last printed digit. After one repair, none are.
- **One cross-check failed, and I'm reporting it as a failure.** My quick estimate in E-482 and this run disagree on how much power G1 and G4 draw while running, by 7.6% and 3.4%. Both are well inside the limit. That one table stays on hold (HOLD 180).

## What changed

| Room | Lit crop area (m2) | Peak heat (kW) | Water through the plants (kg a day) | Exchanger (kW) | Air (m3/s) |
|---|---|---|---|---|---|
| G1 | 88.4 to 86.7 | 48.4 to 47.6 | 327 to 322 | 29.0 to 28.6 | 4.2 to 4.4 |
| G2 | 91.3 to 88.6 | 44.7 to 43.6 | 253 to 246 | 26.8 to 26.2 | 4.9 to 4.9 |
| G3 | 91.3 to 90.6 | 115.8 to 110.8 | 937 to 888 | 69.5 to 66.5 | 10.6 to 10.2 |
| G4 | 84.3 to 89.5 | 120.4 to 127.4 | 994 to 1,056 | 72.2 to 76.4 | 11.0 to 11.6 |

- **The whole base is unchanged:** 355.3 m2 of crops, 288.4 kW on average, 357.0 kW at the main board.
- **The peak with staggered lights rises a little,** from 314.4 to 315.2 kW, because some peanut moved from G2, lit from 18:00, to G3, lit from 06:00 when the peak falls.
- **Wire and breakers:** only G3's essential feeders change, from 600 A on 3 x 350 kcmil to 500 A on 2 x 500 kcmil. They need 489 A of the 500, so there is little room for more crops in G3.
- **No pipe, tube, water tank or main breaker changes size.**
- **Upper racks in G3:** 6 blocks of wheat and 2 of peanut (was 7 and 1).
- **Less to carry at once:** the biggest residue load in G2 and G3 falls from 10 bins and an hour to 7 bins and 42 minutes. That still fails the 4-bin rule set in E-186, as before.
- **Plant-food tanks for 30 days:** G4 up 6%, the others down 3%.

## Can the rebuilt calculations be trusted?

| Test | Result |
|---|---|
| A1: rebuild matches the plan it was built from | 1,574 of 1,574 numbers |
| A2: rebuild matches a plan it was not built from, first try | 1,072 of 1,080. E-150, E-151, E-161, E-179, E-188 and its knock-on, and E-141 were clean at once |
| A2 after one repair each to E-195 and E-166 | 1,081 of 1,081 |
| A3: with one constant 5% wrong | all 12 caught |
| Whole chain on the old plan, end to end | 3,724 of 3,724 numbers match what was published |

- **The 8 misses:** two scripts rounded in a different order from the originals (3 numbers). The other 5 were mistakes in my test: a wrong field, halves rounded down, and "about 19 kW" checked as 19.2.
- **How blind was the test?** Fully for E-188, its knock-on, E-195 and E-166, whose files I had not opened, and for E-151. For E-150, E-178, E-180 and E-141 I had read the reports to learn the methods, so theirs is a check, not a blind test.
- **Two files I meant to test against turned out to be stand-ins** I had made myself earlier the same day. Amendment A1 swaps in a better file, unopened until then.
- **The ethylene filter (E-189) has no second plan to test on.** The rebuild matches all 24 printed numbers. Its table was two plans old: G4's filter now moves 90 m3 an hour, not 78.

## Rules

| Rule | Result |
|---|---|
| B1 nothing lost in the totals | **Pass** |
| B2 nothing gets worse | **Pass**, 266 judged, 0 worse, 0 better |
| B3 air over the plants 0.20 to 0.70 m/s | **Pass** with G1's fans at 4.4 m3/s; 0.19 on heat alone |
| B4 every exchanger carries 1.2 times its half-loop peak | **Pass** |
| B5 within 3% of E-482's separate estimate | **Fail**: 18 of 20 agree; running load is off by 7.6% in G1 and 3.4% in G4 |
| B6 decoy, 30% more wheat in G4 | **Caught**: ducts too big, heater step over the limit, exchanger short by 20 kW |

**Why B5 failed (worked out afterwards):** E-482's estimate counted a change in fan power twice, though one fan runs at a time. It also left heaters and pumps as they were while the rooms grew and shrank. By either count, every room stays at or under 80% of its limit. The frozen rule says a table that fails is held, so it is. The real answer needs a list of actual equipment (OI-591).

**Predictions:** 3 of 5 right.
- **Right:** the G4 exchanger (76 to 77 kW), no pipe changes, G1 alone needing more air, no rule worse, G4 harvesting about 7% more trays.
- **Wrong:** I said no breaker would change; G3's did. I said E-141 or E-179 would be the hard ones; both were clean, and E-195 and E-166 slipped.

## A correction to older numbers

E-132 divided floor area, aisles included, by the tray size. E-482 found that mistake for rack places. It also ran through the harvest table on D-410:

| | Printed before | Now |
|---|---|---|
| Trays harvested a day, G1 / G2 / G3 / G4 | ~~2.27 / 2.95 / 2.81 / 2.65~~ | 2.16 / 2.95 / 2.80 / 2.84 |
| Fresh harvest (kg a day) | ~~9.3 / 5.7 / 1.7 / 1.8~~ | 9.2 / 6.3 / 1.7 / 2.1 |
| Harvest robots per m2 of crop, plan L | ~~10.2 to 14.6 kg~~ | 9.7 to 13.8 kg |

At its lightest, plan L now just meets the 10 kg/m2 where robots pay for themselves on Mars. It missed before. At its heaviest it still doesn't, so the choice in DR-49 stands.

**Other old figures fixed on the way:** the radiator on D-100 (813 to 1,473 m2, was still on a 297.5 kW peak), and starting currents on D-200 that were two plans old. Notes on D-100, D-301 and D-302 also still spoke for older plans: the reserve tank lasts the crops 8.8 days, not 9.4. A new check for text printed over text found four sheets with overlaps, one of them bad (D-311). All four are fixed.

## The walkthrough on a phone

Christopher found two faults in the last release on his phone: the build film would not play, and the panel of words covered the whole base. Both were mine. The film used a color format that phones and Google Drive can't play. And I had tested the page on a taller screen than the app gives it. The panel now sits below the base, the base fills the free part of the screen, and a button hides the words. Measured on four screen sizes, upright and sideways, 91% to 100% of the base is clear of the panel at every build step. The size, clash, stage and walk tests all pass again.

## Decision made [CL] (DR-199)

The new tables replace the old ones on every sheet, and HOLD 173 is resolved. G3's essential feeders are 500 A. The running-load table stays under HOLD 180.

## Still open

- Running load of each room, from real equipment lists (OI-591, HOLD 180).
- Freeze-protection water per room (E-401) still uses the first plan's room sizes. ~~Every room now holds heat at least as long as that study says, but G4 needs more water (OI-592).~~ (Struck the same night. The rerun, E-486, comes in the next release: that study gave every room the average tray water, but the potatoes are all in G1. With its own trays G4 holds 101 h on the Moon, not 105. Still above the 100 h floor, with little to spare. OI-592)
- The coil and connections beside the new bays (OI-584).

## What the blind review found

31 ledger answers were re-recorded and read by two blind reviewers (P359, P360). Both caught both planted wrong answers. Both also found a real fault: the sheets were dated 2026-12-29 while the release was named 2026-12-28. The work was done on the 28th, so every sheet and record now says so. One reviewer found that the answer on off-gas contaminants (Q-2610) named the wrong open item and left out figures we already have. Ten answers were recorded again and reviewed again (P361). That round found the same wrong day in the page footers. It is fixed (P362), and the release check now fails if sheets, footers and release disagree on the date.

## Limits

- Desk numbers from planning values. The rebuild proves the arithmetic is the same as before, not that the arithmetic is right.
- G1's robot time is an upper estimate, because the salad and pepper work can't be split by crop.
- The full chain can't be rerun from this repository alone. It reads early scripts and inputs (E-032, E-048, E-049, E-058, E-062, E-069) that are kept private with the rest of the early record.
- The preregistration gives its time as 23:30 Pacific. That was a guess; the freeze log has the real time, 23:00.
- Maturity 1.

## Files

prereg_E485.md, amendments A1 to A4, FROZEN_E485.txt, rebuilt.py, build_leg.py, decoys.py, gate_a.py, chain.py, run_E485.py, run_e069.py, posthoc_B5.py, all results including the first held-out run, tables/ (every table the drawings read), drawing_system_RevFV.
