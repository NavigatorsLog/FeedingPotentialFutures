# Task: write the follow-up branch for a batch of No answers (E-314 writer, DR-100)

Read {ITEMS}. Each item is a question-ledger answer of "No" with its question, basis (reason), codes and fix (an open item, OI-n). The repository copy is {REPO} (site/assets/data/catalog.json holds open items OI-n, experiments E-n and other records; site/assets/data/decisions.json holds decisions DR-n; question-ledger/projects/mars-to-table/evidence holds evidence; site/ holds pages and test procedures).

For every item write five fields:
1. why_not: {"kind": one of "not done yet", "blocked by another item", "cannot be done at this stage", "outside scope"; "text": one sentence on why the gap is still open}
2. to_yes: one checkable condition that would make the answer Yes: something a person could look at and confirm.
3. next_step: {"action": the smallest concrete action that moves it toward Yes (more than "do the open item"); "who": who would do it; "costs_money": "yes", "no" or "unknown"}
4. links: list of {"id": record id, "why": a few words} for records (open items, experiments, decisions, test procedures, other questions) that share this gap or would change with it. Every id must exist.
5. recheck_when: the event that should trigger a re-answer.

Rules:
- Every field must rest on records in {REPO}. Open the records you cite. If the record does not say something, write "not in the record" rather than guessing. Do not guess money: use "unknown" unless a record says.
- Look first for a next step the record already makes possible (an experiment that named a test, an existing packet or procedure).
- If you find that the answer's basis itself is wrong against the record, do not fix it: list the qid and the reason under "basis_errors".
- Plain language, no em dashes, short. Mark your own judgments [CL].
- Write only {OUT}: {"items": {"Q-xxxx": {"why_not": {...}, "to_yes": "...", "next_step": {...}, "links": [...], "recheck_when": "..."}}, "basis_errors": [{"qid": "...", "reason": "..."}]}. Cover every qid in the batch.
Reply with one line of counts.
