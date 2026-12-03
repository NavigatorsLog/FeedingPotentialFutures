# E-244 report: audit of answers that use OI-266 as their fix

AI safety gate not passed; human review required (DR-25). Audit by Claude [CL], checked by blind AI review (packets P098 and P099), 2026-12-03. **Verdict: PASS with corrections.**

## Plain-language summary

OI-266 is the list of occupancy holds: the six things that must be proven before anyone can live in the system. 54 ledger answers named it as the fix for their gap. Sorted by a rule written before any answer changed:

- **13 stay on OI-266.** Their gap really is about holds, approval to occupy, or who may accept a risk.
- **6 move to OI-303** (finish the hazard register) and **1 to OI-200** (the Earth facility's hazards).
- **18 move to new OI-310, a safety case.** The project has never had a written safety basis: its scope, the residual risk and owner of each hazard, the acceptance rules set in advance, and a verification record for every safeguard.
- **16 move to new OI-311, fire and escape scenarios.** These cover reignition, fires nobody can reach, recovery after a fire, and escape drills. Fifteen moved by the rule; Q-2553 moved with a corrected basis (next list).

**What the blind reviewers found:**

- The rule's choice held for 38 of the 40 answers it moved.
- Two fixes needed more:
  - Q-1100: OI-303 did not say "recheck hazards on the current design", so that scope is now added.
  - Q-1097: moved to OI-307, the degradation basis.
- Two answers had wrong bases, which the audit itself had left alone:
  - Q-1086 said "no review", but blinded AI desk reviews did happen.
  - Q-1097 answered whether the failure rates are used, not whether they are defensible.
- One gap had no item at all: trace gases and purges building up in the room. Opened as OI-312.

Separately, Q-2553's basis still called fire suppression "a hold"; the water mist has long been drawn. Corrected.

## Frozen

prereg_E244.md and audit_E244.json (FROZEN_HASHES_E244.txt).

## Results

| Destination | Count | Review |
|---|---|---|
| Keep OI-266 | 13 | not restated |
| OI-303 | 6 | 5 agree; Q-1100 fix needed a scope line (added), then agreed |
| OI-200 | 1 | agree |
| OI-310 | 18 | 17 agree; Q-1086 basis corrected, then agreed |
| OI-311 | 15 by the rule (+ Q-2553 after a basis correction) | all agree |
| Q-1097 | moved by the rule to OI-303 | basis and fix wrong; now OI-307, agreed |

Blind review: P098 (46 items: 38 agree, 4 planted wrong answers caught, 4 real disagreements) and P099 (7 items: 6 agree, the planted one caught). The ledger passes for release E-244 (P001 to P099, 430 of 431 planted wrong answers caught).

## Lessons

- A fix is only right if the open item's own text names the gap. Pointing to an item because its subject is nearby is not enough.
- An audit that changes only the fix still surfaces wrong bases. They were fixed in their own batch and named here.

## Limits

The sort is one AI's reading of the item texts, and the check is another AI's reading. No person has reviewed it. Other open items may also be used as loose fixes; only OI-266 was audited.
