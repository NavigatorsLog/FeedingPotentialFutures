# E-390 report: the six answers in the reopen queue

AI safety gate not yet passed; human review required (DR-25).

Release: 2026-12-11-RevFE-E-390. Preregistration: prereg_E390.md (sha256 b3706537...), frozen before any re-answer.

## Plain-language summary
Six answers had been questioned by blind reviewers. I checked each complaint against the record before changing anything.
- Five were right and are now fixed, and both reviewers agreed with the fixes.
- On the sixth (Q-0767, "does each major improvement have a measurable success criterion?") I made my own mistake. I flipped it to Yes. Both reviewers then showed that some recorded work, such as the roll-out of follow-ups (E-314), says outright that it has no pass mark.

I set the answer back to No, opened OI-525 for that gap, and it passed a second review. One more older answer (Q-0038) was questioned in that second review, so the queue now holds one item.

## What changed
| Answer | Before | After | Review |
|---|---|---|---|
| Q-2435 weakest survival link | No, fix OI-258 | No, fix OI-378 (one survival duration across resources) | P298 both agree |
| Q-2462 water without primary recovery | No, fix OI-285 | No, fix OI-383 (independent water supply) | P298 both agree |
| Q-1313 all important quantities defined | Yes | No, fix OI-442 (55 of 201 data rows have no units field; no units sweep yet) | P298 both agree |
| Q-2689 battery energy derated | No, fix OI-302, follow-up cites DR-63 and E-161 | Same answer; follow-up cites DR-106 (ten strings), E-348 (64.2 kWh usable against 43.25 needed) and E-386 | P298 both agree |
| Q-1233 reasons for rejected alternatives | Yes | No, fix OI-304 (DR-01 to DR-27 name no alternative; no rejected-option field) | P298 both agree |
| Q-0767 measurable success criteria | No, "E-218 had none" (wrong) | Round 1 Yes: FAILED, both reviewers disagree. Round 2 No, code ND, fix OI-525 | P299 both agree |

## Against the preregistered rule
- **5 of 6 passed** in round 1.
- **Q-0767 failed round 1.**
  - The rule sends a failure back to the queue. It could not simply wait there: a re-answered item with no review blocks the release (ledger check L9). So it was re-answered and reviewed again in round 2. That step is disclosed here rather than planned in the prereg.
  - My pre-check was too narrow. It looked for experiments with an empty rule field, but E-314, E-311, E-359 and E-361 have rule text that says "No pass mark". E-063's voltage options and E-387 also carry none.
- **Decoys:** both reviewers caught the decoy in both packets.

## New open items
- **OI-525:** set a measurable success criterion for process changes such as E-314, or record why none is needed.

## Queue now
- **Q-0038** (P299 split): opus says the fix should be OI-494 (a machine-made report of earlier-plan values not struck or labelled) and that the basis is stale.

## Limits
- In P299 the sonnet reviewer reported one repository search blocked by its permission check. It judged from the packet text only, so that review was thinner than usual.
- Q-1313's count of 55 rows includes rows whose units sit inside the value text.

## Lesson
When checking "does every X have Y", search the content for explicit "none" statements, not just for empty fields.
