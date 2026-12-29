# E-517: change one number, see what moves (OI-606). Preregistration

2026-12-29. Desk work. AI safety gate not yet passed; human review required (DR-25). All choices here are Claude's [CL]. Prompted by R-12, a review by another AI system: "alter G4 lighting by 10% and see whether everything downstream follows."

## What I measure with
- **The change:** the daily light of every crop in growth room G4 goes up 10%, same hours a day. Nothing else is changed.
- **The calculation chain:** E485/chain.py, the program behind the room tables of Rev FV and later, unchanged. One factor for G4 is put in at each place the chain reads a crop's light. How many such places there are is itself a result.
- **The sheets:** the Rev GB drawing program, unchanged, run on the new tables. The words and numbers on the 57 new sheets are compared with the installed ones, line by line.
- **Everything else that states a room number:** the site pages, the walkthrough data, the claims table and the mass register, searched for the old numbers beside G4.

## Fair comparisons
- **Null run:** a factor of 1.00 must give the same tables and the same sheet text as now. If it does not, nothing else here counts until that is explained.
- **Decoy:** G1's own numbers (its light, heat, exchanger, fan and feeder) must not move.

## What ought to follow, by physics (written before any run)
Light goes up, so each of these must move: (1) G4's lamp power, average and peak; (2) G4's heat; (3) its exchanger; (4) its coolant flow and pump; (5) its air flow and fan; (6) its feeder load, breaker or wire check; (7) the base's average power and main-board load; (8) heat for the radiators; (9) time on batteries or load-shed limits; (10) oxygen made and carbon dioxide taken up in G4; (11) water through G4's plants; (12) plant food for G4; (13) harvest from G4 and the menu's margin; (14) the count or mass of lamps.

## Rules
- **R1, the links exist:** passes only if all 14 move in the chain or in a program that feeds the sheets.
- **R2, the sheets follow:** passes only if, after redrawing, no line on any sheet still shows an old number whose table value has moved.
- **R3, the rest follows or is caught:** passes only if every old number left on the site, the walkthrough, the claims or the mass register is found by a check that already runs in every release.
- **R4, silence is noticed:** with the tables changed and the sheets not redrawn, at least one check that already runs in every release must complain.
- **R5, the null run is exact.**
A count is given for each, whichever way it lands. A line is only counted after I read it.

## My guess, before running
R5 passes. R1 fails: I think the chain takes oxygen, water, plant food and harvest per square metre and does not know about light, so 10 to 13 will not move. R2 fails on some sheets with numbers typed in by hand. R3 and R4 fail.

## After the result
If a rule fails I build the missing link or check, and test it with a planted fault and with the null run, in the same study. This says nothing about whether G4 should have more light.
