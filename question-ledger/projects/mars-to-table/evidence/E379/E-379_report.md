# E-379: two answers from the reopen queue re-checked (release 2026-12-10-RevFB-E-379)

AI safety gate not yet passed; human review required (DR-25).

## Plain-language summary

Review P293 flagged two old answers, and both complaints held up against the record.

- **Shared power source (Q-3187).** The old answer said the two essential power buses do not share a source. The drawing D-210 shows they do. Each bus has its own transfer switch, breaker and one-hour battery, but both are fed from the same two places: the main bus MDP-01 and the habitat backup BKP-HAB. The earlier check (E-065) tried one failure at a time, so a fault that takes out both sources together was never tested. The answer now says Yes, a shared-source fault is not ruled out, and names OI-128 as the fix. The old answer's own reopen condition ("if the two buses are found sharing a source") was met.
- **Reserve food storage (Q-2321).** The answer stays "not ruled out" but now cites the record. The reserve is about 2.0 t of Earth food (DR-36), and E-099 found rotation workable for foods with a 3-year shelf life, which points to shelf-stable food. No record sets the storage temperature, though. The fix moves from OI-296 (rebuilding the reserve after it is used) to OI-301 (shelf life and storage conditions).

Blind review P294 accepted both. Each reviewer caught its planted wrong answer. One older answer, Q-2435 (the weakest survival link), was split: one reviewer says its fix should be OI-378, not OI-258. It is now the only item in the reopen queue.

## Method (freeze, rule, control, report)

- **Instrument:** the record as published in release 2026-12-10-RevFB-E-378: drawing D-210 (Rev FB), DR-16, DR-36, E-065, E-099, E-154, OI-128, OI-267, OI-296 and OI-301. No new data and no model runs.
- **Decision rule (the same as E-377):** an answer changes only where the record shows the reviewers were right. Each reason was checked against the cited source before any edit.
- **Control:** a blind two-reviewer packet (P294, 12 items) with planted wrong answers. The packet counts only if both reviewers catch their decoys.
- **Report either way:** the split on Q-2435 is reported and queued, not dropped.

## Changes

| Answer | Before | After | Fix |
|---|---|---|---|
| Q-3187 "Do they share a power source?" | No (fed separately) | Yes: both buses fed from MDP-01 and BKP-HAB; a shared-source fault is not ruled out | OI-128 (OI-267 cited) |
| Q-2321 "Does the reserve require refrigeration?" | Yes, no evidence | Yes (not ruled out, though not planned); cites DR-36 and E-099 | OI-296 to OI-301 |

Old wording is struck through in each answer, not deleted. Codes: Q-3187 SF and UN; Q-2321 MI. [CL]: OI-128 was chosen over OI-267 as the named fix because it asks directly that BKP-HAB not be lost with the same reactor or bus fault. OI-267 is cited as the wider common-cause review.

## Review P294

- 12 items: 2 first looks (Q-3187 and Q-2321) and 9 second looks, plus decoys.
- Both reviewers caught their decoy, so the packet was accepted.
- Agreement: both agreed on 10 items, split on 1 and disagreed together on none.
- Split: Q-2435. Opus says OI-258 (operating states and end-of-stay criteria) is the wrong fix and OI-378 (one survival duration across food, water, oxygen and power) fits. Sonnet agreed with the answer. It went to the reopen queue.

## Release

- Ledger check PASS: 3,155 questions, all passing.
- No drawing change; the drawing revision stays FB.
- CI run 48712522535 succeeded. The deploy check confirmed 2026-12-10-RevFB-E-379 live.

## Still open

- Q-2435 (reopen queue)
- OI-128 and OI-267 (shared power, now named by Q-3187)
- OI-301
- OI-518 (descoping study)
- the human safety-gate review
