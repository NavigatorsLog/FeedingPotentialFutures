# E-484 amendment A1, 2026-12-28
AI safety gate not yet passed; human review required (DR-25).

**What had been seen when this was written:** the full first run (results_E484.json). The first attempt stopped on a missing geometry package before giving any number; the package was installed and the frozen script ran unchanged. Nothing below changes a verdict of the first run.

1. **Start-up check table (rule F needs it).** Each start-up step gets its go number and the record it comes from (start_checks_E484.json). A step with no recorded number becomes an open item. This is a reading job, not a calculation.
2. **Heat before the leak hold.** A pressure reading drifts with temperature, so the 14-day leak hold comes after the rooms are warm and steady, still in nitrogen and still before oxygen. The frozen order rules are run again on the new order; the five wrong orders must still be caught (one new: leak hold before heat).
3. **How long must the leak hold be, and how much gas?** Go if the smallest leak we care about shows at least 3 times the reading error. Smallest leak: 0.23 kg a day, the largest per-module allowance NASA lists for the space station's modules (0.5 lb a day, SRC to be added). Reading error [CL]: 0.10% of pressure and 0.2 K. Gas: all rooms at once, against one room at a time with the gas passed on.
4. **What would make the slow case fit? Exploratory, not a verdict.** One change at a time: 8 or 12 diggers; soil after start-up instead of beside it; a second crane; and all of them. Also the slower digger figure (NASA's IPEx goal, 10 t in one lunar day of about 14 days' light). Also against day 648, when planting must begin (780 less 132).
5. **Wording.** Part D is for phase 1 only (G1, G2, C1 and two corridor pieces' length). The full base is not scheduled.
