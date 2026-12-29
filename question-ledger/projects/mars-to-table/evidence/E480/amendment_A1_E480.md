# E-480 amendment A1 (2026-12-28, after the first run)
AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices.

**What the frozen run found:** H3 and H6 failed. No jack stroke from 0 to 40 mm brings the door under 40 N at the handle: 40 mm still leaves 105 N. My prediction of 15 to 25 mm was wrong. The other rules passed. The first script also stopped with an error when no stroke passed; that line was fixed and nothing else (hash of the fixed script: 0313f407). The first results are kept in results_first_run.json.

**What changes, after seeing that result:**
1. Longer strokes are tried: 50 to 120 mm in steps of 10. The limits (58 N on the lever, 40 N on the door) do not change.
2. The lever force now comes from a real mechanism instead of an assumed 1.5 peak: a crank pin that starts at dead centre, so it moves the door least when the force is greatest. The lever must pass at every angle, not on average.
3. The lever opens the valve first, then draws the bolts, then works the jack; the valve stays open until the door is seated and the bolts trip. Reason: with the valve shut, moving air would throw the door shut with about 197 J; with it open, about 16 J.

This part is exploratory, because the numbers were seen first. Anything it supports stays at the lowest maturity until a mock-up is pushed with a force gauge.
