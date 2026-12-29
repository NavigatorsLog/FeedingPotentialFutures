# E-490 preregistration: three leftovers of the drawing review (HOLD 182, 183, 184)

AI safety gate not yet passed; human review required (DR-25). Decisions by Claude under DR-192, marked [CL]. Date: 2026-12-29, about 02:20 PT, before the run.

**Found while collecting sources, so not a prediction:** the freeze sums (E-400, E-401, E-486) credit every growth room with a nutrient tank of 595 L, citing "D-301 TK-NS-Gn 595 L at maximum fill". D-301 says no such thing. The 595 L belongs to TK-W-RES, the reserve tank in the corridor. No sheet gives the nutrient tank a size (that is HOLD 183). E-486 also reported each room with that tank empty, and all four still hold 100 h or more, so nothing unsafe rests on it.

## 1. Tanks and pumps (HOLD 183)
- **Nutrient tank TK-NS-Gn, one size for all rooms [CL].** Its normal level must keep 2 h of daytime plant use above the pump cut-off with nothing coming back [CL], and the space from normal level to the overflow lip (92%) must take everything that drains back when the pumps stop: the film in every tray at Moon depth plus 100 to 250 L of pipe [CL]. Pump cut-off at 10%. Size: the smallest step of 50 L that passes in every room.
- **Check:** with the tank at its normal level, not full, every room still holds 100 h on the Moon (E-486's formula). FAIL means the added water must grow.
- **Condensate tank TK-CD-Gn:** 1 h of peak condensate [CL] above 10%, filled to 85%.
- **Recovered-nutrient tank TK-RN-C1:** 3 days at 52 L [CL], filled to 85%.
- **Pump P-NS-Gn:** 1 L a minute for every channel (E-400), each pump able to carry the whole room; power at 50 and 100 kPa must stay inside E-386's 2.14 kW.

## 2. Commons condensate (HOLD 182)
- Steam and breath: the galley water that does not leave as wastewater (E-488) is an upper bound for steam, over 6 h of cooking [CL]; breath and sweat at 1.85 kg a day for each of 15 people (BVAD), all in C1 at a meal.
- **Duty rule:** the heat in the steam comes from the cooking power that E-191 already counts, so only the crew's own moisture is added to the coil.
- **Path options:** A to TK-WW-C1 through an air gap and on to the habitat; B to a crop tank (decoy: kitchen grease and detergent, untested for roots, E-187 K3). A passes if the sump (126 L) and its pump take the worst hour on top of a dishwasher dump.

## 3. Safety feeders (HOLD 184)
E-150's rule: breaker at or above 1.25 x current / 0.886, next standard size from 15 A; aluminium no smaller than 4 AWG (DR-57); drop under 3% on the longest route. Loads: emergency pumps from E-368; each system board 1.0 kW, the top of E-386's band, still a planning value (HOLD 22). Battery breakers carry the whole bus before shedding (E-348). **PASS** if every line fits a named breaker range.

## Controls
- E-486's holds reproduced for tank full and tank empty, all four rooms, 0.1 h.
- E-150's rule reproduces E-C1-02 (1.0 kW, 15 A) and the bus breakers (1,600 A).

## Predictions [CL]
The nutrient tank comes out near 0.7 m3 with a normal level well under half. Every room still holds 100 h. A is chosen. Every safety feeder is 15 or 20 A.

## Reported whichever way it lands.
