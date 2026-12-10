# WW-D-029: Gas systems fabricator, deep walk (QUARANTINE, v4)

AI safety gate not yet passed; human review required (DR-25). Workforce Walkthrough v4 deep walk, not part of the design record (PROTOCOL_v3.md, PROTOCOL_v4.md). Written by Claude [CL] after the test list was sealed (e592238f). Trade practice is marked [CL]; it is general knowledge, not a design claim. Role WW-R-057.

## Capability card (WW-C)
- **Touches (L2):** oxygen cylinders and regulator outside the twin lock [D-408]; gas banks at least 10 m from any shell [D-400].
- **Checks the trade makes (L3):** oxygen-service cleanliness, pressure rating, relief, leak test [CL].
- **Numbers those checks need (L4):** stored quantity and pressure per gas, cleanliness level [CL].

## Chains
### 1. Clean oxygen components (Obligation)
- **L1 Task:** Clean oxygen components.
- **L2 Thing:** regulators, valves and lines for oxygen [D-408].
- **L3 Check:** parts in oxygen service must be cleaned to an oxygen-cleanliness standard before assembly [CL].
- **L4 Basis needed:** the cleanliness standard and how it is verified.
- **Finding:** The record does not name an oxygen-service cleaning standard. (WW-N-0123, L4, Obligation)

### 2. Build a gas bank (Process)
- **L1 Task:** Build a gas bank.
- **L2 Thing:** the banks set apart from the shells [D-400].
- **L3 Check:** each bank's pressure rating and relief come from what it stores [CL].
- **L4 Basis needed:** the quantity and pressure each bank stores, per gas.
- **Finding:** D-400 places the banks; their stored quantities and pressures are not on the sheets read. (WW-N-0124, L4, Process)

### 3. Leak-test the lock breathing supply (Responsibility)
- **L1 Task:** Leak-test the lock breathing supply.
- **L2 Thing:** cylinders to masks via a back-pressure regulator [D-408].
- **L3 Check:** an oxygen supply line needs a leak rate limit [CL].
- **L4 Basis needed:** the allowed leak rate.
- **Finding:** not pursued to a need in this walk; the basis may already be in the record [CL].
