# E-476 preregistration: rebuild the drawing program, then redraw D-611, D-400 and D-610 as Rev FS

AI safety gate not yet passed; human review required (DR-25). Written by Claude [CL] 2026-12-28, after part A was run and before anything in part B was drawn.

## Part A: the rebuilt program (already run, reported here as it was)

The scripts that made Rev FM to Rev FR were lost with the workspace (OI-575). Rule set in the shared plan before the work: all 53 sheets must match the current ones before anything is changed. Result, 2026-12-28: 53 of 53 equal the saved Rev FR records (text, position, size, sources, symbols, lines, holds) and 53 of 53 equal the published pictures at 110 dots per inch. A planted one-digit change on D-206 was caught by both checks.

What it rests on, stated so nobody mistakes it for the original: 35 small result files are gone. 20 were rebuilt from the values printed on the sheets, and 102 pieces of text that depend on the rest are pinned to what the sheets print. The program can redraw everything, but those values cannot be recalculated from it.

## Part B: Rev FS (rules fixed now)

**Changes allowed**
1. **D-611:** times from E-475 for a growth room, the commons, the whole base and a spine segment, with the air volumes in the headings. The 3 minute rule replaced by DR-93. The escape gas row reworded to agree with DR-93. Gas gauges read once a sol (DR-150), pressure-decay check monthly (F26).
2. **D-400:** note 10 time from E-475; vessel lengths printed so they add up; the volume rule stated, including that the spine leaves out its end cap; source of 3,903 m3; water panels labelled on Section A; the 100 mm hole no longer called the design hole.
3. **D-610:** every function credited as an engineered leg against a catastrophic hazard on D-600 gets level 2; margins on the current 23.7 min route.
4. **All sheets:** revision, date and the name of the check in the title block.
5. **Registers (D-001 to D-006):** the revision row and two new HOLDs: 170 (openings through floor and ceiling, OI-574) and 171 (what crew do in a leak too fast to reach a set, OI-573).

**Pass rules**
- **B1 only what was meant to change:** outside D-611, D-400, D-610 and the registers, every sheet equals Rev FR except revision, date, check name and sheet count text. Any other difference fails.
- **B2 times:** every time cell on D-611 and the time in D-400 note 10 equals results_E475.json, by the E-475 read-back.
- **B3 old values gone:** no sheet prints 1,000 m3, 5,000 m3, "never later than 3 min", 3.8 min to the crew O2 limit, or any old time for a room or the base.
- **B4 levels:** every SF function named in the engineered legs on D-600, directly or through its device, has a level on D-610. Control: the same check on Rev FR must fail and name at least SF-46, SF-19 and SF-42.
- **B5 decoy:** a copy of D-611 with one old time planted must be caught by B2 and B3.
- **B6 layout:** no text runs outside the frame, and no new overlaps by the project's own sheet checker compared with Rev FR; then each of the three sheets is looked at by eye.

**Reported either way.** If a rule fails, Rev FS is not issued until it passes, and the failure stays in the report.

**Maturity:** the redraw is bookkeeping, level 1. It does not make any safety level or time more proven.
