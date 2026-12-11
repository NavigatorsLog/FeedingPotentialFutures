# TP-29 Nutrient pump stop in the dark: crop tolerance to loss of flow (OI-519; E-380, E-381; DR-122)

AI safety gate not yet passed; human review required (DR-25). Written and frozen (sha256 in FROZEN_TP29.txt) on 2026-12-11, before any planting. No test has been run. [CL] marks Claude's choices.

## Plain-language summary
- **What it tests:** whether each crop survives 6 hours with its nutrient pumps stopped, lights off and fans off. Those are the conditions after the ride-through batteries run out in a power loss.
- **Why 6 hours:** a Mars module stays warm for 5.6 hours once the batteries are gone (E-380), and the literature can't say whether the crops last that long (E-381).
- **How it is set up:**
  - Each crop is tested at three ages: young, mid-season and near harvest.
  - Stopped channels are compared with matched channels whose pumps keep running.
  - Wilting is scored at set times during the stop. Root damage is scored a week later, and growth two weeks later.
  - The people scoring don't know which channels were stopped.
  - A planted "known bad" channel (roots blown dry on purpose) checks that the scoring can see harm when it is there.
- **The pass rule is fixed now:**
  - every plant recovers from wilting within 2 hours of restart;
  - root damage is no more than 10 points worse than the matched channel;
  - growth over the next two weeks is at least 90% of the matched channel, and the statistics give confidence it is not below 80%.
- **A crop passes only if all three ages pass.**
- **"Tolerates" needs two campaigns.** A pass in one campaign supports only "tolerated a 6-hour stop in one test". Using the word in the design needs a second, independent planting that also passes.

## Claim tested
With the nutrient pumps, grow lights and air fans all off, each grown crop tolerates 6 h with no solution flow without lasting harm. The trays drain to their tanks when the pumps stop (D-300).
- This covers the 5.6 h a Mars module holds 5 degC after the ride-through batteries are spent (E-376, E-380).
- E-381 found no source showing this for lettuce, kale, pepper, white potato, sweet potato, peanut or dry bean. For wheat the only source is standing low-oxygen solution, not drained channels.

## Article
- **Channels:** open-channel trays as drawn on D-300, in the same material and slope, with the same draining fall back to the tank and the same solution recipe and flow rate. They sit on Earth-twin benches in ordinary air.
- **Crops:**
  - the eight grown crops: wheat, white potato, sweet potato, peanut, dry bean, lettuce, pepper and kale;
  - mushroom is excluded, since it has no nutrient flow.
- **Stages, per crop:**
  - S1 young: 14 days after transplant [CL];
  - S2 mid-season: the onset of flowering, tuber or storage-root set, or heading [CL];
  - S3 near harvest: within the last 20% of the crop's cycle [CL].
  - These match TP-26's seedling, mid-cycle and near-harvest stages.

## Conditions during a stop (both arms)
- **Lights:** off from 1 h before the stop until 2 h after restart. In a power loss the lights are shed first (DR-60).
- **Air fans:** off for the same window, so the air is still.
- **Air temperature:** held at the module's normal night setpoint [CL]. This is conservative: a real Mars module cools toward 5 degC over the 5.6 h, which slows drying and root respiration.
- **Humidity:** not controlled. It is logged every 10 min.
- **Solution temperature:** at its normal setpoint in the tank.
- **Start time:** every stop starts at the same time of day, at the start of the normal dark period [CL].

## Treatments (per crop and stage)
| Treatment | Pumps | Channels | Role |
|---|---|---|---|
| Stop 6 h | off 6 h, then on | 4 | Decision |
| Control | running throughout | 4 (each paired with one stop channel: same bench, planted the same day) | Decision |
| Stop 3 h | off 3 h | 2 | Locates the edge (descriptive) |
| Stop 9 h | off 9 h | 2 | Locates the edge (descriptive) |
| Decoy (known harm) | off 6 h, with the channel lid lifted and a small fan blowing room air over the exposed roots | 1, unlabelled | Must be scored as harmed |

- **Size:** 13 channels per cell. 8 crops x 3 stages = 24 cells, so 312 channel runs.
- **Waves:** one crop at a time is acceptable [CL].
- **Randomization:** channels are assigned to treatments by a random draw before planting. The draw seed is recorded in the campaign log.

## Independent unit
- The channel, because plants in one channel share one root environment.
- Plants within a channel are subsamples and are averaged first.

## Measured
1. **Wilting score** of every plant, on a 0 to 4 scale [CL]:
   - 0: turgid;
   - 1: slight droop of the youngest leaves;
   - 2: clear droop of young leaves;
   - 3: most leaves flaccid;
   - 4: collapse.
   - Scored at 0, 1, 2, 3, 4.5, 6 and 9 h into the stop, and 0.5, 1 and 2 h after restart, with a photo at each time.
