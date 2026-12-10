# WW-D-033: Qualification test engineer, deep walk (QUARANTINE, v4)

AI safety gate not yet passed; human review required (DR-25). Workforce Walkthrough v4 deep walk, not part of the design record (PROTOCOL_v3.md, PROTOCOL_v4.md). Written by Claude [CL] after the test list was sealed (e592238f). Trade practice is marked [CL]; it is general knowledge, not a design claim. Role WW-R-032.

## Capability card (WW-C)
- **Touches (L2):** every flight assembly: vibration, vacuum, thermal and life tests (roster).
- **Checks the trade makes (L3):** qualification levels and durations; life margin [CL].
- **Numbers those checks need (L4):** launch load spectra, thermal range, required operating life [CL].

## Chains
### 1. Plan the vibration test of a growth module (Process)
- **L1 Task:** Plan the vibration test of a growth module.
- **L2 Thing:** a flight module [D-400].
- **L3 Check:** qualification levels come from the launch vehicle's load environment plus margin [CL].
- **L4 Basis needed:** the launch vehicle and its load environment.
- **Finding:** The record does not name a launch vehicle or its load environment. (WW-N-0130, L4, Process)

### 2. Plan the life test of the harvest drives (Responsibility)
- **L1 Task:** Plan the life test of the harvest drives.
- **L2 Thing:** gantry and drum drives [D-411].
- **L3 Check:** life tests run to a required life with margin [CL].
- **L4 Basis needed:** the required operating hours and cycles over the mission.
- **Finding:** TP-10 reports run hours; no required life is stated. (WW-N-0131, L4, Responsibility)

### 3. Plan thermal tests for outside equipment (Obligation)
- **L1 Task:** Plan thermal tests for outside equipment.
- **L2 Thing:** gas banks and the emergency loop outside [D-400, D-331].
- **L3 Check:** outside parts are tested across the site temperature range [CL].
- **L4 Basis needed:** each site's temperature range.
- **Finding:** not pursued to a need in this walk; the basis may already be in the record [CL].
