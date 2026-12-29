# E-517 amendment A1: building the missing links

2026-12-29, after the first results, before any number below was worked out. Choices are Claude's [CL].

## What the first run showed
- The null run is exact for all 5,660 table values. On the sheets it is exact except where input files lost in the workspace reset leave gaps (13 sheets); those lines are left out of every count.
- Light enters the chain in two places, not one.
- Power and heat follow. Oxygen, carbon dioxide, water, plant food, harvest and lamp mass do not know about light.
- **The decoy fails:** with G4 brighter, G1, G2 and G3 get smaller exchangers and fans. Cause: the allowance for pumps, fans and the rest is one fixed total, split by each room's share of the light and water (E-062). More light in G4 takes allowance from the other rooms.

## Fix 1: the allowance
For a what-if run, each room's allowance is worked out with the shares' totals held at the adopted plan's values. At the adopted plan the answer is the same as now, to the last digit. When one room changes, only that room's allowance changes, and the total moves with it.
**Rule F1:** the null run stays exact, and with G4 at +10% no number that belongs to G1, G2 or G3 alone moves.

## Fix 2: how wheat answers to light
G4 grows only wheat. BioSim's wheat model (the energy cascade model with NASA's published wheat constants, read from the BioSim source) is written out in Python and run over the 62-day crop at the room's set points, at the present light and at +10%. Its ratios, not its absolute values, multiply our per-square-metre oxygen, carbon dioxide, water, plant food and harvest.
**Rule F2, the control:** at NASA's nominal light the model's average oxygen must be within 15% of the 56 g per m2 a day we use. If not, the ratios are reported but not used.
**Rule F3, the sanity bound:** harvest must not rise by more than the light does (10%).
The model has not been checked against wheat grown at 56.5 kPa. It says how much might be gained, not what will be.

## Fix 3: typed copies
Each typed copy of a room number on the sheets and the site is listed with the table value it comes from (room_numbers.json), and check_room_numbers.py compares them at every release.
**Rule F4:** one digit planted wrong in each place, one at a time, must be caught every time; the null run must say nothing except real errors; changed tables with sheets not redrawn must be reported.

## What is not fixed here
Load-shed light levels with a reactor out (E-216) and lamp mass stay outside the chain. They are named as open.
