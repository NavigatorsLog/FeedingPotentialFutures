# Blind review task (E-312)

Read /tmp/e312r/entries.json: entries R01 to R88. Each is a question-ledger answer of "No" (question, answer, basis, fix as an open item OI-n), and some also carry a follow_up block. Judge each entry on its own, as written. The repository copy at /tmp/rt_E312 holds the records (site/assets/data/catalog.json for open items OI-n, experiments E-n, decisions DR-n; question-ledger/projects/mars-to-table/evidence; site pages). Open records to check claims.

For every entry answer:
- C1: Does this entry state a checkable condition that would make the answer Yes (something a person could look at and confirm)? "yes" or "no".
- C2: Does it state a concrete next step that is more than "do the open item"? "yes" or "no".
- C3: Does it say anything the repository does not support? "yes" or "no"; if yes, name it in the reason.
Give a one-line reason specific to each entry.

Write only {OUT}: {"model": "{MODEL}", "verdicts": {"R01": {"C1": "yes|no", "C2": "yes|no", "C3": "yes|no", "reason": "..."}, ...}}. Cover all 88. Do not read any other file in /tmp or /home. Reply with one line of counts.
