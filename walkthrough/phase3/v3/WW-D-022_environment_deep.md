# WW-D-022: Environment, health and safety officer, deep walk (QUARANTINE, v3)

AI safety gate not yet passed; human review required (DR-25). Workforce Walkthrough v3 deep walk, not part of the design record (PROTOCOL_v3.md). Written by Claude [CL] after the test list was sealed (9c38a0af). Trade practice is marked [CL]; it is general knowledge, not a design claim. Role WW-R-030.

## Capability card (WW-C)
- **Touches (L2):** gas monitors; 34% O2 room; H2S and methane at TP-12; TP-28 exclusion zone; water mist and smoke detection [TP-02, TP-17].
- **Checks the trade makes (L3):** alarm set points against exposure limits; ventilation rates; exclusion distances; fire suppression coverage [CL trade].
- **Numbers those checks need (L4):** expected gas release rates, room volumes and air changes, stored energy, suppression water and duration [CL trade].

## Chains
### 1. Set the H2S alarm at TP-12 (Obligation)
- **L1 Task:** Set the H2S alarm at TP-12.
- **L2 Thing:** the fume hood and monitor [TP-12].
- **L3 Check:** alarm levels must stay below occupational limits given the release rate and the hood capture [CL].
- **L4 Basis needed:** the digester's possible H2S release rate.
- **Finding:** The record gives the digester loading [TP-12] but no expected H2S or methane release rate. (WW-N-0110, L4, Obligation)

### 2. Size TP-28's exclusion zone (Responsibility)
- **L1 Task:** Size TP-28's exclusion zone.
- **L2 Thing:** stored energy in the chamber under external pressure [TP-28].
- **L3 Check:** the zone distance comes from the stored energy and failure mode [CL].
- **L4 Basis needed:** the stored-energy calculation.
- **Finding:** TP-28 says to size the zone for the stored energy; the energy value is not in the record. (WW-N-0111, L4, Responsibility)

### 3. Approve fire suppression in the 34% O2 room (Process)
- **L1 Task:** Approve fire suppression in the 34% O2 room.
- **L2 Thing:** water mist WM-Gn [TP-02].
- **L3 Check:** coverage, water quantity and duration for the room [CL].
- **L4 Basis needed:** the twin room's mist design: nozzle count, water and supply duration.
- **Finding:** TP-02 tests mist performance; the twin room's installed mist design is not stated. (WW-N-0112, L4, Process)
