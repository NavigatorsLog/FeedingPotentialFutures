# WW-D-019: Chamber operator, deep walk (QUARANTINE, v3)

AI safety gate not yet passed; human review required (DR-25). Workforce Walkthrough v3 deep walk, not part of the design record (PROTOCOL_v3.md). Written by Claude [CL] after the test list was sealed (9c38a0af). Trade practice is marked [CL]; it is general knowledge, not a design claim. Role WW-R-023.

## Capability card (WW-C)
- **Touches (L2):** VC-E-01, 7.64 m inside, 10.3 mm, ring-stiffened [TP-28, E-109, E-118]; vacuum pumps [G203]; O2 at 34% [TP-20]; analysers [TP-21].
- **Checks the trade makes (L3):** operating limits within the certified envelope; relief and interlock settings; oxygen enrichment control; emergency repressurization [CL trade].
- **Numbers those checks need (L4):** maximum allowed pressure difference, relief set points, oxygen supply rate and control band, repressurization time [CL trade].

## Chains
### 1. First pump-down after the proof (Obligation)
- **L1 Task:** First pump-down after the proof.
- **L2 Thing:** the chamber at 56.5 kPa inside [TP-20].
- **L3 Check:** the operator needs a signed operating envelope: lowest pressure, rate of change, and what trips [CL].
- **L4 Basis needed:** the code calculation's allowed external pressure and the relief set point.
- **Finding:** TP-28 leaves the proof to the licensed engineer (HOLD 115); no relief or vacuum-breaker set point appears in the record. (WW-N-0101, L4, Obligation)

### 2. Hold 34% oxygen while people work inside (Responsibility)
- **L1 Task:** Hold 34% oxygen while people work inside.
- **L2 Thing:** the room's oxygen control [TP-20].
- **L3 Check:** the oxygen band and what happens when it drifts high [CL].
- **L4 Basis needed:** the oxygen supply rate, the control band and the high-oxygen trip.
- **Finding:** The record states the set point; it gives no control band, supply rate or high-oxygen trip for the twin room. (WW-N-0102, L4, Responsibility)

### 3. Plan an emergency exit for someone inside (Curiosity)
- **L1 Task:** Plan an emergency exit for someone inside.
- **L2 Thing:** the crew lock and masks [D-408].
- **L3 Check:** how long it takes to bring the room or lock to outside pressure for rescue [CL].
- **L4 Basis needed:** the repressurization rate and the air supply that achieves it.
- **Finding:** No repressurization time or air supply for emergency entry or exit at the twin is in the record. (WW-N-0103, L4, Curiosity)

### 4. Check the viewport before a sealed window (Curiosity)
- **L1 Task:** Check the viewport before a sealed window.
- **L2 Thing:** a viewport in the chamber shell [CL: assumed for observation; the record does not say one exists].
- **Finding:** Whether the chamber has viewports for observation is not stated. (WW-N-0104, L2, Curiosity)
