# Parts lists for TP-30 and TP-31, version 1.1 (quantities only, no prices)

AI safety gate not yet passed; human review required (DR-25).

Navigator's Log R&D · Mars to Table · 2026-12-17 · Decision DR-142 · Record E-412 · Quantities computed by parts_E412.py from inputs_E412.json (every number sourced or marked [CL]).

**Version 1.1 (2026-12-17, DR-143, E-413):** Christopher adopted the four recommendations. The changes are struck through and replaced below; new amounts come from calc_E413.py. Amendments: TP-30 amendment 1, TP-31 amendment 1.

Nothing here is priced, quoted or bought. Choices marked [CL] were made by Claude, not Christopher. "Ext." means parts needed only if the test's one extension is triggered. Options are lettered; a recommended option is marked [CL].

## In plain language
- **TP-31 (sweet potato tips) is a small build.** It needs 24 channels, each with its own 20 L tank and pump. Under the lights that is 3.3 x 1.2 m of plants, 72 slips, about 2.7 m3 of nutrient solution, two balances and a drying oven.
- **TP-30 (robot cell tending time) is a big build,** and listing its parts exposed a problem in TP-30 itself. To feed the cell 2.2 to 2.9 ripe trays a day for 28 days, it needs 62 to 82 mature crop trays. For sweet potato, keeping that rate going means 188 to 247 trays growing at once, which is a whole growth room. TP-30 as written cannot run on a bench. Section 2.6 gives three ways round this; two of them need a TP-30 amendment before anything starts.
- **A check on E-408 turned up.** Under TP-31's rule (cuts every 14 days from day 42, stopping 3 weeks before harvest), only **2 tip cuts** fit in the 85-day sweet potato cycle. E-408's 5.7 kg a week of tip greens used SRC-210's yield per plant. That study's season length and number of cuts are not in its abstract, so the 5.7 kg may be high. TP-31 measures the tip yield directly, which settles it.
- ~~**Four choices for you** are listed in section 4: crop supply for TP-30, how big the cell is, vine separation in TP-31, and how TP-31 dries roots.~~ **All four decided (DR-143):**
  - TP-30 runs on real trays at 1 a day, with 4 burst days of 3 trays to check the scaling, on the D-410 cell without elevators. That needs 62 sweet potato trays growing (20.5 m2 under light), not a growth room.
  - TP-31 gets 26 mesh dividers and dries whole roots.
  - TP-31's tasting is at both tip cuts.

---

## 1. TP-31: sweet potato tip harvest

Design basis: 12 channel pairs (24 channels), plus 6 pairs (12 channels) once if NOT SHOWN. Each channel is 0.15 m wide x 0.15 m deep x 0.60 m long at 2% slope (12 mm fall) with 2 plants 0.25 m apart, matching the design tray (Tray root-zone spec v1). Light is 28 mol/m2/d over 12 h, which is 648 umol/m2/s at the canopy (DV-009). The cycle is 85 days.

