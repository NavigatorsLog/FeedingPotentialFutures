# E-450: food preservation, first screen (OI-555)

AI safety gate not yet passed; human review required (DR-25).

**Decision:** DR-171 / DR-170. Christopher: "I do not want to add an unreasonable amount of mass - I do think we would be foolish not to work out food preservation methods and processes to reduce unnecessary spoilage"

**Instrument:** prereg_E450.md, inputs_E450.json and run_E450.py, frozen in FROZEN_E450.txt before scoring. Control PASS: vinegar pickling rejected on mass, salt fermentation passes. DR-136 inputs rule: PASS.

## Plain-language summary
- **The cheapest preservation is not growing more than the crew will eat.** Lettuce can't really be preserved, so it is planned to be eaten fresh. Every other crop should still be planted to match eating, with preservation used for unavoidable surplus.
- **Grains, beans and peanuts mostly preserve themselves** when dried to the right moisture: about 13% for wheat, 11% for soybeans. They then keep in sealed bins for well over nine months, with no power and almost no added mass.
- **Fermentation (pickling in salt brine) is the mass-friendly way to pickle.** It needs only 2 to 2.5% salt by weight, no power, and no vinegar. It suits peppers and kale, and adds variety to the menu.
- **Vinegar pickling fails the mass rule,** because the vinegar has to be shipped. That holds unless vinegar is someday made on the base. My vinegar share is not yet from a source.
- **Drying works for tomatoes, peppers, kale, mushrooms and potato flakes.** It uses BVAD's small dehydrator (4.5 kg, 0.55 kW). The water driven off goes into the cabin air and comes back as condensate, so nothing is lost.
- **Tubers keep for months in cool rooms,** but they need two temperatures. Potatoes are 4 to 10 C (4 to 8 months). Sweet potatoes are 12.5 to 15 C (6 to 10 months), and colder injures them. That probably needs new storage space and is marked CHECK.
- **Home canning of low-acid food is rejected** for safety unless a pressure canner is added.

## Screen
| Crop group | Method | Verdict |
|---|---|---|
| All | Do not overgrow (plan planting to eating) | ADOPT |
| Grains and legumes | Dry storage at safe moisture, sealed bins | ADOPT |
| Tubers | Cool storage, two zones | CHECK (new space and power) |
| Tubers | Drying (flakes) | ADOPT |
| Tubers | Freezing | ADOPT (power: BVAD fridge/freezer 1.725 kW) |
| Tubers | Home canning, low-acid | REJECT (safety) |
| Tomato, pepper | Salt fermentation (pepper) | ADOPT |
| Tomato, pepper | Drying | ADOPT |
| Tomato, pepper | Vinegar pickling | REJECT (mass; share unsourced) |
| Tomato, pepper | Freezing | ADOPT |
| Lettuce | Plan to eat fresh | ADOPT |
| Kale | Salt fermentation; drying | ADOPT |
| Mushrooms | Drying | ADOPT |

**Nutrients:** vitamin C is the most fragile. Heat steps lose the most. Fermentation and freezing, after the first blanch, keep more (SRC-299).

## What it adds to the food store (E-448)
Preserved surplus counts as spare food. Bins of dried grain and beans are the most mass-efficient way to build the food cover, and so to let a crew leave the collapse reserve behind.

## Next steps
- **Size it against the crop plan:** how much surplus each crop actually makes, how much salt, bin volume and storage space that needs, and how much crew time.
- **Galley equipment:** confirm the design's galley line includes BVAD's dehydrator and fridge/freezer.
- **Fermentation safety:** check pH and salt steps against tested procedures, and add a pH sensor to the off-site monitoring.
- **Vinegar:** source a vinegar share before the REJECT is final.

## Limits
- This is a first screen. Verdicts follow the rules, not measured spoilage on the base.
- The 3% mass limit is Claude's choice [CL].
- Maturity 1.
