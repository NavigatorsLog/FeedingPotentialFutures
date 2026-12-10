# WW-D-018: Fluids and plumbing technician, deep walk (QUARANTINE, v3)

AI safety gate not yet passed; human review required (DR-25). Workforce Walkthrough v3 deep walk, not part of the design record (PROTOCOL_v3.md). Written by Claude [CL] after the test list was sealed (9c38a0af). Trade practice is marked [CL]; it is general knowledge, not a design claim. Role WW-R-022.

## Capability card (WW-C)
- **Touches (L2):** nutrient loops, condensate recovery with load-celled tanks [TP-16], coolant loop G4 with a 2.6 L bottle at 10 MPa [TP-13], chamber wall penetrations [TP-28].
- **Checks the trade makes (L3):** pipe and fitting pressure rating; pump duty point; filter size and pressure drop; thermal expansion; penetration seal rating [CL trade].
- **Numbers those checks need (L4):** design flow, head loss, working and test pressure, fluid temperature range, materials compatibility [CL trade].

## Chains
### 1. Choose and install a nutrient pump for a grow room (Process)
- **L1 Task:** Choose and install a nutrient pump for a grow room.
- **L2 Thing:** the room's nutrient supply line.
- **L3 Check:** the pump's duty point must meet the flow at the line's head [CL].
- **L4 Basis needed:** the room's design flow and the line's head loss.
- **Finding:** No nutrient flow rates or head-loss calculation for the twin rooms are in the record. (WW-N-0097, L4, Process)

### 2. Fit a filter in the TP-12 return (Curiosity)
- **L1 Task:** Fit a filter in the TP-12 return.
- **L2 Thing:** the 5 um filter [TP-12, D-501].
- **L3 Check:** the filter housing must pass the flow with an acceptable pressure drop and be changeable without stopping the loop [CL].
- **L4 Basis needed:** the return flow and the allowed pressure drop.
- **Finding:** TP-12 names the filter size but not the flow it must pass. (WW-N-0098, L4, Curiosity)

### 3. Pressure-test the G4 half loop before TP-13 (Obligation)
- **L1 Task:** Pressure-test the G4 half loop before TP-13.
- **L2 Thing:** the loop and its 2.6 L bottle at 10 MPa, soaked to -40 °C [TP-13].
- **L3 Check:** the test pressure, and that every fitting is rated for it at the low temperature [CL].
- **L4 Basis needed:** the loop's design pressure and minimum design temperature for its parts.
- **Finding:** TP-13 states the bottle pressure and soak; the record has no rated design pressure and temperature for the loop's fittings. (WW-N-0099, L4, Obligation)

### 4. Seal a nutrient line through the chamber wall (Responsibility)
- **L1 Task:** Seal a nutrient line through the chamber wall.
- **L2 Thing:** a wall penetration in VC-E-01 [TP-28].
- **L3 Check:** the penetration seal must hold the outside-pressure load and the allowed leak rate [CL].
- **L4 Basis needed:** the leak budget per penetration that keeps the pumps' one-out margin [TP-28 rule 4, G203].
- **Finding:** The record gives a total margin, not a leak budget per penetration. (WW-N-0100, L4, Responsibility)