### 1.1 Channels and bench
| Part | Base | Ext. | Specification and options |
|---|---|---|---|
| Channel bodies | 24 | 12 | Inside 150 x 150 x 600 mm; lid with 2 plant holes at 175 mm and 425 mm from the inlet end (0.25 m apart). **Option A [CL]:** fabricate from food-grade HDPE sheet, 3 mm, white outside and black inside (light-tight): 0.466 m2 per channel with 15% waste, so 11.18 m2 (ext. 5.59 m2). **Option B:** food-grade PVC square duct, 150 x 150 mm inside, cut to 0.60 m: 5 lengths of 3.0 m (ext. 3 more), with lids cut from 2.16 m2 of 3 mm HDPE sheet (ext. 1.08 m2). **Option C:** commercial NFT gutter of 100 to 125 mm. Not to the 0.15 m design channel, so results would be labelled "not to design channel". |
| End caps (for B only) | 48 | 24 | 150 x 150 mm, solvent-weld or push-fit |
| Inlet fittings | 24 | 12 | Barbed, 13 mm (1/2 in), through the high end of the lid or wall |
| Drain bulkheads | 24 | 12 | 25 mm (1 in), at the low end, with a 25 mm elbow back to the tank |
| Plant collars | 58 | 29 | Foam collars for 48 (ext. 24) plants plus 20% spare |
| Vine dividers (added in v1.1, TP-31 amendment 1 C1) | 26 | 13 | Open, light-coloured mesh, 0.60 m long x 0.60 m tall above the lid [CL]; one between each pair of neighbouring channels and at each row end (13 per row). Light is mapped with the dividers in place. Fixings: 2 per divider (52; ext. 26) [CL]. |
| Bench | 1 at 3.6 x 1.2 m | adds 3.6 x 0.6 m | Two rows of 12 channels at 0.275 m pitch (half a tray width) need 3.30 x 1.20 m; bench margin 0.15 m each end [CL]. The extension adds a third row. Bench top set to 2% fall along the channel, or level with 12 mm shims at the inlet end: 24 shims (ext. 12). Load: 24 channels at roughly 20 kg wet each, about 480 kg on the bench [CL estimate]. |
| Tank shelf under bench | 1 | 1 | Holds 24 (ext. 12) tanks of about 0.30 x 0.40 m each (about 2.9 m2), below the 4.3 m2 bench |

### 1.2 Solution, one tank and pump per channel (TP-29 A1 rule)
| Part | Base | Ext. | Specification and options |
|---|---|---|---|
| Tanks | 24 | 12 | Food-grade, opaque, lidded. **Option A:** 10 L (top up about every 9 days at 1.09 L/day). **Option B [CL]:** 20 L (about every 18 days). **Option C:** 40 L (about every 37 days; steadier solution, more floor space). |
| Pumps | 24 | 12 | Submersible, at least 120 L/h at 0.5 m head (covers the 2 L/min maximum) |
| Flow valves | 24 | 12 | 13 mm inline ball valve, set to 1 L/min (0.5 at planting) |
| Pump switches | 24 | 12 | **Option A:** plain inline switch. **Option B:** lockable switch, if the bench shares TP-29's room and lockout kit. |
| Supply tube | 30 m | 13 m | 13 mm inside diameter, about 1.0 m per channel plus 10% |
| Drain tube | 15 m | 7 m | 25 mm inside diameter, about 0.5 m per channel plus 10% |
| Aeration (optional) | 24 stones, 2 air pumps | 12 stones, 1 air pump | Not required by TP-31; same in both arms if used |
| Power | 4 strips of 6 outlets, GFCI protected | 2 strips | Pumps only. Lights go on a separate circuit. |
| Flow check | 1 graduated cylinder (1 L) | | Timed fill against the 1 L/min setting |

### 1.3 Light
| Part | Base | Ext. | Specification and options |
|---|---|---|---|
| Fixture output needed | at least 3,208 umol/s in total | at least 1,604 umol/s more | 648 umol/m2/s over 3.96 m2 (ext. 5.94 m2), with 80% of fixture output reaching the canopy [CL] |
| Fixtures | see options | see options | **Option A:** 2 fixtures of at least 1,700 umol/s (ext. +1). **Option B [CL, more even]:** 4 fixtures of at least 850 umol/s (ext. +2). **Option C:** 6 fixtures of at least 560 umol/s (ext. +3). |
| Hangers | 1 adjustable pair per fixture | same | Height set by the PPFD map |
| Timer | 1 | | 12 h on, 12 h off |
| Quantum (PAR) sensor | 1 | | Map 12 points per row before planting; plan for within 10% of 648 [CL] |

### 1.4 Nutrient solution
SRC-210 used a "modified half Hoagland" solution, and its modification is not in the abstract. The amounts below use standard Hoagland No. 1 at half strength [CL].
- About 2,699 L over the campaign: a 480 L first fill plus about 2,219 L of make-up at 1.09 L per channel per day for 85 days.
- The extension adds about half again.

