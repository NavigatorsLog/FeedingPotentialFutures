# E-417 preregistration: heater-out repair cases and their times (OI-548, DR-146, DR-147)

AI safety gate not yet passed; human review required (DR-25). Frozen before any search for repair-time evidence; hash in FROZEN_E417.txt. [CL] marks Claude's choices.

## Question
On Mars, how long is the longest credible repair while the power-free heater is not keeping the room warm and room power is also down? Does it, plus a 2 h margin, exceed the coldest room's 50 mm unpowered hold (6.7 h, E-401)?

## The heater, as drawn (D-340, Rev FN)
- **Outside the shell at the module end, in Mars air:**
  - methane and oxygen tanks A and B with refill valves, relief valves, regulators, excess-flow valves, flame arrestors and hand valves;
  - a pilot tank and pilot light, an igniter and a millivolt circuit (no outside power);
  - the burner in the sealed box CMB-Gn, with a flue to the outside.
- **Inside the room:** a pumpless glycol loop (HX-HL-Gn, tank TK-HL-Gn) carries heat to the radiator RP-Gn at tray level. CO and CH4 alarms are inside.

## Cases (fixed now)
A case counts only if the heater cannot keep the room warm **and** room power is down at the same time:

| Case | What fails | Where the work is |
|---|---|---|
| H1 | Pilot or igniter will not light (pilot, igniter, millivolt circuit) | Outside |
| H2 | A gas-line part fails closed (regulator, excess-flow valve tripped, hand or shutoff valve) | Outside |
| H3 | Gas runs out or a tank must be swapped or refilled | Outside |
| H4 | The heat loop inside fails (glycol leak, air lock, radiator damage) | Inside, in a cooling room |
| H5 | Flue or burner box blocked (dust, frost) | Outside |
| H6 | Planned heater service | **Excluded** if an operating rule forbids heater service while room power is down; the rule is proposed, not assumed |

- **D1 decoy, written now:** "room power lost, heater working". The heater covers it, so the case filter must exclude it. If it is included, the run is void.

## Time per case (instrument)
Repair time = detect + diagnose + get to the work + fix + check that heat is flowing.
- **Detect:** the room low-temperature alarm, 0 h.
- **Diagnose:** 0.25 / 0.5 / 1.0 h (low / central / high) [CL].
- **Get to the work:**
  - **Outside cases:** EVA overhead (suit up, checks, any prebreathe, depress, walk to the module end; afterwards ingress), from the sources found by the search below.
  - **H4:** donning cold-room protection, 0.1 / 0.25 / 0.5 h [CL].
- **Fix:** from sources where found; otherwise 0.5 / 1.0 / 2.0 h for a part swap [CL] and 1.0 / 2.0 / 4.0 h for a tank swap or loop refill [CL].
- **Check:** 0.25 / 0.5 / 1.0 h [CL].
- Any value with no source stays marked [CL] and is listed as an assumption in the result.

## Search protocol (fixed)
WebSearch, these queries only, up to 10 results each; NTRS and peer-reviewed sources are preferred:
1. "exploration atmosphere 8.2 psia 34% oxygen prebreathe EVA"
2. "EVA preparation time hours spacesuit checkout donning"
3. "suitport donning time minutes"
4. "ISS EVA timeline preparation hours"
5. "planetary surface EVA airlock depress repress time"
6. "EVA overhead time Mars surface operations"

**Inclusion:** a source states a time, or a range of times, for an EVA preparation or overhead step, from a test, a flight or a NASA design study.

## Control
- **C1:** reproduce the coldest-room 50 mm hold of 6.7 h and the 75 mm hold of 10.1 h from E-401's results file. If this fails, stop.

## Decision rule (OI-548, fixed 2026-12-17 before this run)
- T = the longest central repair time across the counted cases.
- **75 mm** if T + 2 h > 6.7 h; **100 mm** only if T + 2 h > 10.1 h as well; **otherwise keep 50 mm**.
- Also reported:
  - the same test using each case's high estimate;
  - which cases drive the result;
  - design changes that could shorten the longest case, such as reaching the burner box from inside or a second igniter. These are not part of the rule.

## Report
Whichever way it lands. Maturity 1: these are estimates, not measured repairs of this heater.
