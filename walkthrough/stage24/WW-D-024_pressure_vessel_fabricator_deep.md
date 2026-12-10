# WW-D-024: Pressure vessel fabricator, deep walk (QUARANTINE, v4)

AI safety gate not yet passed; human review required (DR-25). Workforce Walkthrough v4 deep walk, not part of the design record (PROTOCOL_v3.md, PROTOCOL_v4.md). Written by Claude [CL] after the test list was sealed (e592238f). Trade practice is marked [CL]; it is general knowledge, not a design claim. Role WW-R-016.

## Capability card (WW-C)
- **Touches (L2):** growth module vessels and the spine [D-400]; flight vessels are tested by P3 [TP-28].
- **Checks the trade makes (L3):** material certificate, weld procedure and welder qualification, dimensional tolerance, proof test [CL].
- **Numbers those checks need (L4):** design pressure, material and thickness, joint efficiency, out-of-roundness limit, proof factor [CL].

## Chains
### 1. Roll and weld a growth module shell (Process)
- **L1 Task:** Roll and weld a growth module shell.
- **L2 Thing:** the vessel schedule's diameters [D-400].
- **L3 Check:** weld procedure and joint efficiency must match the design's thickness calculation [CL].
- **L4 Basis needed:** the shell material, design thickness and joint efficiency the calculation assumed.
- **Finding:** D-400 schedules diameters and volumes; the record gives no flight vessel material specification or weld procedure. (WW-N-0115, L4, Process)

### 2. Check out-of-roundness before proof (Curiosity)
- **L1 Task:** Check out-of-roundness before proof.
- **L2 Thing:** the finished shell.
- **L3 Check:** shells carrying pressure differences need a roundness limit [CL; TP-28 checks this for the twin chamber].
- **L4 Basis needed:** the out-of-roundness tolerance for flight vessels.
- **Finding:** TP-28 sets roundness checks for the twin chamber only. (WW-N-0116, L4, Curiosity)

### 3. Proof-test a flight vessel (Obligation)
- **L1 Task:** Proof-test a flight vessel.
- **L2 Thing:** the P3 test [TP-28 reference].
- **L3 Check:** proof pressure, medium and hold time must be fixed before the test [CL; common rule 1].
- **L4 Basis needed:** the proof factor and test medium.
- **Finding:** not pursued to a need in this walk; the basis may already be in the record [CL].
