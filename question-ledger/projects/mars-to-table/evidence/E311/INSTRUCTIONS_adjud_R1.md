# Re-route task (E-311, amendment 1)

Each item is a ledger answer "No" to a question, for the reason given. Its original fix was judged not to address the gap. A replacement fix was proposed but rejected, for the reason in why_rejected (the proposed item is closed or partly done, or two blind reviewers objected). Read only items.json and open_items.txt in /tmp/adjud_R1. Every item in open_items.txt is open.

For each item choose the open item in open_items.txt whose own text names the gap. Do not choose the original fix or the rejected proposed fix. If none fits, assign NEW-1, NEW-2 and so on, grouping by theme and proposing as few as honestly fit.

Write JSON to /tmp/adjud_R1/out.json:
{"choices": {"Q-xxxx": {"fix": "OI-n" or "NEW-1", "reason": "short"}},
 "new_items": {"NEW-1": {"title": "SHORT CAPS TITLE (E-311): one sentence describing the work, in plain words"}}}
Cover every qid. Reply with one line of counts.
