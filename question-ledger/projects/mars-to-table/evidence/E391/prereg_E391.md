# E-391 preregistration: Rev FF, DR-126 drawn on D-202 (Earth twin power)

AI safety gate not yet passed; human review required (DR-25).

Date: 2026-12-11. Decision DR-126 (Christopher, 16:21): "Insulate the Earth rooms like Mars and put one chiller on the standby generator".

## What changes
- D-202 table row "Survival load, lights off (kW)": "not itemized" (OI-523) becomes "36 to 63" (E-389, insulated cases 35.7 to 63.1 kW).
- D-202 note on the standby generator now says the rooms are insulated like Mars and that one chiller is on the generator so survival heat can leave on hot days. It cites DR-126 and E-389 instead of C-253.
- Revision history entry FF. Checker value registry gains 35.7 and 63.1 kW (src E-389).

## Pass rules (fixed before the build)
1. Control rebuild of draw_fe.py equals published Rev FE.
2. Rev FF differs from FE only on D-202 and the revision records (D-001, D-006).
3. Checker D1 to D20 all 0.
4. D-202 no longer reads "not itemized".
5. Answers not carried forward are re-recorded and pass a two-reviewer blind review with the decoy caught. Disagreements go to the reopen queue and are reported.
