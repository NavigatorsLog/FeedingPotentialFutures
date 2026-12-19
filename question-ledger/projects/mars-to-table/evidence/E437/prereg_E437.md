# E-437 preregistration: T0 crop research payload mass (OI-553, DR-162)
AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices.

**Disclosure:** while choosing the anchors I worked a rough mental figure for look B (about 400 kg/m2) and for the control (about 2x the GHM). This is disclosed, as in E-233. The rules below were written after that and are not tuned to move any verdict.

**What is weighed:** T0 dry hardware (sealed chamber, lights, air and thermal control, root zone, sensors, controls) plus its working water. Not the habitat it sits in, nor launch packaging.

**Look A, bottom-up from our design:** 57 kg/m2 x 1 m2, times a small-scale factor of 1 (at-scale efficiency) to 8.5 (EDEN's small-scale penalty, C-143), plus 10 to 40 kg of water.

**Look B, top-down from built sealed chambers:** mass per m2 of growth area, interpolated on a log-log line between the Biomass Production System (sealed, flown; 54.4 kg, 0.104 m2) and EDEN ISS subsystems (total less container; 12.5 m2), read at 1 m2, plus the same water.

**Decoy / floor:** VEGGIE (4.7 kg, 0.17 m2) is open and uses cabin air. Rule: it is shown as the unsealed floor only and is never used as a T0 estimate. A sealed chamber that measures gas exchange cannot weigh what VEGGIE weighs.

**Rules (fixed now):**
- **R1 class:** report the NASA class of each look's low and high: under 100 kg is tens of kg, 100 to 999 kg is 100s of kg, and 1,000 kg or more is ton class.
- **R2 fit:** PASS if both looks' high ends are at or under 1,000 kg [CL]. That is half of the smallest Phase 1 lander cargo (about 1 to 2 t), and half of one 2 t logistics pallet.
- **R3 agreement:** the looks agree if their ranges overlap. The maturity stays at 1 either way.
- **Control:** extend look B's line to 658 m2. It must land within 0.5x to 2x of the DLR GHM's hardware plus structure (119.8 kg/m2), or else look B's scaling is reported as unreliable.
