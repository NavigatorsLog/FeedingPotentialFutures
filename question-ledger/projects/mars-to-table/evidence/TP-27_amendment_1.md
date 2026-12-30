# TP-27 amendment 1: the generator test must carry the whole survival load

Date 2026-12-30. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices.

TP-27 was written in v6 of the procedures, when the survival load was 32 to 43 kW, or 47.5 kW with the commons (E-091). Two later studies raised it, and the test was never changed. Both blind readers of packet P439 found this. As written, the test could pass without carrying everything.

## What changes
| Line in TP-27 | Was | Now |
|---|---|---|
| Claim tested | 32 to 43 kW, 47.5 kW with the commons | 35.7 to 63.1 kW at the rooms, with one chiller running on a hot day (E-389, D-202) |
| Article | the installed generator | the 100 kW generator, with soft starters on the standby chiller (DR-128) |
| Pass rule 2, largest load step | not named | the chiller's second compressor starting while everything else runs [CL] |
| Pass rule 3, 24-hour run | 47.5 kW | 63.1 kW at the rooms, 65.4 kW at the generator (E-392) [CL] |
| New pass rule 4 | none | 4 hours at the lightest load, 37.5 kW at the generator, with no fault from running light [CL] |
| If it fails | HOLD 84 is revised | HOLD 84 is resolved, so DR-128 is reopened |

Repeats, control and decoy stay as they are.

## Limits
- The Earth rooms are taken as insulated like the Mars ones. With bare walls the load could reach 95.8 kW (E-389), and this test would not cover that.
- Charging the ride-through batteries after a long outage adds up to about 15 kW (E-395). It is held back so the generator stays at 80 kW or less, and it is not part of this test.
- Nothing has been built or run.

AI safety gate not yet passed; human review required (DR-25).
