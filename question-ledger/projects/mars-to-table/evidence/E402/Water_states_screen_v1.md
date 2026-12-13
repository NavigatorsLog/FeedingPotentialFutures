# Water states screen, version 1 (E-402, DR-134)

AI safety gate not yet passed; human review required (DR-25).

Navigator's Log R&D · Mars to Table · 2026-12-13 · Exploratory (maturity 0). Choices marked [CL] are Claude's.

## Why this exists
Christopher asked (DR-134) whether newer findings about the states of water could help build a better water system. This is a first screen: which findings are real, which work at the conditions a growth room actually has, and which could change a design decision.

**Honesty note:** the candidate list and the grading rule below were written before the searches, but they were not hashed until afterwards. So this screen is exploratory (maturity 0). It points to studies to run; it does not support any design claim yet.

## Grading rule
- **Evidence:** E established (textbook or several independent groups); M emerging (peer reviewed, few groups); C contested (critical reviews against it); X no peer review.
- **Conditions:** does it happen at 0 to 40 °C and 50 to 101 kPa, or can it be made to happen there?
- **Lever:** which job it could help with: thermal storage or freeze protection, purification and recovery, root zone, air and humidity.
- **Action:** STUDY if E or M, conditions yes, and a lever exists; WATCH if the lever is indirect; NO ACTION if the conditions are wrong; REJECT as a design basis if C or X.
- **Decoy:** "structured" or magnetically treated water sold for plants. It must come out REJECT.

## Results
| Finding | Evidence | At room conditions? | Lever | Action |
|---|---|---|---|---|
| Semiclathrate (ionic clathrate) hydrates: water cages around a salt that melt and freeze at about 9 to 12 °C, 160 to 200 kJ/kg | E (several labs; used for air-conditioning cold storage) | Yes | Thermal storage for the freeze hold, at the crops' chilling limit | **STUDY** |
| Water held liquid below 0 °C in sealed, constant-volume (isochoric) containers | M (one group's line of work, several papers) | Yes, just below 0 °C | Freeze-tolerant sealed lines and pump casings (OI-138); cold food storage without deep freezing | **STUDY** |
| Water in nanometre channels loses most of its dielectric constant (a dead layer 2 to 3 molecules thick) | M (one landmark experiment) | Yes, but only at the nanoscale | Membranes for water recovery; understanding, not a design input | WATCH |
| Hydrogels and sorbents that soak up water, including from air | E to M (many reviews) | Yes | Root-zone buffer, humidity capture | WATCH |
| Two liquid forms of water (low and high density) | M to E (simulation and X-ray evidence, 2018 to 2020) | No: only deeply supercooled, near 200 K and under pressure | Explains water's oddities; no lever | NO ACTION |
| New ices, including medium-density amorphous ice (2023) | E for the observation | No: made by ball-milling at about -200 °C | None for the habitat | NO ACTION |
| Exclusion-zone or "fourth phase" water | C (critical reviews compare it to polywater) | — | — | **REJECT** as a design basis |
| Decoy: "structured" or magnetically treated water | X; listed among water's episodes of pathological science | — | — | **REJECT** (decoy caught) |

## The two worth studying

**1. A water-based phase-change store at the right temperature.** Plain water releases about 63 kJ/kg cooling from 20 to 5 °C. Ice gives 334 kJ/kg but only at 0 °C, too cold for the crops. A semiclathrate hydrate gives 160 to 200 kJ/kg at about 9 to 12 °C, which sits right at sweet potato's 10 °C chilling limit (E-069). First-pass arithmetic [CL]:
- A Moon room loses about 690 W at the present blanket basis.
- Over 100 h that is about 248 MJ.
- Plain water would need about 4 t per room to supply it, which matches E-401.
- A hydrate store would need about 1.3 to 1.4 t.
- That could save something like 8 to 10 t per base.

Costs to weigh:
- The salt solution is not drinking or plant water, so it would no longer double as a reserve.
- These hydrates can supercool and need a nucleation trigger.
- The salts come from Earth.
- The arithmetic leaves out tank and heat-exchange design.

**2. Constant-volume (isochoric) containers.** Water sealed in a rigid, completely full vessel resists freezing below 0 °C, and if it does freeze, ice formation is limited. That could matter for the flooded pump casings and lines that OI-138 still lists, and possibly for food storage. It needs a test of burst safety at the habitat's coldest sinks before it counts for anything.

## Next
Opened as OI-536 (study items 1 and 2). Neither changes a drawing yet.

## Sources
- SRC-194 Semiclathrate hydrates as cold-storage PCMs: Frontiers in Chemistry 2020 (TBPOx 9.4 °C, 186 kJ/kg); RSC Advances 2017 (TBA 2-hydroxybutyrate 285.3 K, 177 kJ/kg; family melts 270 to 300 K); J. Chem. Eng. Data 2023 (161 to 172 kJ/kg).
- SRC-195 Isochoric supercooling and freezing: Bilbao-Sainz and Rubinsky, npj Science of Food 2025; isochoric supercooling stability studies (NSF PAR 10471653, 10471648).
- SRC-196 Fumagalli et al. 2018, Anomalously low dielectric constant of confined water, Science 360:1339.
- SRC-197 Two liquid states of supercooled water: Kim et al. 2020, Science 370:978; Debenedetti, Sciortino and Zerze 2020, Science (simulations).
- SRC-198 Rosu-Finsen et al. 2023, Medium-density amorphous ice, Science 379:474.
- SRC-199 Elton et al. 2020, Exclusion zone phenomena in water: a critical review, Int. J. Mol. Sci. 21:5041; Elton and Spencer, Pathological water science (arXiv 2010.07287).
- SRC-200 Hydrogel and sorbent water-harvesting reviews: ACS Materials Au 2022, 2:576; Li and Wang, Nature Water 2023, 1:573.
