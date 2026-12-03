# E-248 report: hashing the 379 placeholder evidence IDs (OI-318)

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-03. Preregistered before the run: prereg_E248.md, sha256 1184bdfb.

**Verdict: FAIL as preregistered (v1). A post hoc v2, labelled as such, passes every control and is in use.**

**Plain-language summary.** The question ledger flags an answer when the evidence it cites changes. For 379 records, it only knew the record existed and never noticed a change: drawing sheets, holds, hazard groups, public claims and occupancy holds. Each is now fingerprinted from its own content, and the drawings' content now lives in the repository.

The first version failed its preregistered checks:
- One prediction was mine and wrong.
- The tool mistook a heading ("HOLD 133 to 161") for a statement about HOLD 133.
- The tool missed the full hazard register, so 25 cited hazard groups would have lost their record.

The corrected version passes every check, and after four review packets the ledger passes again. A drawing re-issued with nothing new in it changes nothing. One edit to one hazard row or one hold changes exactly that record.

157 answers had to be re-checked. Two models reviewing blind passed 148 and sent back 12, including 3 older answers from second looks. The reviewers found real errors: wrong fixes named, a Yes that should be No, and answers quoting a superseded oxygen trip setting.

## v1 (frozen): FAIL

| Rule | Result |
|---|---|
| C1: Rev DZ to Rev EA changes exactly {D-001, D-003, D-004, D-005, D-321}; HOLD 161 added; no hold changed | **FAIL** |
| R2: every cited ID resolves | **FAIL**: 25 cited hazard groups (G004, G009, G016 and others) would lose their record |
| R1: no placeholders | pass (0), but only because 146 hazard groups vanished from the index altogether |

C1 failed in two ways:
- **D-003 did not change.** The hold register continues on D-005 from HOLD 133 on, so HOLD 161 went on D-005. My prediction took E-245's list of sheets that were *allowed* to change as the list that *did* change. The error is mine, not the tool's.
- **HOLD 133 changed.** The tool read D-005's heading "HOLD 133 to 160", which became "to 161", as a statement about HOLD 133. That is a tool fault: false churn.

R2 failed because v1 read hazard rows only from the two site register files. The full register (E-079, G001 to G178), the master validation register and the other register copies are in the project's evidence folder. This is a tool fault.

## v2 (post hoc, labelled; diff in v1_to_v2.diff, sha256 ca684af3)

Changes from v1:
- Range headings no longer count as hold statements.
- Hazard rows are also read from the evidence registers.
- Occupancy holds come from the hazard registers and the drawings only.

| Rule | Result |
|---|---|
| C1 (prediction corrected after the fact: D-003 out) | PASS: {D-001, D-004, D-005, D-321} changed; HOLD 161 added; nothing else |
| C2 | PASS: one cell edited in G016's row, only G016 changed. Run on the E-079 register, because G016 has no row in the status register that the preregistration named (a second error in my preregistration, disclosed) |
| C3 | PASS: HOLD 147's owner changed on D-321, only HOLD 147 and D-321 changed |
| R1 | PASS: 0 placeholders; 216 hazard groups, 161 holds, 52 sheets, 20 claims, 6 occupancy holds hashed |
| R2 | PASS: every cited ID resolves; no site mention is left without a record |
| R3 | 157 answers went STALE against 154 predicted. The 3 extra (Q-1693, Q-2160, Q-2171) cite the index builder itself, which changed. Correctly stale; my prediction missed them |

## Re-checking the 157

- 154 were re-confirmed unchanged and Q-2160 was re-confirmed.
- Q-1693 and Q-2171 were restated: the placeholders are gone, but files under site/ cited by path, and the ledger README, are still never hashed.

Blind review, two models per packet, reviewers working in the stripped copy:

| Packet | Content | Opus | Sonnet | Result |
|---|---|---|---|---|
| P114 | 64 first looks | 6/6 | 6/6 | accepted; 59 written; 5 sent back |
| P115 | 64 first looks | 6/6 | 6/6 | accepted; 61 written; 3 sent back |
| P116 | 29 first looks, 35 second looks | 6/6 | 6/6 | accepted; 28 written; 1 plus 3 older answers sent back |
| P117 | the 12 re-answers, 52 second looks | 6/6 | 5/6 | void (Sonnet missed one); nothing recorded |
| P118 | the 12 re-answers, 52 second looks | 6/6 | 6/6 | accepted; all 12 written; 7 older answers sent back (second looks), left for the first scheduled night |

The 12 sent back from P114 to P116, all checked against the record and re-answered (b079):
- **Wrong fix:** Q-2483 and Q-0587 to OI-303; Q-1037 to OI-312; Q-1066 to OI-278; Q-2679 to OI-301.
- **Yes to No:** Q-2103. E-154 sizes nominal ride-through only; reduced storage is OI-302.
- **Basis citing superseded or wrong records:** Q-1561 and Q-0525 (old 0.5-point analyzer and 35.5 to 36.5% trip; now D-612), Q-0645 (DR-22 is the safety gate, not a two-fault rule), Q-2717 (S0 to S8 are harvest-cell steps, not design stages).
- **Polarity:** Q-1824 joins the polarity list and is answered Yes (not ruled out), matching Q-1971.
- **Re-confirmed for review:** Q-2865 (N/A).

None was made stronger.

## Found along the way (OI-321)

Reviewers found records whose text has drifted from the design:
- Hazard G002 still gives the superseded O2 trip and analyzer error.
- G080 says no isolators are drawn; D-610 now draws them.
- FACT-11 names only E-220 as having scripts in the repository.

## Still open

- **OI-318, narrowed:** files under site/ cited by path, and the ledger README, are never hashed. Answers should cite record IDs.
- **No guard yet that the drawing records match the published revision.** The drawing release must run tools/drawing_records.py. Until a guard exists, a skipped step would leave sheets hashed from an old revision. This joins OI-314.
- **Maturity:** one look on one revision step (DZ to EA). Not shown on other kinds of change.