| Part | Base | Ext. |
|---|---|---|
| Potassium nitrate (KNO3) | 0.82 kg | +0.41 kg |
| Calcium nitrate tetrahydrate | 1.28 kg | +0.64 kg |
| Magnesium sulfate heptahydrate | 0.67 kg | +0.33 kg |
| Monopotassium phosphate (KH2PO4) | 0.18 kg | +0.09 kg |
| Micronutrient mix and chelated iron | enough to dose 2.7 m3 at half Hoagland levels | +1.35 m3 |
| Clean water (RO, or tap water tested first) | 2.7 m3 | +1.35 m3 |
| Mixing drum and stirrer | 1 x 200 L, 1 stirrer | |
| pH meter and buffers | 1 meter; pH 4 and pH 7 buffer, 500 mL each | |
| EC meter and standard | 1 meter; 1.413 mS/cm standard, 500 mL | |
| pH down and pH up | 1 L dilute acid (nitric or phosphoric); 1 L potassium hydroxide solution | |

### 1.5 Plants
| Part | Base | Ext. | Options |
|---|---|---|---|
| Georgia Jet slips | 72 (48 planted + 50% spare [CL]) | 36 | **Option A [CL]:** certified virus-free slips from one lot. **Option B:** grow cuttings from mother plants started 4 to 6 weeks earlier. For the maturity rule, the second campaign needs another 72 from a different lot. |

### 1.6 Measuring, blinding and the decoy
| Part | Base | Ext. | Specification and options |
|---|---|---|---|
| Scorer balance | 1 | | Capacity at least 4,200 g, readability 0.01 g (fresh roots about 0.9 kg per channel; dry about 0.23 kg) |
| Director balance (decoy bags) | 1 | | Separate unit, capacity at least 2,000 g, readability 0.1 g or better |
| Check masses | 1 x 2 kg, 1 x 200 g | | ASTM class 4 or OIML F1 [CL] |
| Drying oven | 1 | | Forced-air, 60 to 70 degC [CL]. Estimated load about 21.6 kg fresh roots (5.4 kg dry), from SRC-210's 450 g a plant. **Option A:** an oven of at least 100 L with 6 or more shelves, drying sliced roots in 2 to 3 batches (fresh mass weighed first). **Option B:** dry a weighed slice subsample per channel. That is faster, but TP-31 says roots are "oven-dried to constant mass", so B needs an amendment before planting. **Chosen (DR-143): Option A, whole roots.** Also added: 1 refrigerator of at least 150 L held at 2 to 5 degC for bagged roots waiting for the oven, 1 knife and 1 cutting board for 5 mm slices [CL] (TP-31 amendment 1 C2). |
| Root bags | 32 | 14 | Large paper bags: 24 channels + 2 decoys + 20% spare (ext. 12 + 20%) |
| Coded labels | 63 | 29 | Two per bag (bag and oven tray) plus spare |
| Tip bags | 24 | 12 | Tip arm only: 12 channels x 2 cuts (days 42 and 56) |
| Clipping bags | 120 | 60 | Both arms: 24 channels x up to 5 prunings, set in the run sheet [CL] |
| Secateurs | 2 | | One per arm [CL], with 1 L of 70% ethanol for wiping between channels |
| Temperature and humidity loggers | 2 | 1 | 10-minute logging, one per row (the same type as TP-29) |
| Coin-toss record | 1 bound notebook | | Arm assignment made before planting |
| Taste panel | ~~15~~ 10 score sheets, 1 steamer | | ~~5 tasters x 3 cuts. The rule allows 3 tasting cuts, but only 2 cuts fit the cycle, so this needs a fix before planting (section 4).~~ 5 tasters x 2 cuts (TP-31 amendment 1 C3). |

---

## 2. TP-30: harvest cell tending time

Design basis (E-132, D-410):
- The overhead gantry spans a 6.94 x 2.71 m work area on two rails 2.50 m up. The bridge underside is at 2.32 m and the handoff shelf at 0.9 m.
- Loaded trays weigh up to 20 kg.
- The cell runs 28 test days after a shakedown of up to 14 days, plus one 14-day extension at most.

