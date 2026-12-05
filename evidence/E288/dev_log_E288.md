# E-288 development log

AI safety gate not passed; human review required (DR-25).

1. E-193 Route A (inputs_frozen.json): feed 6.88 kg dry/d, carbon 42%, all carbon to biogas (41.7%) or the thermal step; residue O2 6.55 kg/d; balance -5.19 kg/d.
2. BioSim FoodProcessor: dry waste = food - biomass (always negative). Incinerator: O2 consumed = fixed O2_NEEDED_BASE (capped by config 8.5 mol/h) regardless of waste; CO2 = O2 consumed. So the model made about 9 kg CO2/d from nothing and discarded all residue.
3. Patches (residue_route.patch): processor dry waste = biomass - food - returned water (floored at 0); incinerator O2 need = residue received x 35 mol/kg. fix9 jar. Config v0.6.5 caps 1.143 kg/h, 40 mol/h.
4. Runner: stand-in before arrival only; hourly O2 and residue ledger; tests T17, H1, H2.
5. Dev 60 d A1: ledger DryWaste read 0.00 (too few harvests); raw-module probe at day 32 confirmed the field names, with no harvest yet. Dev 75 d A1: residue 0.19 kg/d, burned 0.52 kg/d (includes crew waste), oxidizer O2 18.1 mol/d = 0.52 x 35; dry-waste store stayed at 0.01 kg; no sub-400 hours; stand-in after arrival 0.
6. Preregistration frozen; six runs launched.
7. After the runs: harvest logs give ~7.4 kg/d inedible dry (D1 r1), but the processor produced 2.4 to 2.9 kg/d. Source: BiomassStore.takeBioMatterMass, partial-take branch, reduces currentBioMatter.mass but not its edibleWaterContent or inedibleWaterContent. Every later partial take is credited with a share of the full original water, so the processor returns water that was never there and dry residue shrinks (floored at 0). This sixth BioSim bug is fixed in E-289.
