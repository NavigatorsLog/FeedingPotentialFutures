# E-476: the drawing program rebuilt, and D-611, D-400 and D-610 redrawn as Rev FS

Date 2026-12-28. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Concept drawings, not for construction.

## Plain-language summary

- **The drawing program works again.** The scripts for the latest drawings were lost when the workspace was wiped. They are rebuilt, and all 53 sheets come out identical to the published ones, down to the pixel. Only then was anything changed.
- **Three sheets are corrected (Rev FS):**
  - **D-611** has the real escape times, and says to leave at the alarm instead of "never later than 3 minutes".
  - **D-400** has the matching time, lengths that add up, and the water panels labelled.
  - **D-610** puts every safety function that guards against a deadly hazard at the higher safety level.
- **Nothing else moved.** The other sheets differ only in revision letter, date and the name of the check. The index and register sheets carry the new revision and two new undecided items.
- **Two extra finds.** The controller watchdog and the arc and ground-fault trips guard against deadly hazards too, and had no safety level at all. They do now.
- **Drawing something is not proving it.** The safety levels are targets. No escape has been drilled, and no person has reviewed these sheets.

## Part A: rebuilding the program (OI-575)

| Check | Result |
|---|---|
| Sheets equal to the saved Rev FR records (text, position, size, sources, symbols, lines, holds) | 53 of 53 |
| Sheets equal to the published pictures (110 dots per inch ignoring faint differences, then 150 with no tolerance) | 53 of 53, no pixel different |
| One digit changed on purpose on D-206 | Caught by both checks |

**How it was done.** The last saved program made Rev FL. Every change from Rev FM to Rev FR was read back from the saved records of each revision: 8 sheets had real changes, the rest only a new letter and date. The label positions came from the same records.

**What it rests on.** 37 small result files the program reads are gone:
- **21 were rebuilt** from the values printed on the sheets (folder reconstructed_inputs). They are only as precise as the print. Four rows on D-205 print a sum, so the split between their sources is not known any more.
- **16 stay missing.** The 102 pieces of text that need them are pinned to what the sheets printed (pins_FL.json).

(The preregistration said 35 and 20; the count after listing every file is 37 and 21.) So the program can redraw every sheet, but those values can't be recalculated with it. 11 more inputs come from the early archive, which stays private (DR-193). input_map.json lists where each of the 106 inputs lives.

## Part B: what changed in Rev FS

| Sheet | Change |
|---|---|
| D-611 | Escape times for a growth room, the commons, the whole base and a spine segment, with the air volumes in the headings (E-475) |
| D-611 | ~~Leave when the panel reserve time falls to 2 min, never later than 3 min after the alarm~~ At the 0.5 kPa pressure-fall alarm: put on EAN36 sets, leave, and shut the hatch behind you (DR-93) |
| D-611 | Escape gas row: the sets are for leaving a leaking room; they are not pressure suits |
| D-611 | Gas gauges ~~read at a monthly check~~ read once a sol, pressure-decay check monthly (DR-150) |
| D-400 | Note 10: ~~about 3.8 min~~ 1.0 to 3.2 min to the escape floor. The 100 mm hole is no longer called the design hole |
| D-400 | Cylinder lengths 13.67, 12.67 and 26.10 m, so the overall lengths add up. Volumes are inside the 0.03 m skin; the spine leaves out its end cap (5 m3). Source of 3,903 m3 is E-333 |
| D-400 | Water panels TK-TM-Gn drawn and labelled under the floor, schematic |
| D-610 | Level 2 now also covers SF-07, SF-19, SF-26, SF-28, SF-42 and SF-46 |
| D-610 | New row for relay functions outside SIS-01: SF-09 (arc), SF-10 (ground fault), SF-24 (controller watchdog), level 2 [CL] |
| D-610 | Escape set margins 2.27 and 1.94 on the 23.7 min route (~~2.24 and 1.91 on 24.0~~) |
| All 53 | Revision FS, date, and "Checked: E-476 AI checks" in place of a check from 43 revisions ago |
| Registers | HOLD 170: openings through floor and ceiling (OI-574). HOLD 171: mask or hatch first in a fast leak (OI-573) |

**Why the spine volume stayed at 234 m3.** With its end cap it is about 239 m3. Changing it would move the total to 3,908 m3 and the shell charge by about 0.07 t. The smaller number is the cautious one for escape times, so the sheet now states the rule instead [CL].

## Pass rules (locked before drawing)

| Rule | Result |
|---|---|
| B1 only the meant sheets changed | Pass: D-611, D-400, D-610, D-001, D-005, D-006; the other 47 equal Rev FR |
| B2 every time equals the E-475 results | Pass: 12 of 12 cells, note 10 and the volumes |
| B3 old values gone from all 53 sheets | Pass; the same search finds 10 on Rev FR |
| B4 every credited function has a level | Pass; Rev FR fails with 9 missing: SF-07, 09, 10, 19, 24, 26, 28, 42, 46 |
| B5 planted old time is caught | Pass, by both searches |
| B6 no text outside the frame or newly overlapping | Pass; then each of the three sheets looked at by eye |

**Fixed by eye before the checks were run:** a hold description ran into the next column, the title block line ran past the frame, D-400's notes spilled into the title block, and a label sat on a dimension.

## Not done

- **Crew time for the extra proof tests is not counted.** Six functions go from a yearly to a half-yearly test, and three get a test for the first time (OI-576).
- **Level 2 has not been shown for any function.** Failure-rate checks need chosen parts.
- **Batches 2 to 6** of the drawing review (OI-568 to OI-572).

## Maturity

Level 1. This is careful bookkeeping. It does not make any time or safety level more proven.

## Files

prereg_E476.md, inputs_E476.json, run_E476.py, results_E476.json, FROZEN_E476.txt; drawing_system_RevFS/ (program, patches, tools, rebuilt inputs, input map); tools/install_drawings.py; package Mars_to_Table_Drawing_Package_Inc2_RevFS.pdf.
