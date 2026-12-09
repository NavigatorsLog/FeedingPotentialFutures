# E-348 preregistration: ten ride-through strings (OI-446, option B)

AI safety gate not yet passed; human review required (DR-25).

Written 2026-12-09 after Christopher chose option B (10 strings) at 13:3x Pacific, before any 10-string run.

## Plain-language summary
With the bigger crop plan, 9 battery strings would run the cells at 92 to 96% of their rating in the worst minute before load shedding, over the 90% margin. Christopher chose 10 strings. E-348 checks that 10 strings meet the margin, still fit the battery bay, still hold their temperature, and records what they add in mass, using the original scripts unchanged.

## Instruments (fixed now)
- Current per string: the E-161 formula (P / eta / (50 x V) / n), shown in E-344 to reproduce E-161's published 9-string value (121.9 A at 3.0 V). Inputs: E-344's inputs_E161_P10.json (156.4 kW before shedding, 95%, 3.0 V and 2.9 V cold) with n = 10.
- Bay: the E-160 script, unchanged (sha256 fe09bb7b...), with the DR-63 rerun inputs changed only in: strings 10; pack 1,385 x 10/8 kg (E-159 factor, as DR-63 did for 9); pre-shed load 156.4 kW (the bigger plan, E-344); rack kept 5 x 4.
- Energy: E-161's R3 rule (survival 43.0 kW plus the Mars bay heater for 1 h, against 60.8% of nameplate).

## Decision rule (fixed now)
B is adopted on the drawings only if all hold:
1. Current per string at most 90% of 132 A (118.8 A) at 3.0 V and at 2.9 V.
2. Modules fit the rack: 500 cells / 25 = 20 modules within 5 x 4 = 20 slots. (Spare slots are reported, not a pass mark.)
3. Bay heater at most 1,000 W on Mars and Moon (E-160 R2).
4. Cell temperature after the worst event at most 45 degC (E-160 R3).
5. Usable energy at least the 1 h survival need (E-161 R3).
If any fails, B is not drawn and Christopher is told.

## Controls
- R: the E-160 script on the DR-63 rerun inputs reproduces E160/rerun_dr63/results_E160.json exactly.
- R: the formula reproduces E-161's 121.9 A (9 strings, 3.0 V, 156.4 kW).
- Decoy: 11 strings (550 cells, 22 modules) must fail rule 2 (22 > 20 slots). If it passes, the slot check is broken.
- Decoy: 9 strings must fail rule 1 (known 92.4%).

## Report
All five rules, both controls and both decoys, whichever way they land; mass added on the DR-63 basis.
