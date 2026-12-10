# WW-D-017: High-voltage electrician, deep walk (QUARANTINE, v3)

AI safety gate not yet passed; human review required (DR-25). Workforce Walkthrough v3 deep walk, not part of the design record (PROTOCOL_v3.md). Written by Claude [CL] after the test list was sealed (9c38a0af). Trade practice is marked [CL]; it is general knowledge, not a design claim. Role WW-R-021.

## Capability card (WW-C)
- **Touches (L2):** essential buses ESB-01 and ESB-02, transfer switches, standby generator, MDP-01 [D-202, TP-27]; dc circuits with arc detection at 160 V [TP-08].
- **Checks the trade makes (L3):** breaker and cable ratings against load and fault current; selective tripping; arc-flash labelling; earthing; generator step-load capacity [CL trade].
- **Numbers those checks need (L4):** load per circuit, prospective fault current, motor starting currents, cable lengths and voltage drop, generator transient response [CL trade].

## Chains
### 1. Set the breaker for the chamber vacuum pump circuit (Process)
- **L1 Task:** Set the breaker for the chamber vacuum pump circuit.
- **L2 Thing:** the pump motor and its breaker on an essential bus [TP-28, G203].
- **L3 Check:** the breaker must carry the pump's starting current without tripping and clear a fault [CL].
- **L4 Basis needed:** the pump's motor rating and starting current, and the fault level at the bus.
- **Finding:** The record sizes the pumps by holding pressure with one out [G203] but gives no motor rating or starting current for the twin. (WW-N-0093, L4, Process)

### 2. Label the essential buses for arc-flash hazard (Obligation)
- **L1 Task:** Label the essential buses for arc-flash hazard.
- **L2 Thing:** ESB-01, ESB-02 and MDP-01 [D-202].
- **L3 Check:** a qualified electrician will not open a live panel without a hazard label and boundary [CL].
- **L4 Basis needed:** the prospective fault current and clearing times at each bus.
- **Finding:** No fault-current study for the twin power system is in the record. (WW-N-0094, L4, Obligation)

### 3. Witness TP-27's largest load step (Curiosity)
- **L1 Task:** Witness TP-27's largest load step.
- **L2 Thing:** generator, transfer switch, survival loads of 32 to 43 kW, 47.5 kW with the commons [TP-27, D-202, E-091].
- **L3 Check:** the generator must pick up the largest single block without voltage dropping below the drives' limits [TP-27 rule 2].
- **L4 Basis needed:** which loads start together after a transfer and their combined starting kVA.
- **Finding:** TP-27 names the limit but the record has no start sequence or block list for re-energizing loads after transfer. (WW-N-0095, L4, Curiosity)

### 4. Terminate a 160 V dc arc-detected circuit (Responsibility)
- **L1 Task:** Terminate a 160 V dc arc-detected circuit.
- **L2 Thing:** dc arc detector, connectors and aluminium joints [TP-08].
- **L3 Check:** connector and lug ratings for the conductor material and current [CL].
- **L4 Basis needed:** the dc circuit currents and conductor sizes at the twin.
- **Finding:** TP-08 tests the detector and joints; the twin's dc circuit list with currents is not in the record. (WW-N-0096, L4, Responsibility)
