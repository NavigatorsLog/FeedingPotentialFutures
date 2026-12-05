# E-297 report: a written counting rule for every public count, and the release gate now checks the site's counts (OI-274 part)

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-05. The preregistration and the checker were hashed before the checker ran (FROZEN_HASHES_E297.txt: prereg 5363bfd5, check_counts.py c2d79f96).

**Verdict: PASS.**
- **Rules written.** Twelve counted things now each have a written rule, in release.json (counting_rules) and on the glossary page (How counts are made).
- **Every stated count accounted for.** The checker found 11 stated counts that differ from a total. 10 are true as subsets or parts. One was stale and is corrected.
- **Control caught.** The planted wrong count was listed.
- **Beyond the preregistration.** The check now runs in the release gate, so a wrong count stops a release. I added this after seeing the results.

## In plain words

- **The question.** When the site says "296 experiments" or "3,155 questions", is there a written rule for what is counted, and is the number right?
- **The rules.** Each counted thing now has a one-line rule. For example, experiments are rows in the catalog's Experiments table, with corrected and withdrawn results included. The 20 public claims are a separate set from the 280 catalog claims.
- **What the check found.** Every number on the main pages that follows one of those words was checked:
  - 10 are parts, not totals (for example, "45 experiments have no report page", which is still true);
  - one was out of date. A ledger answer said "every one of the 245 experiments", but there are now 296. It is re-recorded without a fixed number, so it cannot go stale that way again.
- **From now on.** The build fails if a stated count disagrees with its rule. The only exceptions are the 8 listed parts, each with its reason (tools/count_dispositions.json).

## Instrument

- **check_counts.py.** Computes each total from the data files. Then, on every top-level page with struck-through text removed, it lists each number followed by a counted word that differs from its total.
- **Counted words:** experiments, claims, open items, sources, requirements, data values, decisions or decision records, questions, answers, drawing sheets or sheets, holds, documents.
- **Not counted:** design figures (crew of 15, 500 sols, 36 dishes, 14-sol menu) are listed as design choices, not counts.

## Decision rule (preregistered)

**Yes (CQ-02 Yes; Q-1717 re-checked)** if all of these hold:
- the rules are written;
- the control is caught;
- after fixes, every listed count is either (a) a subset or part, true as stated, or (b) dated history.

## Control

A copy of answers.html with "296 experiments" changed to "290" was listed ("290 experiments, 280 claims, ..."). Pass.

## Results

| # | Page | Stated | Total | Disposition |
|---|---|---|---|---|
| 0, 4 | audit.html | 0 questions (not yet placed) | 3,155 | (a) none unplaced |
| 1, 2 | audit.html | 45 experiments with no report | 296 | (a) checked: E-056 and E-087 to E-130 still have no report page (45) |
| 3 | audit.html | "every one of the 245 experiments" (ledger Q-2721) | 296 | (c) stale. Re-recorded with no fixed number. Checked: no catalog row has an empty limits column |
| 5 to 8 | claims.html | 10, 3, 0, 20 claims | 280 | (a) the public-claims set (PC-01 to PC-20), a separate set now named in the rules |
| 9 | drawings.html | first 132 holds | 161 | (a) part, on D-003 |
| 10 | quality.html | about 64 answers per packet | 3,155 | (a) approximate packet size |

**Gate check, beyond the preregistration.** The first build with the check failed on item 3, which is what it should do. After Q-2721 is re-recorded, the build passes.

## Limits (reported, not deciding)

- **Pattern-based.** The checker finds a count only when a number is written right before a counted word. "Experiments: 296" or counts written out in words are not caught.
- **Report pages not scanned.** They are dated records, and their counts are history by design.
- **Any number in a ledger answer can go stale.** The check now catches stale counts of these words, but not other numbers.
- **"Claims" means two sets.** The word names both the 280 catalog claims and the 20 public claims. The rules say so; the page wording is unchanged.
- **Maturity 1.**

## Effect on records

- **CQ-02** ("Is every public count generated from the catalog and backed by a written counting rule?") can be answered Yes.
- **Q-1717** ("Does the public count match the repository count?"): the counts on the site equal their rules at each build (gate), and the public site equals the repository per release (E-296 deploy check). It can be re-answered with that basis.
- **OI-274:** the counting-rule part is done. Still open: the release diff, the impact list and the manifest bases.

## Addendum (same day, during review)

- **Q-1225 sent back.** Blind review P137 split on Q-1225, because its text gave a fixed document count (449) that had become 451 as report pages were added. It was re-recorded without a fixed count and passed P139.
- **P138 was void.** One reviewer missed the planted answer.
- **Q-2721 flagged by the new check.** The corrected Q-2721 text mentions the old "245 experiments" as history, and the new gate check flagged it. It is listed as dated history in count_dispositions.json. That key would also hide a new stale "245 experiments" on audit.html.
- **CQ-02 re-recorded.** CQ-02 cited the dispositions file, so it was re-recorded.
- **Lesson.** Answers should not state counts that grow. They should point to the rule or to release.json instead.
