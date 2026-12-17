# E-407 preregistration: bottom-up crew time for plant care (OI-539)

AI safety gate not yet passed; human review required (DR-25). Date 2026-12-16.

## Question
How many crew hours a week does P10 plant care take when built up task by task from measured EDEN ISS times, and does it fit the REQ-007 budget?

## Instrument (fixed before results)
inputs_E407.json and run_E407.py, frozen in FROZEN_E407.txt. Tray events per week = trays x 7 / cycle days per crop (E-400). Task minutes per tray from SRC-206 Table 2 through the proxy map; maintenance from SRC-206 Table 3 scaled per item. Three cases: low, central, high.

## Independent looks
- L1 this task model (low, central, high).
- L2 small analogs per area: BIOS-3, EDEN ISS, MDRS (min per day per m2) times 355.3 m2.
- L3 plant factory per kg: 0.357 h/kg times the staple factor 2.27 to 2.90 times P10 kg a week.

## Decision rules
- D1: plant-care allowance = budget minus cooking minus processing (processing scaled to P10 kg). PASS at nominal if L1 central total is at or below the nominal allowance.
- D2: report the conservative (45 h) end the same way.
- D3: if over, report the share of task time that must be automated or removed to fit, and the three largest task lines.
- D4 consistency: L1 central must lie between L3 low and L2 high. A result outside is flagged as a likely unit or scaling error.
- D5 decoy: the same model with min:s read as h:min must fail D4.
- Control C1: Table 3 items must sum to the printed 174:15:06 total. C2: E-016 S2 plant hours at P5 (29.62 h/week) must be reproduced from its frozen inputs.

The result is reported whichever way it lands. Maturity 1 (desk model).
