# E-297 dev log (Claude [CL], 2026-12-05). AI safety gate not passed; human review required (DR-25).
- Surveyed count phrases on top-level pages (disclosed), then wrote and hashed the prereg and check_counts.py.
- Control (290 experiments in a copy) listed; real run listed 11; hand dispositions: 10 (a), 1 (c) Q-2721.
- Added counting_rules.py (release.json counting_rules; glossary section) and the gate check C1 with count_dispositions.json.
- First gate run failed on Q-2721 as expected; glossary table first produced false counts by cell adjacency, fixed by column order.
- A variable-name clash in the gate (ex) broke the build once; fixed.
