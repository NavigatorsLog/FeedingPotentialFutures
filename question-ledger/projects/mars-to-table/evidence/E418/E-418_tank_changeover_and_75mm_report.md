# E-418: automatic gas-bank changeover (adopted) and 75 mm aerogel (compared), OI-548 re-run

AI safety gate not yet passed; human review required (DR-25).

Date 2026-12-17. Decision DR-148. Preregistration prereg_E418.md, inputs and script frozen before the run (FROZEN_E418.txt). Drawing Rev FO (D-340).

## Decision (DR-148)
Christopher, 2026-12-17 20:59: "Add the automatic tank changeover and inside gauge and keep 50 mm but run both, to see if that biggest margin is what it looks like or if there is more to consider"

## Plain-language summary
- **With the changeover, 50 mm passes the rule.** Running out of gas is no longer an outside repair: the heater switches itself from bank A to bank B, as hospital oxygen manifolds do. The longest repair is now a part swap outside (a pilot light, a valve, or the new changeover itself), about 4.1 hours. 4.1 + 2 = 6.1 hours, inside the 6.7-hour hold, with about 0.6 hours to spare.
- **But that margin is thin, and it holds only on my central estimates.** On the high estimates the longest repair is 7.5 hours and 50 mm falls 2.8 hours short.
- **The bigger margin is real, and it is the only option that survives my high estimates.** With the changeover and 75 mm together:
  - the spare time is 4.0 hours on the central estimates and still 0.6 hours on the high ones;
  - the same gas tanks last about 150 hours instead of 100.
- **There is more to consider with 75 mm, and it cuts both ways:**
  - **Mass:** 4.6 to 5.0 t more per base.
  - **Heat:** thicker insulation keeps about 3.7 kW per room (14.7 kW per base) more heat in on a cold Mars night. When the lights are on, the cooling loops must carry that heat away instead, about 5% of the food system's 283.4 kW design load. When the room is dark, it is heating the room no longer needs. ~~Whether the radiators have that margin has not been checked.~~ Corrected in E-420 (2026-12-18): the loops and radiators were sized with no credit for heat lost through the shell, so 75 mm adds nothing to their design load.
- **One thing could undo option B:** both banks running empty. That is ruled out by an operating rule (refill a bank as soon as "reserve in use" shows; read the gauges daily). If that rule is broken, the tank swap is back and 50 mm fails again.
- **New parts from B:** 8 changeover units (4 rooms x 2 gases) and 8 inside indicators. The changeover is a new part that can fail, and it is counted as a case.

## Results
| Run | Longest central repair | Spare time on central | Spare time on high | Verdict by OI-548 |
|---|---|---|---|---|
| C1 control: E-417 without changeover | 5.12 h (tank swap) | -0.38 h | -4.77 h | 75 mm (reproduces E-417): PASS |
| **B: changeover, 50 mm (adopted)** | 4.12 h (pilot, valve, changeover) | **+0.62 h** | -2.77 h | keep 50 mm |
| B, if both banks can run empty | 5.12 h | -0.38 h | -4.77 h | 75 mm |
| **C: changeover and 75 mm** | 4.12 h | **+4.00 h** | **+0.61 h** | holds |
| C, if both banks can run empty | 5.12 h | +3.00 h | -1.39 h | holds on central only |

Decoys: "bank A empties under B" and "power lost, heater working" were both excluded by the case filter: PASS.

## Other effects of 75 mm (worked out as preregistered)
| Effect | Value |
|---|---|
| Net added mass per base | 4.61 to 4.97 t (E-401) |
| Shell heat loss per room at a -100 degC night sink, room at 20 degC | 11.02 kW at 50 mm; 7.35 kW at 75 mm; difference 3.67 kW |
| Difference per base | 14.69 kW: more for the cooling loops while lit; less heating needed while dark |
| Heater endurance on the same gas | about 150 h instead of 100 h (conduction only [CL]) |

## Why hospital manifolds are a fair model
Hospital oxygen supply uses the same idea. Banks are split into primary and reserve, the manifold switches automatically when the primary is depleted, and lamps show which bank is in use, ready or empty (SRC-221). Some units keep supplying gas through a power failure until both banks are empty (SRC-222). Typical systems also keep a third, emergency source (SRC-223). That is a further option, not adopted here.

## What this means
- **B is adopted, and 50 mm stays, as decided.**
  - It rests on the central repair estimates and on the refill rule.
  - The cheapest way to make it trustworthy is to time real suited part swaps on a mock-up of the heater's outside parts. That would replace my estimates with measurements.
- **C gives the only margin that survives my own high estimates.** Its price is mass and a heat-balance question that has not been checked.

## Follow-up
- **OI-548:**
  - B adopted.
  - Two things still to do:
    - measure suited repair times on a heater mock-up (a test procedure is not yet written);
    - ~~if C is ever chosen, check the cooling loops can take another 3.7 kW per room.~~ Done in E-420: they can.
- The refill rule ("refill a bank when reserve-in-use shows; read the gauges daily") goes into the operating rules with the night rule (DR-138).

## Limits
- Maturity 1. Step times are mostly Claude's estimates [CL], from E-417.
- The shell-loss figure is conduction only, at the coldest night sink.
- The changeover units are not yet sized for oxygen service at Mars temperatures. The hospital units are an analog, not a qualified part.

## Sources
- SRC-221 BeaconMedaes Lifeline automatic changeover manifold manual: primary and secondary banks, automatic switch when primary is depleted, status lamps.
- SRC-222 DRE MG0194 medical gas manifold (NFPA 99): keeps supplying through a power failure until both banks are depleted; "Reserve in Use" alarm.
- SRC-223 BCcampus Plumbing 4A, Install medical gas systems: two-sided supply with automatic changeover plus a third emergency source.
- E-401, E-417, D-340, D1 summary (283.4 kW).
