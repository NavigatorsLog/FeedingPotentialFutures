# WW-D-025: Electrical assembly technician, deep walk (QUARANTINE, v4)

AI safety gate not yet passed; human review required (DR-25). Workforce Walkthrough v4 deep walk, not part of the design record (PROTOCOL_v3.md, PROTOCOL_v4.md). Written by Claude [CL] after the test list was sealed (e592238f). Trade practice is marked [CL]; it is general knowledge, not a design claim. Role WW-R-017.

## Capability card (WW-C)
- **Touches (L2):** panel converters, one per section [D-205, DR-68]; 160 V dc feeders in aluminium [D-205, DR-57]; harvest cell wiring [D-412].
- **Checks the trade makes (L3):** enclosure heat rise, terminations, insulation, bonding, cable flex [CL].
- **Numbers those checks need (L4):** converter losses, enclosure cooling at low pressure, bend radius and flex cycles [CL].

## Chains
### 1. Build a panel converter enclosure (Curiosity)
- **L1 Task:** Build a panel converter enclosure.
- **L2 Thing:** a 160 to 120 V converter in its box [DR-68, D-205].
- **L3 Check:** the box must shed its heat; thin air cools less, as D-205's breaker derating of 0.886 shows for breakers [D-205].
- **L4 Basis needed:** each converter's losses and the cooling path at 56.5 kPa.
- **Finding:** D-205 derates breakers for thin air; no converter loss or enclosure cooling figure appears. (WW-N-0117, L4, Curiosity)

### 2. Make the gantry cable run (Responsibility)
- **L1 Task:** Make the gantry cable run.
- **L2 Thing:** ETFE cables in steel carriers [TP-10] on a gantry travelling 6.45 by 2.71 m [D-411].
- **L3 Check:** moving cables need a flex-life and bend-radius rating for the stroke and cycles [CL].
- **L4 Basis needed:** the number of gantry cycles over the mission and the cable's flex rating.
- **Finding:** not pursued to a need in this walk; the basis may already be in the record [CL].

### 3. Bond the 160 V dc system (Obligation)
- **L1 Task:** Bond the 160 V dc system.
- **L2 Thing:** panels, racks and vessel shells.
- **L3 Check:** a dc system needs a defined earthing and bonding scheme so faults are detected and cleared [CL].
- **L4 Basis needed:** the earthing arrangement (earthed or floating) the protection assumes.
- **Finding:** The record's protection sheet [D-207] is the place for it; whether the dc system is earthed or floating needs checking against it. (WW-N-0118, L4, Obligation)
