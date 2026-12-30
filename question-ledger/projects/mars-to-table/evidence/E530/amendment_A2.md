# E-530 amendment A2, 2026-12-30 11:05, a script fault found by looking at the chart

The plan says one batch a week for each crop and room. The script kept to that only the first time a room opened. After the base had stood empty it sowed every batch on the first day: 270 m2 at once for fifteen people on Mars, which no crew could do and which would come ripe all at once. It is now one sowing a week for each crop in each room, always, in all six ways. The first results are kept as results_E530_v1.json and results_E530_A1_v1.json. Rules, controls, inputs and choice are unchanged. Predictions are scored on the corrected run of the four frozen ways; where the first run differs, the report says so.

**The control caught my first fix.** With at least 7 days between sowings, a 90-day crop in 13 batches loses a day each round, and the check against E-526 failed (lowest store 240 kg against 196). The gap is now at least 6 days: one sowing a week, give or take a day. The check passes again.

The check still failed (232), because a skipped batch forgot which day its room had opened. The spacing test now comes after that day is noted. Then the check gives 196 again.
