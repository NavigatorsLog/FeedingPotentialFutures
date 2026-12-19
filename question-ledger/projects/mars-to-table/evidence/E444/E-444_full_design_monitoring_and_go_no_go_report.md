# E-444: off-site monitoring and the crew go/no-go for the full design and tiers T1 to T3

AI safety gate not yet passed; human review required (DR-25).

**Decision:** DR-167. Christopher, 2026-12-18 19:10: "Extend off-site monitoring and the go/no-go to the full design first"

**Instrument:** prereg_E444.md, inputs_E444.json and run_E444.py, frozen in FROZEN_E444.txt before running. DR-136 inputs rule: PASS.

## Plain-language summary
- **The full farm can be judged from Earth with one rule.**
  - One growth room down out of four is AMBER: food still comes, and the problem is watched.
  - Two rooms down, or any shared system such as power, water or nutrients, is RED.
  - Old data, or a Mars blackout, is UNKNOWN, never "fine".
  - It sorted all eight test cases correctly, including two decoys: a food-store count that hadn't moved in 30 days with crew eating from it, and a room that had gone silent while the others looked fine.
- **On the Moon, the 14-days-GREEN launch rule works as intended.** Crew arrive within days of launch, so what the ground sees at launch is what the crew will find.
- **On Mars, it doesn't, and that is the main finding.**
  - The crew are about 9 months in transit (275 days, from NASA's example mission). The farm's state at launch says little about its state at landing.
  - To launch without the collapse reserve, the farm would have to be planted and running with no crew for at least 289 days before they arrive. That is 157 to 182 days earlier than our current pre-planting plan (107 to 132 days).
  - Otherwise the crew carry the reserve.
- **Reserve per tier, shown both ways (DR-166):**

| Tier | Grown share | Without | With |
|---|---|---|---|
| T1, 4 crew | 10% | 0 | 26 kg |
| T2, 4 crew | 25% | 0 | 65 kg |
| T3, 4 crew | 100% | 0 | 260 kg |
| Full design, 15 crew | 50.7% | 0 | 0.50 t |

## Part 1: the system rule
**Inputs:** 4 growth rooms, each reporting as T0 does, and the shared systems: power, water, nutrient stock, residue loop, heater gas bank, harvest cell and food store.

**Rule:**
- UNKNOWN if data are older than 24 h or the link is blacked out.
- A silent room counts as RED.
- RED if any shared system is RED, 2 or more rooms are RED, or the food store is below its red level.
- AMBER if exactly 1 room is RED, any channel is AMBER, or the food store has been flat for more than 7 days with crew present.
- GREEN otherwise.

All 8 cases matched: PASS.

| Case | Expected | Got |
|---|---|---|
| Healthy | GREEN | GREEN |
| One room's lights failed | AMBER | AMBER |
| Two rooms failed | RED | RED |
| Power bus fault | RED | RED |
| Data 5 days old | UNKNOWN | UNKNOWN |
| Mars blackout | UNKNOWN | UNKNOWN |
| Decoy: stuck food-store counter | AMBER | AMBER |
| Decoy: one silent room | AMBER | AMBER |

## Part 2: go/no-go by destination
| Destination | Does the launch-time state predict arrival? | GO without the reserve needs | GO with the reserve |
|---|---|---|---|
| Moon, T1 to T3 and the full Moon base | Yes (days of transit) | GREEN for 14 days, a camera check, and a last check before landing | Always allowed |
| Mars, full design | No (275 days of transit) | The farm planted and running uncrewed at least 289 days before arrival: 157 to 182 days earlier than E-047's lead. That means about 10 months of robotic tending, harvest and food storage, with conjunction blackouts during which the state is UNKNOWN | Always allowed: 0.50 t for 15 crew |
| Earth twin | Yes | No crew life depends on it; run as training | n/a |

**Control:** the reserve formula gives 33 kg per person at the full design's 50.7% grown share. PASS.

## What this asks of the design
- **Mars, pick one:**
  - (a) carry the 0.50 t reserve on every crew flight; or
  - (b) start the farm at least 289 days before arrival and prove it can run that long uncrewed. That is a new autonomy requirement, beyond T0's 21 days.
  - Both are reported, per DR-166.
- **Moon:** the launch rule stands as written in E-440.
- **Every tier:** the food store needs its own sensor (days on hand) and a red level. Its value is still to be set [CL].

## Limits
- Reserve per tier is scaled in proportion to grown share [CL]. T3's 260 kg assumes the same replant gap as the full design.
- The 275-day transit is derived from NASA's 850-day example mission, not our own trajectory.
- The classifier was tested on synthetic cases; its limits are Claude's choice.
- Maturity 1.
