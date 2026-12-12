# E-395 preregistration: close E-394's open Earth power checks (DR-130)

AI safety gate not yet passed; human review required (DR-25).

Date: 2026-12-11. Decision DR-130 (Christopher, 20:03): "Close the open power checks: compare the station's 2,500 A with the main bus rating, add battery recharge to the standby rectifier check, and name the standby chiller on the chiller sheet."

## Instruments (fixed before running)
- **D-205 bus schedule** (as published in Rev FH): MDP-01 main bus peak 357.0 kW, 2,349 A; main breaker frame 4,000 A.
- **E-394 results:** worst dc survival load 42.95 kW; worst generator running load 64.2 kW.
- **E-348 battery:** two units, 105.6 kWh nameplate each, 60.8% usable.
- **Charge efficiency:** 95% [CL].
- **Standby recharge rule [CL]:** the ride-through chargers are limited so the 100 kW generator stays at or below 80% at the worst survival load. On utility power, PCS-E-01 does the recharging.

## Decision rules
- **R1a:** PCS-E-01 with all channels running stays at or below MDP-01's 4,000 A breaker frame.
- **R1b:** PCS-E-01 with one channel out carries MDP-01's 357 kW peak.
  - If not, take the first option that passes: 5 x 100 kW, then 4 x 125 kW [CL].
  - E-394's R1 used the 288.4 kW connected design load. This check uses the bus schedule's peak.
- **R2:** one REC-E-SB channel carries the worst dc survival load plus the recharge limit.
  - If not, raise the channel rating in 10 kW steps until it passes.
  - Report the full-recharge time from empty on standby.
- **R3 (drawing, Rev FI):**
  - D-409 names CH-E-01 as the standby chiller: soft start, fed from PNL-E-SB on D-202.
  - D-202 carries any resized channel ratings.
  - A control rebuild equals Rev FH.
  - Only D-202, D-409 and the revision records change.
  - Checker D1 to D20 all 0.
- **R4:** answers not carried forward are re-recorded and pass a two-reviewer blind review with the decoy caught.

## Controls
- **C1:** the D-205 values are read back exactly.
- **C2:** E-394's 300 kW and 2,500 A are reproduced.

The outcome is reported whichever way it lands, including any correction to E-394.
