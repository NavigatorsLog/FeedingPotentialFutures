# WW-D-030: Mechatronics assembler, deep walk (QUARANTINE, v4)

AI safety gate not yet passed; human review required (DR-25). Workforce Walkthrough v4 deep walk, not part of the design record (PROTOCOL_v3.md, PROTOCOL_v4.md). Written by Claude [CL] after the test list was sealed (e592238f). Trade practice is marked [CL]; it is general knowledge, not a design claim. Role WW-R-058.

## Capability card (WW-C)
- **Touches (L2):** gantry, elevators, drum and tools [D-411, D-414].
- **Checks the trade makes (L3):** alignment, lubrication, drive sizing, run-in [CL].
- **Numbers those checks need (L4):** rail deflection limits, lubricant compatibility, cycle counts [CL].

## Chains
### 1. Align the gantry rails (Process)
- **L1 Task:** Align the gantry rails.
- **L2 Thing:** travel 6.45 by 2.71 m, gantry 398 to 531 kg [D-411].
- **L3 Check:** the rails must stay within a straightness and deflection limit under load [CL].
- **L4 Basis needed:** the allowed rail deflection and alignment tolerance.
- **Finding:** D-411 gives the gantry's mass and travel; no rail stiffness or alignment tolerance is given. (WW-N-0125, L4, Process)

### 2. Lubricate the drives and bearings (Obligation)
- **L1 Task:** Lubricate the drives and bearings.
- **L2 Thing:** sealed brushless drives [TP-10].
- **L3 Check:** a lubricant in 37% oxygen must pass the oxygen materials test [D-611; CL].
- **L4 Basis needed:** which lubricants are approved for the enriched air.
- **Finding:** D-611 sets the test; no lubricant is named. (WW-N-0126, L4, Obligation)

### 3. Run in the fruit picker (Curiosity)
- **L1 Task:** Run in the fruit picker.
- **L2 Thing:** picker 24 s per fruit, 18 to 61% success [D-411].
- **L3 Check:** an assembler needs the minimum success rate that counts as working [CL].
- **L4 Basis needed:** the success rate the crew-time budget assumes.
- **Finding:** D-411 states a range; the record does not say which success rate the crew-time estimate needs. (WW-N-0127, L4, Curiosity)
