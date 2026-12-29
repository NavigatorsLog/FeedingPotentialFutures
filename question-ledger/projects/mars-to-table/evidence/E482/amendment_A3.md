# E-482 amendment A3: G1's air was let through below the frozen limit (written after A2 was seen)
AI safety gate not yet passed; human review required (DR-25). 2026-12-28.

- **Fault:** A2's rule L2 says canopy air 0.2 to 0.7 m/s. run_E482_A2.py tested 0.19, because D-311 prints 0.19 for G1 today. Read as frozen, L2 fails in G1: 0.186 m/s with the new plan, and 0.19 as drawn today. The pass printed by A2 for L2 does not stand.
- **Not a new problem:** the sheet has been under the 0.2 m/s line since E-340, and E-188 marked a low speed in G1 and G2 as a reason to turn down option C. The new plan makes it 2% worse.
- **Plan sent back with one change [CL]:** G1's fans run at the flow that gives 0.20 m/s with 2% to spare, whatever the heat needs.
- **Rule, unchanged but coded as written:** 0.20 to 0.70 m/s in every room, running load within the allowance, ducts at most 25%.
