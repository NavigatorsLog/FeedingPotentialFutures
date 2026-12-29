# E-485 amendment A4: the decoy's coolant (written before any result was printed or saved)
AI safety gate not yet passed; human review required (DR-25). 2026-12-28.

- **What happened:** run_E485.py stopped inside the decoy (B6). With 30% more wheat in G4, HFE-7200 needs a pipe larger than any listed size, so the rebuilt E-195 raised an error. HFE-7200 was ruled out in E-195 and is not used. Nothing was printed or written before the stop.
- **Change:** the decoy runs E-195 with water, the coolant in use, and the ethylene glycol decoy the script needs for its own check. That makes the decoy harder to fail, not easier. The real plan still runs all five liquids.
