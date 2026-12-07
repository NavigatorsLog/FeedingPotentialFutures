# E-314 preregistration: the follow-up branch on every No answer (rollout, DR-100)

Date: 2026-12-06. Decision: Christopher, DR-100 (OI-404: "all no answers"). Plan by Claude [CL]. AI safety gate not yet passed; human review required (DR-25).

## Stage 0: tool change (this release)
- check_ledger.answer_hash covers the follow_up block only when one is present, so no existing answer's hash changes.
- nightly packets carry follow_up to the blind reviewers, and the combine step's match check compares it.
- tools/reviewer_prompt.md asks reviewers to check each follow-up field against the repository (why_not true; to_yes checkable; next_step concrete and supported; links resolve; recheck_when an event).
- check_ledger reports a count of No answers without a follow-up (not a failure until the rollout ends; then a config flag makes it L4b).
Control: after the change, the full ledger check passes with every existing review still valid (no answer hash changes). If any review is voided, the change is reverted.

## Stages 1 to N: writing and review
- The 2,166 No answers (release 2026-12-06-RevEG-E-313) in a fixed order (seed 314) in batches of about 80.
- One writer subagent per batch, the E-312 template (writer_template.md, frozen), output checked by script for all five fields and resolvable link ids.
- Each written follow-up is recorded as a new answer version (answer, basis, fix unchanged unless the writer reports a basis error, which is listed and handled separately) and goes through ledger blind review packets with planted decoys, exactly like any answer. Rejected packets are cut again.
- Published in stages; each stage release reports how many No answers carry a reviewed follow-up.

## Measured and reported either way, per stage and at the end
- Reviewer disagreement rate on follow-ups (E-312's writer slipped about 1 time in 7; the rollout's rate is the live check of that).
- Basis errors the writing surfaces in existing answers (E-312 found 4 in 42).
- The network: records linked by 3 or more answers (hubs), and next steps that recur.
No pass mark: the decision is taken; this measures the rollout's quality as it goes.

## Amendment (2026-12-06, after stage 0 review)
Q-0751 changed from Yes to No in ledger review P191, after the order was frozen. It is added as batch 29 (one item) rather than reshuffling the frozen order.
