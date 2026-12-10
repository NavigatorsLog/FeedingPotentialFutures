# WW-D-028: Fluid and mechanical systems fabricator, deep walk (QUARANTINE, v4)

AI safety gate not yet passed; human review required (DR-25). Workforce Walkthrough v4 deep walk, not part of the design record (PROTOCOL_v3.md, PROTOCOL_v4.md). Written by Claude [CL] after the test list was sealed (e592238f). Trade practice is marked [CL]; it is general knowledge, not a design claim. Role WW-R-056.

## Capability card (WW-C)
- **Touches (L2):** module coolant half loops in water [D-321]; drain-down valves that open with no power on falling water temperature [D-321]; underfloor tanks TK-NS-Gn [D-400].
- **Checks the trade makes (L3):** pressure test, cleanliness, valve set points, transport state [CL].
- **Numbers those checks need (L4):** test pressure, valve opening temperature and tolerance, freeze limits [CL].

## Chains
### 1. Factory-test the passive drain valves (Obligation)
- **L1 Task:** Factory-test the passive drain valves.
- **L2 Thing:** valves that open on falling water temperature with no power [D-321 detail A].
- **L3 Check:** each valve is tested at its opening temperature before it ships [CL].
- **L4 Basis needed:** the opening temperature and its tolerance.
- **Finding:** not pursued to a need in this walk; the basis may already be in the record [CL].

### 2. Ship the coolant loops (Responsibility)
- **L1 Task:** Ship the coolant loops.
- **L2 Thing:** water-filled half loops; water is the only liquid that passed [D-321, E-195].
- **L3 Check:** a water loop shipped full can freeze in transit [CL].
- **L4 Basis needed:** whether loops ship dry or filled, and the temperatures they see in transit.
- **Finding:** The record sizes the loops for use; it does not say how they travel. (WW-N-0122, L4, Responsibility)

### 3. Clean a nutrient tank (Curiosity)
- **L1 Task:** Clean a nutrient tank.
- **L2 Thing:** TK-NS-Gn underfloor [D-400].
- **L3 Check:** tank cleanliness and coating must suit nutrient solution and food contact [CL].
- **L4 Basis needed:** the tank material and lining.
- **Finding:** not pursued to a need in this walk; the basis may already be in the record [CL].
