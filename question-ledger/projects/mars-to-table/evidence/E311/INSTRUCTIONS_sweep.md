# Blind review task (E-311 sweep)

You are checking whether each ledger answer points to the right open item.

Read only: /tmp/sweep/<your batch>/items.json (your items) and /tmp/sweep/open_items.txt (every open item, "OI-n: task text"). Do not read any other file or folder.

For each item: the answer is "No" to the question, for the reason given. The named fix is the open item meant to close that gap. Decide:
- "fits": the named open item's task, if done, would address the gap the reason describes (fully, or as part of a broader task).
- "does not fit": it would not; give the open item from open_items.txt that fits better, or "none".
- "unsure": you cannot tell.
Judge only fit, not whether "No" is the right answer. Be strict but fair.

Write JSON to the output path you were given: {"verdicts": {"<id>": {"verdict": "fits|does not fit|unsure", "better": "OI-n or none or null", "reason": "short"}, ...}} covering every id in your items.json. Reply with one line of counts only.
