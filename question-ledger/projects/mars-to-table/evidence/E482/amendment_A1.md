# E-482 amendment A1 (written after the first run was seen)
AI safety gate not yet passed; human review required (DR-25). 2026-12-28.

- **What happened:** the first run found no winner. The far-end bays gave 1,036 places for 1,031 needed, yet 5 were "left over" in G1 while G4 had 10 empty.
- **Fault:** the search in run_E482.py is greedy and chains at most two moves. The case needs three: sweet potato G1 to G2, peanut G2 to G3, wheat G3 to G4. So "left over" was an upper limit, not an answer.
- **Change:** C1 is now answered exactly, by a whole-number program (every crop placed only in rooms that already grow it, no room over its places). Rules, places, options, masses and the area basis are unchanged.
- **This change can favour the option I predicted.** So: (a) every option is re-run, not just that one; (b) a second method, a hand-coded flow search, must agree on every option; (c) a planted case one place short in total must fail in both; (d) a planted case with enough places in total but in a room that can't take the crop must fail in both.
- The first result stays on file as results_E482_first_run.json.