### 2.1 Cell size options (chosen: B, DR-143)
| Part (D-410 tag) | **A. TP-30 minimum** | **B. D-410 cell without elevators [CL]** | **C. full D-410 cell** | Specification |
|---|---|---|---|---|
| Overhead gantry (GHR) | 1 | 1 | 1 | X 6.94 m, Y 2.71 m, Z at least 1.42 m (2.32 to 0.90 m); payload at least 25 kg (20 kg tray + about 5 kg tool [CL]) |
| Gantry frame | 1 freestanding frame, 2 rails of 6.94 m on at least 6 posts [CL] | same | same | Rail top 2.50 m. The demonstrator has no vessel wall, so the frame stands alone. |
| Tool changer | 1 (2 ports used) | 1 (4 ports) | 1 (4 ports) | |
| Tools | tray gripper 1, uprooting gripper 1 | tray gripper, knife, fruit picker, uprooting gripper: 1 each | same as B | Sweet potato first (DV-189), so A carries the two tools it needs |
| Tuber and pod drum (TSD) | 1 | 1 | 1 | Radius 0.30 m (E-132) |
| Cutting table (CUT) | 0 | 1 | 1 | Wheat and dry bean |
| Picking stand (PCK) | 0 | 1 | 1 | Pepper |
| Wash station (WSH) | 1 | 1 | 1 | |
| Reseed station (RSD) | 0 | 1 | 1 | A leaves reseeding by hand, so its tending is not measured |
| Handoff shelves (HS) | 2 | 4 | 4 | 0.9 m high |
| Tray elevators (TEL) | 0 | 0 | 8 | Only meaningful with tiered growth racks beside the cell |
| Produce bins (BIN) | 2 | 4 | 4 | [CL] one per crop stream |
| Residue bins (BIN-R) | 1 | 2 | 2 | |
| Crew bench (BNC) | 1 | 1 | 1 | |
| Controller with safety functions | 1 | 1 | 1 | |
| Emergency stops | 4 | 4 | 4 | One at each corner of the work area [CL] |
| Area safety scanners | 2 | 2 | 2 | The vertical axis drops only into zones with no one in them (E-132) |

### 2.2 The measuring instrument (all options)
| Part | Quantity | Specification and options |
|---|---|---|
| Overhead cameras | 2 | One over each half of the 6.94 m work area [CL]; continuous recording |
| Video storage | **Option A [CL]:** 2 x 4 TB (record 16 h a day; about 3.2 TB over 56 days, kept as a mirrored pair). **Option B:** 2 x 6 TB (record 24 h; about 4.8 TB). | At about 1.8 GB per camera-hour [CL] |
| Logging tablets | 2 | One in use, one spare; the event form has the 4 categories and cause codes |
| Video audit | no parts | 6 audit days (20% of 28), logged by the auditor on the spare tablet or a PC |

### 2.3 Planted faults (decoy) and hand baseline
| Part | Quantity | Use |
|---|---|---|
| Nozzle blanking caps | 2 | Blocked wash nozzle |
| Pre-dulled spare blades | 2 | Dull blade (knife tool or cutter) |
| No parts | | Tray out of position (2 of the 6 faults) |
| Hand tools for the baseline | 2 knives, 2 secateurs, 4 crates | 4 hand-baseline days |

### 2.4 Crop trays: the problem TP-30 did not size
| Quantity | Value |
|---|---|
| Mature trays used in the 28 test days | 62 to 82 |
| With the 14-day shakedown | 93 to 122 |
| With the extension, at most | 163 |
| Sweet potato trays growing at once to keep 2.2 to 2.9 a day coming (85-day cycle) | **188 to 247**, about 62 to 82 m2 of tray under full crop light |