2. **Root damage at day 7 after restart:**
   - 20 root tips per channel, sampled on a fixed grid;
   - each tip classed white and firm, or brown, soft or dead;
   - reported as the percentage damaged.
3. **Growth:**
   - S1 and S2: shoot dry mass gained over the 14 days after restart. The stop channel and its paired control are harvested on the same day.
   - S3: edible yield at harvest, stop channel against paired control.
4. **Room conditions:** air temperature, humidity, solution temperature and dissolved oxygen in the tank, logged every 10 min. There is a photo of each stopped channel at 1 h to show it drained.

## Blinding
- The person who stops and restarts the pumps does not score anything. Pump isolation uses lockout and tag, recorded in the log.
- Channel tags are coded.
- The scorers do not know which channels were stopped, which is the decoy, or the draw.
- Both arms are dark and still, so the only difference is flow.

## Pass rule (fixed now)
For each crop and stage, at the 6 h stop:
- **(a) Recovery:** within 2 h of restart, every plant in every stopped channel scores 1 or less.
- **(b) Roots:** in every pair, damaged root tips at day 7 exceed the paired control by no more than 10 percentage points [CL].
- **(c) Growth:**
  - Take the ratio stop / control for each pair, on a log scale.
  - The mean ratio must be at least 0.90 [CL].
  - The one-sided 90% lower bound must be at least 0.80 [CL]. The bound is exp(mean of log ratios minus t(0.90, n-1) x SD / sqrt(n)), with n = 4 pairs.

**Verdict for a crop and stage:**
- **PASS** if (a), (b) and (c) all hold.
- **FAIL** if (a) or (b) fails in any pair, or the mean growth ratio is below 0.90.
- **NOT SHOWN** if (a) and (b) hold and the mean ratio is at least 0.90, but the lower bound is below 0.80.
  - One pre-committed extension adds 4 more pairs, judged on all 8 pairs.
  - If it is still below 0.80, the cell is treated as FAIL for design [CL]. A tolerance that can't be shown is not counted.

**Verdict for a crop:** TOLERATED A 6 H STOP only if S1, S2 and S3 all PASS. Otherwise HARMED, and the stage that failed is named.

**How sensitive this is** (planning check; numbers in the campaign log):
- For a crop that is truly unharmed, the expected lower bound with 4 pairs is about 0.84 if plants vary by 15% (CV), and about 0.79 if they vary by 20%.
- With 8 pairs at 20% variation it is about 0.87.
- So a healthy crop with typical plant-to-plant spread can pass. A noisy one may need the extension.

**Edge location (descriptive, not a decision):** the 3 h and 9 h channels show where harm begins. The results are reported as the earliest time with wilting of 3 or more, and with root damage above control + 10 points.

## Controls
- **Paired control channels:** these must themselves be healthy. Damaged root tips at day 7 must be no more than 15%, and growth must be within the normal range for that crop and stage [CL].
  - If a control channel fails, its pair is void and is re-run.
- **Decoy (known harm):** the blown-dry channel must be scored as harmed. That means a wilting score of 3 or more at 6 h, or root damage at least 10 points above the cell's controls.
  - If a scorer misses it, that cell's scoring is void. It is rescored from the photos and root samples by a second, independent scorer, and both scores are kept.

## Fail consequences (fixed now)
- **If any crop is HARMED:** its harm time, not the 5.6 h thermal hold, becomes the Mars deadline for that crop. This goes back to Christopher with three options:
  - keep the nutrient pumps on longer by changing the battery shedding order (the E-381 option 2 desk check);
  - accept the crop loss in a dual-source power loss and draw on the 2.0 t reserve (DR-36);
  - change how that crop's channel holds water.
- **If every crop TOLERATED A 6 H STOP:** the Mars deadline stays thermal (about 8.5 h from the power loss, E-380), and OI-519's crop part is closed only after a second independent campaign also passes.

## Maturity
- One campaign that passes supports "tolerated a 6 h stop in one test campaign".
- The design basis may say "tolerates" only after a second campaign with a different seed lot, planted at least one crop cycle later, gives the same verdict.
- Results are reported whichever way they land, including FAIL, NOT SHOWN and any void cells.

## Moon extension (optional, phase B)
- **Why separate:** the Moon module stays warm for 105 h or more, far beyond 6 h.
- **Design:** if Christopher wants Moon numbers, stops of 24, 48 and 96 h, n = 2 per crop and stage, with the air cooled along E-376's Moon curve. This part is descriptive only; no pass rule is set.
- **Already flagged:** wheat seminal root tips die within about 3 days of stagnant low oxygen (E-381, R4).

## Safety and cost notes
- **Electrical:** pump isolation uses lockout and tag. There is no crew hazard beyond normal bench work.
- **Size:** 312 channel runs plus any extensions. This test is a candidate to add to the Earth-twin test campaign (OI-467). Running it needs people and benches; nothing is spent by writing it.
