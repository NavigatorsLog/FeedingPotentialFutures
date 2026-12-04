# E-254 report: general layer v3 and heading rule v2

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-03. Preregistered before any screen, placement or judgment: prereg_E254.md, sha256 cc33e624. Frozen: audit_layers_v3.json fdf40eaa, e254.py ff639d31.

**Verdict: PARTIAL. Layer v3 is adopted. Heading rule v2 is not (32 of 40, rule 34).**

## Plain-language summary

- **Two new general questions** fill the gaps E-253 found:
  - M5: can everyone who needs to use or reach it do so, including people with limited mobility, sight or hearing?
  - N5: does the software fail safely when its input is bad or missing?

  Both passed the word screen and both apply to all three other projects. The two project questions that had no parent now sit under them.
- **The heading fix did not pass.** I made the heading rule ignore words that describe a checklist's form, such as "required", "questions" and "scenario". It changed or added 101 placements, but those were right only 32 times in 40. So the rule stays as it was and the 181 trapped questions stay unplaced.
- **What three tries have shown:** headings and shared words are too weak to place these questions reliably. The rest need either hand placement or a model that reads each question, followed by a blind check.

## Results

| Check | Rule fixed in advance | Result |
|---|---|---|
| R1 Word screen | Neither new question flagged; 6 of 6 decoys flagged | 0 flagged; 6 of 6. PASS |
| R2 New questions apply to PITCHGATE, the garden and Bear Bots (self-graded, not blind) | Both apply to all three | Both apply. PASS |
| R3 Changed placements, blind | At least 34 of 40 | 32 of 40. FAIL |

**What rule v2 would have changed:**

| Effect on placements | Number of questions |
|---|---|
| Unchanged (including those unplaced under both rules) | 2,713 |
| Newly placed | 81 |
| Moved to another area | 20 |
| Area removed | 56 |

**Judging notes:** I recorded before scoring that neither candidate fitted for 12 of the 40 questions. Of the 8 misses, 7 were newly placed questions.

## Limits

- **Self-graded.** All judging was done by me.
- **R2 not blind,** and N5 was read generously for the curriculum.
- **One look.**

## Effect on the record

- **Ledger files.** audit_layers.json is now v3. In audit_links.json, Q-2170 sits under N5 and Q-2476 under M5.
- **Open items.** OI-326 is resolved at screen maturity. OI-325 stays open, now narrowed to placing the 618 unplaced questions by hand or by a model, and an outside check of the hand links.
