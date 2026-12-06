# E-303 preregistration: revision-history continuation sheet (OI-340) and low-oxygen trip basis (OI-339), Rev EE

AI safety gate not yet passed; human review required (DR-25). Written 2026-12-05 before e303_setpoints.py was run or Rev EE was built.

## Part A: OI-340, D-004 is full

- **Choice [CL].** Add sheet D-006 "Revision history (continued)" (53 sheets). This follows the precedent of OI-217 and E-118, which added D-004 when D-001's table filled. Every row is kept, nothing is shrunk below 6 pt, and D-001 points to D-004 and D-006.
- **Rule A1:** every revision in the history appears exactly once across D-004 and D-006, in order.
- **Rule A2:** D-001's index lists D-006.
- **Rule A3:** the E-245 checker (registry extended only with new values) and the frame check pass on all 53 sheets.

## Part B: OI-339, low-oxygen trip basis on D-612

- **Problem.** D-612's low-O2 rows give their limit as 127 mmHg (33.7%), but their trips sit below it (32.9 to 33.2%), against note 1 (a trip plus one sensor error stays within its limit).
- **Basis [CL, following DR-93].** DR-93 made 127 mmHg the point to act and 100 mmHg the escape floor.
  - The low-O2 limit is therefore the escape floor: 100 mmHg, which is 26.54% at 56.5 kPa.
  - The alarm sits at about the act point, as close below normal running as one sensor error allows.
  - E-192's other rules stay: trip 0.5 point below the alarm (note 5); trip and alarm at least one error apart.
- **New input.** DR-94 raised commons normal running from 33.6% to 33.7% (E-301: lowest 33.706%).
- **Instrument:** e303_setpoints.py (hashed below) applies the rules on the 0.1-point grid.
- **Control (known answer):** applied to the growth room (normal 33.7) and the spine (normal 33.8), the rule must reproduce their existing alarm and trip (33.6/33.1 and 33.7/33.2). If it does not, the rule is not E-192's and Part B fails.
- **Rule B1:** the commons alarm and trip are set by the instrument.
- **Rule B2:** every low-O2 trip minus one sensor error is above 26.54%.
- **Rule B3:** the limit column for the three low-O2 rows names the escape floor, and note 1 says so.
- **Not decided here (recommendation to Christopher only):** whether the low-O2 alarm should also mean "EAN36 on and leave", as the pressure-fall alarm does under DR-93. That would be a new crew rule.

## Both parts

- **R3 (control on the drawings):** every sheet other than D-001, D-004, D-006 and D-612 equals Rev ED after normalizing the revision letter and the "sheet n of N" numbering.
- **R5:** 53 pages.
- **Reporting.** The result is reported either way. Maturity: arithmetic level 3. The basis follows a decision (DR-93).
