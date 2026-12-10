# WW-D-023: Procurement and supply planner, deep walk (QUARANTINE, v4)

AI safety gate not yet passed; human review required (DR-25). Workforce Walkthrough v4 deep walk, not part of the design record (PROTOCOL_v3.md, PROTOCOL_v4.md). Written by Claude [CL] after the test list was sealed (e592238f). Trade practice is marked [CL]; it is general knowledge, not a design claim. Role WW-R-015.

## Capability card (WW-C)
- **Touches (L2):** flight hardware for every system, bought to drawings marked concept, not for construction [D-400, D-411].
- **Checks the trade makes (L3):** that a supplier's datasheet meets the environment the part will see [CL].
- **Numbers those checks need (L4):** pressure, oxygen, temperature, vibration and life the part must meet [CL].

## Chains
### 1. Order the harvest gantry drives (Process)
- **L1 Task:** Order the harvest gantry drives.
- **L2 Thing:** gantry drives rated 0.5 and 0.3 m/s, peak 1.5 kW [D-411]; tested to fault at 37% O2 [TP-10].
- **L3 Check:** a supplier must certify the motor for its use; standard datasheets assume sea-level air [CL].
- **L4 Basis needed:** a purchase specification stating pressure, oxygen, temperature, vibration and life for each bought part.
- **Finding:** The drawings give ratings; the record has no purchase specification that tells a supplier the environment a part must survive. (WW-N-0113, L4, Process)

### 2. Order flight spares (Responsibility)
- **L1 Task:** Order flight spares.
- **L2 Thing:** the 2.0 t reserve [DR-91] and the parts on D-411.
- **L3 Check:** spares quantities come from failure rates and the time until resupply [CL].
- **L4 Basis needed:** failure rates for each part and the resupply interval.
- **Finding:** Reliability is reported from TP-10 run hours for HOLD 98 [TP-10]; no failure rates or spares quantities for flight are in the record. (WW-N-0114, L4, Responsibility)

### 3. Qualify a supplier (Obligation)
- **L1 Task:** Qualify a supplier.
- **L2 Thing:** the vendor for aluminium feeder cable [D-205, DR-57].
- **L3 Check:** the supplier's process and lot traceability are checked before parts fly [CL].
- **L4 Basis needed:** which suppliers are qualified and against which standard.
- **Finding:** not pursued to a need in this walk; the basis may already be in the record [CL].
