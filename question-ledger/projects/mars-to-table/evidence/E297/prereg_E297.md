# E-297 preregistration: a written counting rule for every public count, and a check that the site's counts obey it (OI-274 part; ledger CQ-02, Q-1717)

AI safety gate not passed; human review required (DR-25). Claude [CL], 2026-12-05. Hashed before the checker was run.

**Question.** Does every count the site states rest on a written rule, and does each stated count equal what its rule gives?

**Counted things (the registry, fixed now).** Each entry has a written rule, which goes into release.json as counting_rules and onto the glossary page:

| Noun | Rule |
|---|---|
| experiments | rows in the catalog Experiments table |
| claims | rows in the Claims table |
| open items | rows in the OpenItems table, closed ones included; "still open" is a separate figure |
| sources | rows in the Sources table |
| requirements | rows in the Requirements table |
| data values | rows in the DataValues table |
| decisions (decision records) | entries in decisions.json |
| questions | entries in questions.json |
| answers | questions with a current answer |
| drawing sheets | sheets in the current package |
| holds | numbered holds HOLD 1 to the last |
| documents | release.json documents |

Design figures (crew of 15, 500 sols, 36 dishes, a 14-sol menu) are not counts of records. They are listed as design figures and are not checked here.

**Instrument (tools/check_counts.py, hashed here).**
- Scans the visible text of every top-level page, plus the answer text shown on audit.html, answers.html and ledger.html.
- Removes struck-through text (`<s>`, `<del>`) first.
- Finds every number directly followed by a registry noun.
- Each occurrence either equals the current total, or is listed.

**Hand disposition of every listed occurrence.** Each gets exactly one of:
- (a) a subset or part, true as stated ("45 experiments have no report", "66 of 161");
- (b) dated history, with the date or record named in the same sentence;
- (c) stale or wrong, which is fixed: page text corrected with strike-through, or a ledger answer re-recorded.

**Control.** A copy of answers.html with "296 experiments" changed to "290 experiments" must be listed by the checker.

**Decision rule.**
- **Yes:** if the rules are written (release.json and glossary), the control is caught, and after fixes no listed occurrence is left without disposition (a) or (b), then CQ-02 can be answered Yes and Q-1717 re-checked.
- **No:** otherwise.

**Disclosed.** Before writing this I surveyed count phrases on the top-level pages. I saw "245 experiments" in a ledger answer on audit.html, which looks stale.