**Ways round it (a choice for Christopher; B and C need a TP-30 amendment before anything starts):**
- **Option A, as written:** a growth room of 188 to 247 trays in rotation, with their channels, tanks and lights, or a mixed-crop room at E-132's crop mix. In practice this is one room of the Earth twin.
- **Option B [CL]:** real crop trays at a lower rate (for example 0.5 a day: 21 trays over 42 days, about 43 growing), with tending reported per tray and per day. Risk: some tending (watching, cleaning) is per day, not per tray, so it may not scale down in proportion. The amendment would have to say how the result is scaled.
- **Option C:** real crop trays at a lower rate topped up to 2.2 to 2.9 a day with 20 kg mock trays. Handling and supervision are tested at full rate, but harvest jams only on the real trays. The amendment would label the mock-tray share.
- Trays themselves: the design tray, 0.55 x 0.60 m. Count = trays growing + 10% spare [CL]: 207 to 272 (A), ~~about 48 (B)~~, set by the real-tray rate (C).

**Chosen (DR-143): Option B, as set by TP-30 amendment 1.** Rate 1 tray a day; 4 hidden burst days of 3 trays (held ripe up to 3 days). The 28 test days use 28 trays: 12 on burst days, then 16 days with 1 tray and 8 days with none. Harvested: 42 trays, or 56 with the extension.

| Supply grow area for option B | Quantity | Specification and options |
|---|---|---|
| Design trays (sweet potato) | 62 | At most 56 growing at once (one planted a day), plus 10% spare [CL]; 2 channels and 4 plants per tray (tray spec v1) |
| Tray area under light | 20.46 m2 | 62 x 0.33 m2 |
| Fixture output needed | at least 16,575 umol/s | 648 umol/m2/s, 80% reaching the canopy [CL]. **Option A:** 10 fixtures of at least 1,700 umol/s. **Option B [CL]:** 20 of at least 850. **Option C:** 30 of at least 560. |
| Shared supply tanks | 7 | One per 10 trays [CL]; the supply trays are not test units, so shared solution is allowed. About 100 L each [CL]. |
| Supply pumps | 7 | At least 1,200 L/h at 0.5 m head (20 channels at 1 L/min) |
| Water use | about 135 L/day | 124 channels x 1.09 L/day |
| Slips | 372 | 248 plants plus 50% spare [CL] |
| Solution salts and meters | | Same recipe as TP-31 (section 1.4), scaled by the supply water use; meters shared |

### 2.5 Shared with TP-29 and TP-31
If all three tests use the TP-29 bench room (option B of the TP-29 run plan), these are bought once:
- the drying oven and balances;
- the pH and EC meters;
- the quantum sensor;
- the loggers;
- the lockout kit.

TP-31's 24 tanks and pumps are separate from TP-29's, because each test needs its own channels.

**A cascade worth knowing:** DV-189 says the demonstrator should start on sweet potato. TP-31's 24 channels ripen on one day, so they could give the cell its first real harvest during the shakedown. They would supply only 12 tray-equivalents once, and roots must stay bagged by channel for TP-31's blind weighing.

---

## 3. People (not parts, listed so the scale is clear)
- **TP-31:** an operator, a scorer and a test director (3); 5 tasters.
- **TP-30:** an operator, a test director and an auditor (3).

---

## 4. Choices for Christopher (all decided 2026-12-17, DR-143: 1 B, 2 B, 3 A, 4 whole roots)
1. **TP-30 crop supply:** A (a growth room), B (lower real-tray rate; amendment) or C (real plus mock trays; amendment). My recommendation is B [CL].
2. **TP-30 cell size:** A (minimum), B (D-410 without elevators) or C (full). My recommendation is B [CL].
3. **TP-31 vines:** neighbouring channels are 0.275 m apart, and sweet potato vines will cross between the two arms.
   - **Option A [CL]:** 26 mesh dividers (13 per row), 0.60 x 0.60 m, between channels (ext. 13).
   - **Option B:** train vines back daily (labour only).
   - **Option C:** leave an empty channel between the arms of each pair, which makes the bench about 6.6 m long.
4. **TP-31 drying:** whole roots, as written (oven option A), or a slice subsample (option B, which needs an amendment). TP-31 also allows 3 tasting cuts but only 2 tip cuts fit the cycle, so the tasting count needs the same pre-planting fix.
