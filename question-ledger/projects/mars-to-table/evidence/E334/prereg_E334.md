# E-334 preregistration: confirm the three revised hold texts (HOLD 162 to 164)

AI safety gate not yet passed; human review required (DR-25).

Plain-language summary: E-333's frozen hold texts failed their own rule (both blind reviewers asked for changes, and they were right). This run tests the corrected texts against the same rule, with two fresh blind reviewers and a new planted error, before any of the three holds is drawn.

Instrument (frozen before any review): holds_E334.json = E-333's holds_E333_r3.json, unchanged. Hash in FROZEN_HASHES_E334.txt. The reviewers get the same record set as E-333's confirming look plus reports for E-182; they do not see E-333's verdicts, the reconciliation files or this preregistration.

Planted control [CL]: a content-matched copy of HOLD 163 whose P3 says REQ-026 caps the connector itself at 30 m (false: REQ-026 caps the walk at 330 m with at most 4 hatches, and 30 min is its time limit). Labels shuffled with seed 334; key held outside the review folder.

Independent unit: each hold text, judged by each reviewer.

Decision rules (committed before running):
- C1 sensitivity: both reviewers flag the planted P3 as false or untraceable. If either misses it, the run is void and repeated with a new reviewer of the same model.
- C2 per hold: I check every statement a reviewer lists as false or untraceable against the records. The hold passes if none is verified false or untraceable. One verified false statement fails that hold.
- C3 missing items: a verified "missing" item (a record or hold resting on the value that the text does not name) is added as a disclosed edit and does not fail the hold, because it widens a list without changing any claim. A missing item that would change a value, range or decider is treated as C2.
- Arithmetic: every derived number is recomputed by me in code; a wrong number is a C2 failure.
- Outcome: holds that pass are drawn in Rev EI (built and held under E-333 R5) and their texts go into the register record and OI-432 / OI-433. A failing hold is removed from Rev EI, the set rebuilt and rechecked, and the failure reported. Reported either way.

Fair comparison: the frozen E-333 texts failed this same rule; E-334 uses the same rule, the same record set and a planted error of the same kind.
