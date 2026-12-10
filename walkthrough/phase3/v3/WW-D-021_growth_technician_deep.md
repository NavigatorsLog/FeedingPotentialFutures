# WW-D-021: Growth technician, deep walk (QUARANTINE, v3)

AI safety gate not yet passed; human review required (DR-25). Workforce Walkthrough v3 deep walk, not part of the design record (PROTOCOL_v3.md). Written by Claude [CL] after the test list was sealed (9c38a0af). Trade practice is marked [CL]; it is general knowledge, not a design claim. Role WW-R-028.

## Capability card (WW-C)
- **Touches (L2):** racks, lights with PPFD logged each minute, nutrient loops, harvest balances [TP-20].
- **Checks the trade makes (L3):** light level at the canopy, root-zone temperature, nutrient EC and pH, rack load [CL trade].
- **Numbers those checks need (L4):** PPFD targets by crop, heat load from lights, rack and tray weights wet, air flow at the canopy [CL trade].

## Chains
### 1. Load a rack tier with wet potato trays (Responsibility)
- **L1 Task:** Load a rack tier with wet potato trays.
- **L2 Thing:** the upper tier of the six rack rows [TP-20].
- **L3 Check:** the rack's rated load against trays full of wet media and crop [CL].
- **L4 Basis needed:** the rack's design load and the wet tray mass.
- **Finding:** The record does not give rack load ratings or wet tray masses for the twin. (WW-N-0107, L4, Responsibility)

### 2. Check canopy air during a sealed window (Curiosity)
- **L1 Task:** Check canopy air during a sealed window.
- **L2 Thing:** air movement across the canopy [TP-21].
- **L3 Check:** still air in a sealed room can starve leaves of CO2 and overheat them [CL].
- **L4 Basis needed:** the canopy air speed and the room's heat removal with exchange air off.
- **Finding:** The record gives no canopy air speed or cooling capacity for a sealed window. (WW-N-0108, L4, Curiosity)

### 3. Set lights for each crop (Process)
- **L1 Task:** Set lights for each crop.
- **L2 Thing:** fixtures with PPFD logged [TP-20].
- **L3 Check:** each crop's photon target and photoperiod [CL].
- **L4 Basis needed:** BVAD reference conditions [TP-20 control] applied to the twin's fixtures and heights.
- **Finding:** The twin's fixture layout and mounting heights to reach those targets are not in the record. (WW-N-0109, L4, Process)
