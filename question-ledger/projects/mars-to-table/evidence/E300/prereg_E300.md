# E-300 preregistration: restate D-611 on the escape floor and draw the two-floor rule (DR-93, Rev EC)

AI safety gate not passed; human review required (DR-25). Written 2026-12-05 before e300_values.py was run or Rev EC was built.

**Decision being drawn (DR-93, decided by Christopher 2026-12-05, recommended by Claude [CL]).**
- **Act point:** at the 0.5 kPa pressure-fall alarm (inspired O2 about 127 mmHg), crew put on EAN36 sets and leave.
- **Escape floor:** unmasked crew must be out before inspired O2 falls to 100 mmHg.
- **Retired:** E-084 R4's floor (11.9 kPa oxygen partial pressure, C-354), the plain-air level that D-610 rejects for escape.

**Instrument.**
- e299_blowdown.py, unchanged from E-299 (hash ba9ac623), called by e300_values.py (hashed below).
- Floor: exactly 100 mmHg inspired at 34% O2 (the lowest normal fraction, so the shortest times).
- Each cell is the shortest and longest time over Cd 0.6 to 1.0 and the isothermal and adiabatic cases.
- Time to the 0.5 kPa alarm is also computed for each cell.

**What changes in Rev EC (and nothing else).**
- **D-611:** time-to-floor table restated, with the floor and the two-floor rule stated.
- **D-700:** note 7 "about 34 min" replaced.
- **D-612:** the pressure-fall row carries the masks-on action.
- **D-004:** revision row added. **D-001:** revision box.
- The DR-93 decision is recorded on the site.

**Decision rules.**
- **R1:** D-611 shows every restated 10, 25 and 100 mm cell, rounded as written in e300_values.py, with the 100 mmHg floor named. The old text ("about 440", "about 2,250", "about 34") is gone from D-611 and D-700.
- **R2 (escape):** for the 10 mm design hole, each volume either has a shortest time of at least 24.0 min, or is covered by the masks-at-alarm rule drawn on D-612 and D-700. Expected: the module passes on time; the spine segment relies on the rule.
- **R3 (only intended changes):** every sheet other than D-001, D-004, D-611, D-612 and D-700 must equal Rev EB after normalizing the revision letter and date.
- **R4 (checks):** the E-245 checker (registry extended only with the new values) and the frame check pass on Rev EC with no new flags.
- **R5:** 52 pages.

**Control.** R3 is the control: any unintended change on another sheet fails the run.

**Reporting.** The result is reported either way. Maturity of the restated times: level 4 (E-299 instrument, independently re-derived in E-299). The floors themselves are a decision (DR-93), not a finding.
