# WW-D-031: Controls and software build technician, deep walk (QUARANTINE, v4)

AI safety gate not yet passed; human review required (DR-25). Workforce Walkthrough v4 deep walk, not part of the design record (PROTOCOL_v3.md, PROTOCOL_v4.md). Written by Claude [CL] after the test list was sealed (e592238f). Trade practice is marked [CL]; it is general knowledge, not a design claim. Role WW-R-059.

## Capability card (WW-C)
- **Touches (L2):** controllers and safety logic: 2-of-3 voting on O2 high [D-612]; SIS-01 switches lights off on loss of a half loop [D-311].
- **Checks the trade makes (L3):** factory acceptance test of every cause and effect; response time; version control [CL].
- **Numbers those checks need (L4):** required trip response times, test cases from the cause and effect [CL].

## Chains
### 1. Write the factory acceptance test (Process)
- **L1 Task:** Write the factory acceptance test.
- **L2 Thing:** the cause and effect matrix [D-600, D-620].
- **L3 Check:** every cause is forced and every effect checked before shipping [CL].
- **L4 Basis needed:** a factory acceptance test plan built from D-600.
- **Finding:** not pursued to a need in this walk; the basis may already be in the record [CL].

### 2. Time a safety trip (Curiosity)
- **L1 Task:** Time a safety trip.
- **L2 Thing:** SIS-01 tripping lights on a lost half loop [D-311].
- **L3 Check:** a trip has a required response time from the hazard it guards [CL].
- **L4 Basis needed:** the required response time for each safety function.
- **Finding:** The record lists safety functions and set points; it gives no required response times. (WW-N-0128, L4, Curiosity)

### 3. Release controller software (Responsibility)
- **L1 Task:** Release controller software.
- **L2 Thing:** the loaded program.
- **L3 Check:** a released program has a version, a record of tests and a sign-off [CL].
- **L4 Basis needed:** who signs software releases.
- **Finding:** not pursued to a need in this walk; the basis may already be in the record [CL].
