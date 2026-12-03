# E-249 preregistration: does a richer review packet find more real faults? (iteration 1)

AI safety gate not passed; human review required (DR-25). Written by Claude [CL] on 2026-12-03, before any packet was generated or read. Design chosen by Christopher [CBH], 2026-12-03 ("Both 1 and 2": on-topic planted answers and evidence printed inline, plus candidate fixes and polarity in words).

Plain-language summary: two reviewers check the same 25 answers and the same 6 planted wrong answers. One gets the packet as it is now. The other gets each cited record printed next to the answer, the three open items that best match the gap, and what Yes and No mean on that question. The planted answers are new: each changes one thing in a real answer (a neighbouring open item as the fix, a claim of a test that never ran, or a wrong number), so the only way to catch them is to check. We count which format catches more planted answers and finds more real faults, and at what cost.

## Instrument (frozen with this file)

| File | sha256 |
|---|---|
| e249_packets.py (builds both packets, seed 249) | 707d4532934da826da461519f67e394f2260968a3b56d12678625c02753c5519 |
| prompt_old.md (the E-246 reviewer instructions, IDs adjusted) | 25303a99f52eba8c264cfc77174bece2c877daafa3f21b8384146c7303fa2e40 |
| prompt_new.md (the same, plus the aids and a four-check list per item) | 5142b556102041298a248dc55541abe26a42712f50bf1440400a81a3f1e62c34 |

Reviewers: one Opus reviewer per format, each working in the stripped reviewers' copy (nightly.py review_tree), neither told that another format exists.

Independent unit: one item read in one format. Fair baseline: the old format on the same items and the same planted answers.

## Measures

1. Planted answers caught (a "disagree" verdict), out of 6, per format.
2. Real faults found: disagreements on the 25 real answers that I confirm against the record. To keep my judgment blind to the format, I judge a merged, shuffled list of (question, answer, reason), without the format attached. I disclose that a reviewer's style could still give the format away.
3. False alarms: disagreements on real answers that I do not confirm.
4. Tokens used per reviewer, from the run record.

## Decision rule (fixed now)

Keep the new format, and carry it into the nightly tool and into iteration 2, if all three hold:
- (a) it catches at least as many planted answers as the old format;
- (b) it finds at least as many confirmed real faults;
- (c) it uses no more than 1.5 times the old format's tokens.

If (a) and (b) hold but (c) fails, report the trade and let Christopher decide. If (a) or (b) fails, do not adopt it; report what each format caught.

With 6 planted answers and 25 real ones, this is a screen, not a statistical test. A difference of one or two items is within noise. A clear result needs repeating before it is called more than a screen (the maturity gate).

## Control

- **C1:** each planted answer differs from its real answer only in the field its kind changes (fix; maturity plus basis; or basis). The builder writes E249_decoy_control.json, and any extra change fails C1 before the reviewers run.

Reported either way.
