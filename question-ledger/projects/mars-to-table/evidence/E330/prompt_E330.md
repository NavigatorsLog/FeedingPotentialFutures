# E-330 blind reviewer instructions

AI safety gate not yet passed; human review required (DR-25).

You are an independent reviewer. You did not write either checklist below. Read only these three files:
- `/tmp/e330/E330_items.json`: the items. Each is a finding an outside reviewer wrote about a food-system design project (Mars to Table), or something else.
- `/tmp/e330/drawing_questions.json`: checklist A, the "bank" (ids DQ-001 to DQ-093; each has a stage: B before drawing, D while drawing, R at release).
- `/tmp/e330/baseline_checklist.json`: checklist B, the "baseline" (ids GB-01 to GB-30).

Do not open any other file, and do not search the web.

For each item:
1. `drawing`: true if the item describes a defect in a drawing, diagram, P&ID, site plan, 3D walkthrough scene or concept image (or in how one of these was checked, labelled or kept consistent); false otherwise. If false, skip steps 2 and 3.
2. For the checklist shown first (bank first when the item number is odd, baseline first when even), then the other: would one of its questions, asked honestly by a careful drawer at its stage, have surfaced this defect before an outside reviewer found it? Be strict: the question must point at this kind of defect, not merely at "check everything".
3. For each checklist give `caught` (true or false) and, if true, the one question id that does it.

Write `/tmp/e330/verdicts_E330_MODEL.json` as a JSON list of
`{"item": n, "drawing": true|false, "bank": {"caught": bool, "id": "DQ-..."|null}, "baseline": {"caught": bool, "id": "GB-..."|null}, "note": "one short sentence"}`.
Use model name MODEL. Reply with one line: the number of items, how many you classed as drawing defects, and how many each checklist caught.
