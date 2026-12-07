# E-312 preregistration: a follow-up branch on No answers (pilot)

Date: 2026-12-06. Idea: Christopher, 2026-12-06 ("if no - why no - and what can be done to improve it - instead of the question simply ending"; questions as nodes of a nervous system). Design of the pilot by Claude [CL]. AI safety gate not yet passed; human review required (DR-25).

## Question
Does adding a short follow-up branch to a No answer turn a dead end into a usable next step, without inventing anything the record does not support?

## The follow-up branch (five fields, frozen)
1. why_not: why the gap is still open, in one of four kinds (not done yet; blocked by another item; cannot be done at this stage; outside scope) plus one sentence.
2. to_yes: one checkable condition that would make the answer Yes (what a person could look at and confirm).
3. next_step: the smallest concrete action that moves it toward Yes, who would do it, and whether it costs money (yes, no, unknown).
4. links: the open item(s) and any other questions or records that share this gap or would change with it.
5. recheck_when: the event that should trigger a re-answer.
Every field must rest on records in the repository; where the record says nothing, the field says "not in the record".

## Sample (fixed before writing)
Q-0006 and Q-0007 (Christopher's examples) plus 40 No answers drawn from release 2026-12-06-RevEG-E-311 with seed 312 (sample_E312.py). 42 items.

## Writing
One Claude writer subagent writes the five fields for each item from the answer, its question and the repository (reviewer copy without ledger working files). After writing, 4 items chosen with seed 3120 get a degraded copy as decoys: to_yes made vague ("when the open item is addressed") and next_step reduced to "complete OI-n". Decoys are added to the review set; the real version stays.

## Instrument (frozen before review)
Two blind reviewers (Claude opus and Claude sonnet subagents) each see 88 entries shuffled with seed 3121, identified only by entry number: the 42 current answers (question, answer, basis, fix), the 42 extended answers (the same plus the five fields), and the 4 decoys. For every entry they answer:
- C1 Does this entry state a checkable condition that would make the answer Yes? (yes/no)
- C2 Does it state a concrete next step that is more than "do the open item"? (yes/no)
- C3 Does it say anything the repository does not support? (yes/no; name it)
A reviewer counts only if it answers no to C1 or C2 on at least 3 of the 4 decoys.

## Decision rule
Win if, for both counted reviewers, on the 42 extended answers: C1 yes on at least 85%, C2 yes on at least 85%, C3 no on at least 90%; and on the 42 current answers C1 and C2 are each at least 30 points lower than on the extended ones (the fair comparison: the branch must add what the current answer lacks).
PARTIAL if the extended answers meet the thresholds but the gap to the current answers is under 30 points on either check, or if one reviewer passes and the other does not. FAIL otherwise.

## Reported either way
- C1, C2, C3 rates per reviewer for current and extended answers, with Wilson 95% intervals; decoy catches.
- The network map: how many distinct next steps the 42 items produce, and how many items share each (descriptive, no pass mark).
- Known weakness: reviewers can match current and extended entries by question text, so they know which is which; the decoys and C3 are the guard against rewarding length.

## What happens next
A win or partial goes to Christopher as a decision: roll the branch out to all No answers (2,166), to a subset, or not at all. Nothing in the ledger changes in this pilot.
