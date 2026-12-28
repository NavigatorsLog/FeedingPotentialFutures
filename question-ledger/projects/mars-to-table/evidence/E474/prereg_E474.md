# E-474 preregistration (TP-37, DR-192): does the priced parts list make a seed cassette that works?
AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Fixed before the run.

- **Why:** TP-37 describes the cassette and E-447 priced its parts, but nobody has checked that those parts make a box that dries, chills and waters seed. DR-192 asks for physical models of real parts, giving ranges where a measurement is missing.
- **Seen beforehand:** rough hand sums suggesting that a sealed box has nowhere to put the water, and that the 50 W heater is far too strong. The rules below were set after those sums, so they are confirmations, not discoveries.
- **Instrument:** a steady heat and water balance (run_E474.py). Every uncertain number is a range in inputs_E474.json, drawn 20,000 times.
- **A job counts as done [CL]** if it works in at least 95% of draws. Between 50% and 95% is "marginal". Below 50% is "does not work".

| Job | Works if |
|---|---|
| J1 Chill | the cooler holds 4 C, at no more than 4.5 A |
| J2 Warm | the heater holds 28 to 30 C while drying |
| J3 Dry, sealed box as TP-37 describes it | the air in the sealed box can hold the water that must leave the heads |
| J4 Dry, with a small vent | 1 litre a minute of room air carries that water away inside the drying time |
| J5 Heater stuck on | the box stays at or below 45 C with the heater on for good and everything else off |
| J6 Power | the largest load at any stage stays under 80% of the 100 W supply |
| J7 Headroom | 160 mm clear height is more than the seedlings at day 8 |

- J2 and J5 are run for the listed 50 W heater and for a 10 W one.
- **Control:** the cooler model's electrical resistance must land within 15% of the 1.98 ohm printed on the datasheet, which is not used as an input.
- **Decoy:** the same cooler on a bare metal box must do worse than on the insulated box, by at least 20 points of J1.
- **Predictions:** J1 works. J3 does not. J4 works. J5 fails at 50 W and works at 10 W. J7 is marginal.
- **Not covered:** how fast heads really dry, whether seed sprouts, and anything in low gravity. Those need the bench.
- **Reported whichever way it lands.**
