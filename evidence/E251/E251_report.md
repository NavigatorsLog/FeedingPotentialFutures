# E-251 report: a general audit layer above the project questions

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-03. Preregistered before any screen, mapping or judgment: prereg_E251.md, sha256 7c5ef3d3. Frozen: audit_layers_v1.json 88751f8b, e251.py 0a9ed877.

**Verdict: NOT ADOPTED (R3 failed by one). The 69 general questions passed both of their own checks. The automatic links from project questions to general questions did not, so those links are not published.**

## Plain-language summary

Christopher asked for general questions that work on any project at any scale, with the project's specific questions kept underneath them and each answer linking one layer down.

- **The general layer:** 18 areas and 69 general questions, written so that they name no project, number or ID. All 69 passed the word screen, and all 6 planted specific questions were caught. 63 of the 69 have a real answer for two very different projects (a small voice-training web tool and a community garden), which met the rule of at least 62.
- **The links underneath:** a script gave each of the 3,155 project questions one general parent. In a blind test the script's parent was the better fit in 50 of 60 cases; the rule fixed beforehand needed 51. So the links are not published.
- **The existing questions are mostly general already:** only 285 of 3,155 name a number, an ID or a Mars-only term. The other 2,870 are general as written.

## Results

| Check | Rule fixed in advance | Result |
|---|---|---|
| R1 Word screen (wiring check) | No general question flagged; all 6 decoys flagged | 0 flagged; 6 of 6 decoys flagged. PASS |
| R2 Does it apply elsewhere? (self-graded, not blind) | At least 62 of 69 apply to both other projects; every decoy fails at least one | 63 of 69; 6 of 6 decoys fail. PASS |
| R3 Blind parent test | Assigned parent chosen in at least 51 of 60 | 50 of 60. FAIL |

**R2 failures:**
- **Voice-training tool:** G1 (inputs and outputs balance) and G3 (consumable and waste streams). A software tool has no material flows, so as worded these questions have no real answer for it.
- **Garden system:** F1 to F4 (models). It keeps records and runs no predictive model.

These six could become conditional ("If the project uses a model...") or be reworded in a version 2. Under the verdict rule that only happens after a passing R3, so they are recorded here and not changed.

**Decoys:** two of them, Q-0624 and Q-1487, become general if "crew" is changed to "people". This shows how a specific question can be reworded into a general one.

## Why R3 failed

- **No good candidate.** In 11 of the 60 blind pairs I recorded, before scoring, that neither candidate fitted well. Those were close to coin flips. Examples:
  - "Is the issuing authority's jurisdiction valid?" got a model-uncertainty parent.
  - "Does fire suppression compromise other life-support functions?" got the source-citation parent.
- **Word traps.** "Reliability: will the system perform over a period?" was sent to the source-reliability question because of the shared word.
- **Q-0003 itself, the example that started this, went to C2** (is the change recorded and propagated?) rather than C1 (one declared baseline used everywhere). C1 is the better fit.
- **One false gap.** No project question landed under A2 ("Is the scope written down, including what is left out?"), yet the blind sample held one that fits it ("Are the project's boundaries defined well enough to prevent scope creep?"). That gap comes from the matching method, not from the questions.

## How the trace will read when links pass

Each layer's answer ends with a link one layer down:

> **C1. Is there one declared baseline for each key quantity, and does every document use it?** Supported for growing area; see 4 project questions.
> → **Q-0003. Is the current 340 m² system the baseline, or about 355 m²?** Yes: about 355 m² (crop plan P10, DR-87, drawn in Rev DZ).
> → Evidence: E-218, E-219, DR-87, release.json.

## Limits

- **Self-graded.** I wrote the questions and did all the judging. R2 was not blind, and in R3 I judged pairs whose candidates I had written.
- **One look, one judge.** At most this is screen maturity, even for the parts that passed.
- **Two comparison projects**, both Christopher's own.

## Next step (a new test, not a reopening of this one)

E-252 could match each project question within its own area first, using the area its source checklist already names (each checklist section maps to one of the 18 areas), and only then pick the closest question inside that area. Version 2 of the general layer could make the six R2 failures conditional at the same time. Both would be fixed and hashed before running, and the blind pair test would be repeated on a fresh sample.
