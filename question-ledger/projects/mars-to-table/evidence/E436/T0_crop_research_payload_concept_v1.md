# T0 crop research payload, concept v1 (E-436)

AI safety gate not yet passed; human review required (DR-25).

**Decision:** DR-161. Christopher, 2026-12-18 17:17: "T0 first."

**Instrument:** prereg_E436.md, inputs_E436.json and run_E436.py, frozen in FROZEN_E436.txt. DR-136 inputs rule: PASS. Control: PASS.

## Plain-language summary
- **T0 is our design shrunk to a 1 m2 sealed crop chamber.** Its job is to measure on the Moon what NASA says it doesn't yet know about growing crops inside a life-support loop (data gap DN-056, long pole ULP-9).
- **It fits a single NASA Moon Base power node, by two independent estimates.**
  - Scaled from our full design: about 0.9 kW.
  - Anchored on NASA's own Advanced Plant Habitat (APH), whose rack allowance is 1.5 kW for 0.17 m2: about 1.8 kW, because small research chambers carry heavy fixed overhead.
  - Both are under the 3 kW low end of a node. The two looks differ by a factor of 1.9, which is the honest spread.
- **It covers 10 of the 11 measurements NASA lists for DN-056.** The one it does not cover is turning human and crop waste into resources, which needs the full system's residue loop. That is a reason to plan a later T1 that includes it.
- **It would turn five of our Earth-bench tests into Moon tests,** moving them from PARTIAL to DIRECT against NASA's crop gaps:
  - TP-20 yield;
  - TP-21 oxygen output;
  - TP-16 condensate recovery;
  - TP-26 low-light survival;
  - TP-29 pump-stop tolerance.
- **If its power node runs on sunlight,** keeping the plants alive with the lights off through a 354 h shadow takes about 48 kWh of storage.
- **Mass is not estimated yet.** APH's mass is not published where I could find it, and I would rather leave it open than guess.

## Concept
| Item | v1 choice | Why |
|---|---|---|
| Growing area | 1 m2 lit, sealed chamber with its own atmosphere | Gas exchange (CO2 uptake, O2 output, respiration) can only be measured in a closed volume |
| Placement | Inside a NASA Moon Base habitat (Phase 3) [CL]; a surface version like LEAF is the fallback | Crew can sow, harvest and return samples; the habitat gives a pressure shell and thermal stability |
| Crops | A dwarf wheat (staple; seed-to-seed for ULP-9's multigenerational aim) and lettuce (NASA's Veggie heritage, and in our menu) [CL] | One staple and one fresh green; both are in our crop plan |
| Light | LEDs, our spectrum and photoperiod rules | Same hardware family as the full design |
| Root zone | Our tray and root-zone spec (Tray root zone spec v1) at 1 m2 | Same as the full design, so results carry upward |
| Water | Closed: condensate returned; make-up logged | Gives transpiration and water use directly |
| Autonomy | Runs unattended between crew visits; a design target of 21 days without Earth contact [CL] | Matches Mars conjunction blackouts (E-435), so the Moon run also proves the Mars mode |
| Shadow mode | Lights off, roots and air kept alive on 48 kWh through 354 h if the node depends on sunlight; TP-26 sets how long the crop tolerates darkness | E-432, E-434 |

## How T0 measures each DN-056 parameter
| DN-056 parameter | T0 method |
|---|---|
| Shoot and root growth rate | Stereo cameras daily, plus harvest weights at set days |
| Seed germination | Camera count of seedlings against seeds sown |
| CO2 uptake | CO2 drawdown in the sealed chamber while lit |
| O2 generation | O2 rise while lit (paramagnetic sensor, as on D-612) |
| Respiration | CO2 rise in the dark period |
| Nutrient uptake | Solution volume, conductivity and ion samples at each top-up |
| Transpiration | Condensate from the chamber coil, weighed (as TP-16) |
| Harvest index | Edible over total dry mass at harvest |
| Phytonutrients | Frozen samples returned to Earth (TP-25 lab methods) |
| Water use and recycling | Make-up water against condensate returned |
| Resource generation from wastes | **Not covered** (needs the residue loop; a later tier) |

## Next steps (for OI-553)
- Mass estimate: from our growth hardware per m2 (E-012) plus chamber, environmental control and avionics, checked against NASA's cargo classes (100s of kg for small deliveries, 4 t pressurized).
- Crop timing: how many wheat generations fit a 135-day run (APH's experiment length) or a continuous Phase 3 presence.
- Then a T0 test plan, frozen before any hardware.

## Limits
- Power look (b) treats APH's whole rack allowance as overhead plus lighting. APH may not draw its full 1.5 kW, so look (b) is an upper estimate.
- The lighting ratio comes from the earlier P9 crop plan (117.9 to 118 kW of light, C-243 and E-046), divided by today's 355.3 m2 [CL]. P9 had about 352 m2; using that gives 0.335 kW/m2 and look (b) 1.79 kW, no change to the verdict. The inputs file's source note cites C-243 / E-046 and is left as frozen.
- Placement inside a habitat assumes NASA would host it.
- Maturity 1.

## Sources
- SRC-264 NTRS 20160005065: APH growth area 1,708 cm2, experiments up to 135 days.
- SRC-265 NTRS 20160009489: APH needs four 28 VDC feeds, maximum 1,500 W total.
- SRC-260 NASA HSMD-400 Data Gaps workbook: DN-056 target measurement parameters.
- SRC-257 NASA HSMD-400 Volume 02: power nodes of at least 3 to 5 kW.
