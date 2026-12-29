# E-481 amendment A1 (2026-12-28, after the first run)
AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices.

The first run found places for XO-02 and XO-03 and none for XO-01. Reason: rule X2 lets commons furniture move by up to 0.30 m, but my script only let the mushroom room and the dining table move. The thermal step TOX-C1 stands 0.12 m from the mushroom room and blocked it. The script now lets the residue machines on that wall (NIT-C1, TOX-C1, BR-C1) move too, as the rule says. Nothing else changes, and the first result is kept in results_first_run.json.
