# E-553, amendment 3 (2026-12-31 14:59 PT) [CL], after final_2.json, before the layout
AI safety gate not yet passed; human review required (DR-25).

**What failed.** With cooler 12 moved, the set of amendment 1 passes at 0.8 and 0.9, but on the Moon at 0.6 three places miss: first piece with one group out 30.7 degC, second piece 30.9, emergency cooler of the third piece 32.2 (limit 30). Amendment 1 asked for all three settings.

**New set** (coolers_A3.json): first piece 2 x D24 and 2 x D28, each group one of each; second 2 x D24; third 2 x D15; emergency loop 2 x D24, 1 x D15, 1 x D24. Twelve coolers. I found it by trying sizes with the same program; the rules did not move, only the coolers. final3_E553.py does the same sums for mixed sizes.

**Places** come from a search for free room with the maker's sizes: nine lying, three standing.
