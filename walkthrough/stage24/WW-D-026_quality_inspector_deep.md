# WW-D-026: Quality inspector, deep walk (QUARANTINE, v4)

AI safety gate not yet passed; human review required (DR-25). Workforce Walkthrough v4 deep walk, not part of the design record (PROTOCOL_v3.md, PROTOCOL_v4.md). Written by Claude [CL] after the test list was sealed (e592238f). Trade practice is marked [CL]; it is general knowledge, not a design claim. Role WW-R-018.

## Capability card (WW-C)
- **Touches (L2):** every part, against its drawing; every drawing is marked concept, not for construction [D-400].
- **Checks the trade makes (L3):** dimensions within tolerance, material certificates, nonconformance records [CL].
- **Numbers those checks need (L4):** tolerances, acceptance criteria, material limits [CL].

## Chains
### 1. Inspect a delivered rack (Obligation)
- **L1 Task:** Inspect a delivered rack.
- **L2 Thing:** a growth rack.
- **L3 Check:** a part is accepted against a drawing with tolerances [CL].
- **L4 Basis needed:** manufacturing drawings with tolerances and acceptance criteria.
- **Finding:** All sheets are concept drawings; the record has no manufacturing-level drawings or acceptance criteria. (WW-N-0119, L4, Obligation)

### 2. Check a material against the oxygen list (Process)
- **L1 Task:** Check a material against the oxygen list.
- **L2 Thing:** an insulation or tape on a harness [D-611].
- **L3 Check:** materials must meet NASA-STD-6001 Test 1 at 37% [D-611]; the inspector checks the part is the tested material [CL].
- **L4 Basis needed:** a list of approved materials by trade name and lot, to inspect against.
- **Finding:** D-611 states the test requirement; an approved materials list by product does not yet exist. (WW-N-0120, L4, Process)

### 3. Record a nonconformance (Responsibility)
- **L1 Task:** Record a nonconformance.
- **L2 Thing:** a part out of tolerance.
- **L3 Check:** someone with authority dispositions it: use, repair or scrap [CL].
- **L4 Basis needed:** who has that authority.
- **Finding:** not pursued to a need in this walk; the basis may already be in the record [CL].
