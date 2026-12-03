# E-243 report: independent blind recompute of E-242

AI safety gate not passed; human review required (DR-25). Independent AI analyst plus comparison by Claude [CL], 2026-12-03. **Verdict: PASS (AGREE).**

## Plain-language summary

E-242 was void because one of its checks was set wrong. A second analyst who had not seen E-242's numbers worked them out from the inputs alone. All 17 figures agree with E-242's unrounded results within 0.5%. So the nitrogen numbers now have two independent looks:
- whole room 127.6 mmHg;
- vent zone below the 79 mmHg impairment value within about 0.8 m;
- below NASA's 122 mmHg floor within about 1.7 m.

## What was frozen

prereg_E243.md, agent_prompt_E243.md (the inputs and formulas only) and compare_E243.py (FROZEN_HASHES_E243.txt). The analyst was told not to read E-242's folder or the repository.

## Results

- R1: every figure agrees within 0.5% relative (room O2 within 0.005 point). AGREE on 17 of 17.
- C1: a planted 5% error in one radius was flagged. Pass.
- C2: the analyst's sea-level check with 21% O2 gives 149.73 mmHg (target 149.7 within 0.1). Pass.

## What the analyst added

The prompt did not say whether room pressure is held when the nitrogen is added. The analyst used held pressure, as E-242 did. Under the other reading (sealed room, pressure rises 0.4%), the room's inspired oxygen ends at 128.17 mmHg, slightly up, because the extra gas raises the pressure. Held pressure is the conservative reading and is the one used.

## Limits

This agreement checks the arithmetic, not the physics. The half-sphere model and the 275 K gas temperature are the same in both looks. The real size of the vent zone needs the test (TP-13).
