# Adjudication task (E-311 sweep, stage 2)

Each item is a ledger answer "No" to a question, for the reason given. Two blind reviewers agreed its current fix (open item) does NOT address the gap, but did not agree on a better one. Read only items.json and open_items.txt in /tmp/adjud_S2.

For each item choose the open item that best addresses the gap: one of its candidates, or any other item in open_items.txt that clearly fits. If none fits, assign it to a NEW open item. Group the items that need new open items by theme so that each new item covers a coherent piece of work; propose as few new items as honestly fit (several items may share one). Do not reuse the current fix.

Write JSON to /tmp/adjud_S2/out.json:
{"choices": {"Q-xxxx": {"fix": "OI-n" or "NEW-1", "reason": "short"}},
 "new_items": {"NEW-1": {"title": "SHORT CAPS TITLE (E-311): one sentence describing the work, in plain words"}}}
Cover every qid. Reply with one line of counts.

Note: OI-347 to OI-366 at the end of open_items.txt were created in stage 1 of this same sweep. Prefer one of them over a NEW item when it genuinely covers the gap. Number any new items NEW-1, NEW-2 and so on.
