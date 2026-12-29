# E-492 preregistration: can the Moon's foil blanket carry the soil? (OI-589, follows E-491 R3)

AI safety gate not yet passed; human review required (DR-25). Decisions by Claude under DR-192, marked [CL]. Written 2026-12-29 02:07 PT by the clock, before the run.

## Why
E-491's rule R3 failed: if the soil bags press the Moon's foil blanket flat and it then does nothing, a room without power holds 22 to 64 h, not 100. "Does nothing" was a worst guess. NASA contractors measured what pressure does to such a blanket. This run uses their numbers and compares ways round the problem.

## What was measured (seen before writing this)
NTRS 19710014824, Table 3-5, specimen 2: 10 shields of double-aluminized Mylar with silk net, 278 K to 20 K. Heat flow 0.65 to 0.80 W/m2 at 1 Pa, 3.47 at 79.5 Pa, 7.37 at 690 Pa. The report says the conducted part grows as pressure to a power m, near 1/2 at high pressure. Between the last two points it is 0.35.

## Loads
Soil at 1,500 kg/m3 [CL] and 1.62 m/s2. On the crown, 0.5 m of bags: 1,215 Pa. On the sides, bags stacked 3.9 m high push sideways with half their own pressure [CL], on average half the height: 2,370 Pa. Under the room, the room, its water and the soil on top rest on a strip 3 m wide [CL].
Shares of the shell [CL]: crown 35%, sides 40%, underside 25%.

## Options
| | Way | Note |
|---|---|---|
| A | bags straight on the blanket (today's plan) | |
| B | blanket outside the bags on the crown and sides; soil only under the room | the soil is then on the warm side and stores heat |
| C | a light deck on posts keeps the bags off the crown and sides; load pads under the room | posts of glass-epoxy, 0.1 m tall, sized for 2 MPa [CL], 0.6 W/m K [CL]; pads carry the room |
| D | no blanket, thicker soil | how thick for 100 h? |
| Decoy | today's record: soil and an unloaded blanket together | must come out better than A |

The blanket has 30 shields (E-401's source). Its unloaded heat flow is E-486's 1.5 W/m2. The conducted part under load is the measured 10-shield value times 10/30 [CL].

## Rules, fixed now, judged in the pessimistic corner of E-491 (soil 0.030 W/m K, 0.4 m, 15% bare, m = 1/2 above 690 Pa)
- An option passes if the coldest room holds at least 100 h.
- The choice among passing options: the fewest things that must never fail, then the least mass from Earth [CL].
- If A passes, nothing changes.

## Controls
- With no soil and no load the model gives E-486's 108.4 h for G1 within 1%.
- The load law returns 3.47 and 7.37 W/m2 at the two measured loads within 2%.

## Predictions [CL]
A fails in the pessimistic corner, at 50 to 90 h. B and C pass. D needs more than 1.5 m.

## Reported whichever way it lands.
