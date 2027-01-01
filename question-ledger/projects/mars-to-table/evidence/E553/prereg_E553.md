# E-553: what water, what drips, and what air does the corridor really get? (2026-12-31 14:53 PT) [CL]
AI safety gate not yet passed; human review required (DR-25). Desk sums, nothing measured.

**Where it comes from.** OI-639 asked what to do with water that drips from the corridor coolers. While collecting the inputs I found that E-550, E-168 and E-169 reckoned with cooling water of 17 degC, an assumption of E-167 of 28 November. D-321 set the habitat's supply at 4 degC one day later, and D-331 gives the emergency loop 15 degC. Nobody joined the two. So the note on D-420 ("they drip above 55% humidity") is wrong. I also found no air outlet for the corridor on any sheet. All this was known before the rules below were written.

**What I measure with (fixed now).** run_E553.py with inputs_E553.json. (1) Dew point by the Magnus formula. (2) A cooler as a heat exchanger (cross flow), its size taken from the maker's rated point and carried to thin cabin air by the usual power laws. (3) A balance: the corridor's air settles where the coolers take away what the cables give off. The older rule of thumb of E-167 is run beside it as a check.

**Options.** Each with 1 to 8 coolers a piece on each loop, five sizes:
- A, as drawn: 16 coolers straight on 4 and 15 degC water.
- B, wet: straight on that water, with the maker's pan, drains, a small tank and pump in each piece and one line back to the habitat.
- C, dry, one station a group: a small pump mixes the group's own returning water with a little cold water, so that 20 degC goes in.
- D, dry, one station a piece and loop, with two pumps.
- E, dry, one station for the whole corridor and loop, with two pumps and its own mains.

**Rules, all must hold.**
- G1 dry or caught: water going into a cooler is at least 1 K above the dew point of the wettest air the crew limits allow (27 degC, 60%). If not, the option must have pans and drains, and water that hangs between the fins on the Moon may fill at most a quarter of the coil's height; that part counts as lost.
- G2 cooling, on the habitat loop alone: at most 27 degC at E-167's rating (heat times 1.25) with everything running; at most 30 degC at that rating with any one cooler or any one group out. On the emergency loop alone, survival heat: at most 30 degC.
- G3 no wet cooler within 0.3 m sideways of a switchboard.
- Of the options that hold, the least equivalent mass on the Moon and on Mars (kg plus 178 or 231 kg for each kW). Within 10%, the one with fewer wet coils.
- The coolers as drawn stay if they pass within the chosen option and cost at most 10% more than its best set: their places were checked in E-550.

**Also worked out, not judged:** litres a day that would drip; foam that the 4 degC pipes need in the corridor and inside a growth room (rule of E-529: surface at least 1 K above the dew point); outside air each corridor piece needs for two people at work, and whether the ducts have it.

**Control.** Option A must fail G1. The rule of thumb must give E-168's 0.54, 0.37 and 0.31 kW at 17 degC. **Planted faults:** a station set at 16 degC must fail G1; fins 1.0 mm apart must fail G1 on the Moon; three coolers in the first piece at 20 degC must fail G2. **Check:** feeder losses from today's D-205 against E-166's 2.68 kW; if they are more than 5% higher, the heat is raised by that much.

**Range.** The share of resistance on the air side is a guess (0.8). Every verdict is run again at 0.6 and 0.9; a choice that changes is reported as not settled.

**What I expect.** P1: straight on 4 degC water a cooler drips from about 23% humidity at 27 degC, so always. P2: C is the choice on both worlds. P3: the coolers as drawn pass at 20 degC, with less than 1 K to spare in the first piece. P4: the foam on the 4 degC pipes is 4 to 6 mm too thin inside the growth rooms and enough in the corridor.

**If nothing passes:** say so, and leave HOLD 202 open with the numbers.
