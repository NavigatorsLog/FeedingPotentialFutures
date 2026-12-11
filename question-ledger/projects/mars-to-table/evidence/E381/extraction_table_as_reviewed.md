# E-381 extraction table (to verify)

AI safety gate not yet passed; human review required (DR-25).

For each row, open the source and check that the extracted claim and every number match what the source says. Mark each row `confirmed`, `wrong` (say what the source actually says) or `unverifiable` (the source could not be opened or does not cover it).

| Row | Source | Extracted claim |
|---|---|---|
| R1 | Liu, Masabni and Niu 2025, HortScience 60(7):1208-1217, https://journals.ashs.org/view/journals/hortsci/60/7/article-p1208.xml | Lettuce 'Casey' in NFT. Intermittent flow schemes were 15 min flow / 45 min no flow and 15 min flow / 105 min no flow. Organic lettuce fresh weight rose 71% when the no-flow period went from 0 to 105 min. |
| R2 | Freitas et al. 2021, Irriga (Botucatu) special edition pp. 67-96, https://revistas.fca.unesp.br/index.php/irriga/article/download/4253/4145/21935 | Lettuce in DFT (deep flow, PVC tubes), recirculation intervals 0.25, 2 and 4 h, mean air temperature about 26.75 degC. 'Robusta' fresh shoot mass was significantly reduced (about 22%) at the 2 h interval compared with 0.25 h. 'Gloriosa' and 'Taina': up to 4 h judged feasible. |
| R3 | Barrett-Lennard et al. 1988, Australian Journal of Plant Physiology 15(4):585-598, https://publish.csiro.au/fp/PP9880585 | Wheat moved to hypoxic nutrient solution (0.003 mol O2 per m3) at early tillering. Hypoxia for 10-14 days had little adverse effect on shoot growth; seminal roots stopped growing; crown roots kept growing. |
| R4 | Yamauchi et al. 2014, Plant Signaling and Behavior 9:e28506, https://pmc.ncbi.nlm.nih.gov/articles/PMC4091475 | Seminal root tips of wheat seedlings grown under stagnant deoxygenated conditions died within 3 days. |
| R5 | Langenfeld and Bugbee 2025, https://pmc.ncbi.nlm.nih.gov/articles/PMC12687340 | Without bubbling or solution flow, dissolved oxygen quickly falls below 1 mg per L in planted hydroponic systems. |
| R6 | Roosta 2024, BMC Plant Biology, https://doaj.org/article/b45ae5ebfd3740f5bc40a6b7447eb637 | Bell pepper growth and photosynthesis are sensitive to oxygen stress in floating hydroponic culture (no time to harm given). |
| R7 | Qin and Ferrarezi 2025, HortScience 60(10):1744-1751, https://journals.ashs.org/view/journals/hortsci/60/10/article-p1744.xml | Dissolved-oxygen enrichment (10, 15, 20 mg per L) had no significant effect on kale growth. |
| R8 | Plant Physiology 2024, 197(1) kiae336, https://academic.oup.com/plphys/article/197/1/kiae336/7691841 | Common bean: during the very first hours of soil waterlogging, leaves dehydrated transiently to water potentials close to the turgor loss point. |
| R9 | PubMed 21921695, https://pubmed.ncbi.nlm.nih.gov/21921695/ | Rice, but not wheat, can germinate and elongate its coleoptile under anoxia. |

Write your result as JSON to /tmp/e381_review/verify_E381.json: {"rows": {"R1": {"verdict": "confirmed|wrong|unverifiable", "note": "..."}, ...}}.
