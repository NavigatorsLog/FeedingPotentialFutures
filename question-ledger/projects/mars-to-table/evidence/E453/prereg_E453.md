# E-453 and E-454 preregistration (DR-173): the Mars reserve basis (OI-281); fermentation safety, alcohol policy and cabin air (OI-555)
AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Fixed before any run.

## E-453: what the Mars reserve must cover (OI-281)
Instrument: the E-220 day-by-day food model, unchanged, with Mars light tiers (E-216 P10). Independent unit: one failure case started on day 0 of the stay. What the record cannot give is not invented: Mars has no resupply during a stay, and I assume [CL] the crew cannot leave before the planned departure (conjunction-class mission).

- **R1:** reserve needed to reach departure (day 514), and departure plus 30 days, for each power case: one unit out, two out, one left, none left. Robots paused and robots on as a range. One left also on the no-lag floor (yield rule untested below 13.5% light). None left on the no-lag floor only (standing crops die in darkness).
- **R2:** worst whole-crop loss (wheat, which also stops mushrooms) over the full stay at full power, and with one unit out.
- **R3:** days covered by 2.0 t (DR-36) and by 0.6 t (DR-17) in each case.
- **R4:** one unit left starting on day 257: reserve needed to reach departure.
- **R5:** age of the reserve at departure if pre-deployed one opportunity early (synodic 780 d + transit 275 d + stay 514 d), and if flown with the crew (275 + 514); against DR-36's 3 years and NASA's 5.
- **Fixed rule P:** any case needing more than 4.0 t to reach departure is reported as a power-design problem (food mass cannot be the fix), not as a reserve size.
- **Options for Christopher (the basis is his decision, OI-281 owner):** M1 cover one unit left to departure; M2 cover two out to departure; M3 cover one out plus the worst crop loss to departure; M4 keep 2.0 t (Moon basis). Each reported with 0 and 30 days of margin, and with and without the 0.50 t collapse reserve on top (DR-166, DR-173).
- **Controls:** C1 with 2.0 t the model reproduces E-220 Mars days (892, 314, 206, 185 paused); C2 full power needs no reserve; C3 none-left need equals a hand figure (days x crew x 1.8 kg x grown share). **Decoy D1:** losing a crop that is not grown must need nothing.
- **Predictions (before running):** P1 two out to departure needs 2.5 to 3.5 t. P2 one left needs more than 4.0 t (so flagged by rule P). P3 2.0 t does not reach departure in any case worse than one out.

## E-454: fermentation safety, alcohol policy and cabin air
- **F1 (salt fermentation):** the process rule from extension and USDA sources: 2.0 to 2.5% salt by weight, 18 to 23 C, pH checked with a calibrated meter every 12 h for the first 2 days then daily, logged; a batch that has not reached pH below 4.6 within 7 days is discarded [rule taken from SRC-312's "within a week"].
- **A1 (cabin air):** ethanol released by on-base vinegar making, from E-452's 34 g of acid a week, for a closed vessel with gas recycling, a submerged vessel (5 to 10% loss) and an open surface crock (up to 50%). Rule: ADOPT a vessel type if its release is at most 0.5 g/day; REJECT otherwise. Acetic acid release reported alongside.
- **A2 (alcohol policy):** the alcohol strength of the intermediate liquid needed for 5% vinegar. Options for Christopher; no drinking allowance is assumed.
- **Tagging (DR-156):** the vessel's upkeep is CROP; its load on cabin air is BOUNDARY.
- **Control:** stoichiometry 46.07 g ethanol per 60.05 g acid (0.767 g/g); a closed vessel releases 0.
- Results reported whichever way they land.
