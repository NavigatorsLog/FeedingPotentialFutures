# WW-D-020: Test conductor, deep walk (QUARANTINE, v3)

AI safety gate not yet passed; human review required (DR-25). Workforce Walkthrough v3 deep walk, not part of the design record (PROTOCOL_v3.md). Written by Claude [CL] after the test list was sealed (9c38a0af). Trade practice is marked [CL]; it is general knowledge, not a design claim. Role WW-R-024.

## Capability card (WW-C)
- **Touches (L2):** frozen procedures and pass rules [common rules 1 to 6]; instruments; decoys and controls.
- **Checks the trade makes (L3):** the instrument can resolve the pass mark; the decoy is strong enough; the sample size gives the stated confidence [CL trade].
- **Numbers those checks need (L4):** instrument uncertainty, run-to-run spread, the number of independent units needed [CL trade].

## Chains
### 1. Confirm TP-20 can see a 1.4% margin (Curiosity)
- **L1 Task:** Confirm TP-20 can see a 1.4% margin.
- **L2 Thing:** yield measurements against a 0.950 lower bound [TP-20].
- **L3 Check:** the method's run-to-run spread must be small enough for 3 cycles to bound the ratio [CL].
- **L4 Basis needed:** an estimate of cohort-to-cohort spread and the cycles needed.
- **Finding:** TP-20 sets 3 cycles [CL] without a power calculation for the bound. (WW-N-0105, L4, Curiosity)

### 2. Confirm TP-21's analysers can resolve the O2 bar (Process)
- **L1 Task:** Confirm TP-21's analysers can resolve the O2 bar.
- **L2 Thing:** paramagnetic O2 analyser [TP-21].
- **L3 Check:** analyser drift over 48 hours must be small against the daily O2 rise [CL].
- **L4 Basis needed:** the expected O2 rise in the sealed room per window and the analyser's stated drift.
- **Finding:** The record gives the daily crop O2 [E-193] but not the expected concentration change in the twin room's free volume per window. (WW-N-0106, L4, Process)

### 3. Approve a strain-gauge layout for TP-28 (Obligation)
- **L1 Task:** Approve a strain-gauge layout for TP-28.
- **L2 Thing:** gauges at ring frames, openings and saddles [TP-28].
- **L3 Check:** predictions at each gauge are needed for the ±15% rule [TP-28 rule 3].
- **L4 Basis needed:** the engineer's predicted strains.
- **Finding:** These come with HOLD 115's design, which is open. No new need; already an open hold.
