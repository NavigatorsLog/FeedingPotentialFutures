# TP-29 run plan v1: how the pump-stop test could actually be run (E-398, DR-131)

AI safety gate not yet passed; human review required (DR-25). This is a plan, not a test. Nothing is bought, booked or sent by it. [CL] marks Claude's choices.

## Plain-language summary
TP-29 is the frozen procedure for stopping each crop's nutrient pumps in the dark for 3, 6 and 9 hours and seeing whether the plants recover. Its pass rule does not change here. This plan works out what running it would take.
- **Size:** one full campaign is 312 channel runs, about 390 with a reserve for re-runs. The design may only say a crop "tolerates" a stop after a second, independent campaign.
- **Time:** all three crop ages come from one planting, so a crop takes one growing cycle plus about a month. How long the whole campaign takes depends on how many channels you can run at once:

  | Channels at once | Crops at once | One campaign | Two campaigns |
  |---|---|---|---|
  | 78 | 2 | about 16.6 months | about 33 months |
  | 156 | 4 | about 9.0 months | about 18 months |
  | 312 | all 8 | about 5.3 months | about 10.5 months |

- **People:** the blinding needs at least three: one person who stops the pumps and tends the plants, and two scorers who don't know which channels were stopped. You cannot run it alone and keep it blind.
- **Overnight work:** each campaign has 24 overnight stop sessions of about 12 hours.
- **Where:** there is no Earth twin yet, and its site is not chosen (OI-358). The realistic choices are a stand-alone bench room before the twin, or a partner's controlled-environment lab. A lab means contacting people, which is on hold (DR-108).
- **Start small:** a lettuce-only shakedown (39 channels, about 8 weeks) tests the whole routine cheaply before committing to the rest.

## What does not change
- **TP-29 itself** (sha256 in FROZEN_TP29.txt, E-382) stays as written: treatments, scoring, decoy, pass rule and maturity rule.
- **Proposed amendments:** where TP-29 is silent or a run needs an interpretation, this plan lists amendments A1 to A4 below. None is in force until Christopher approves it, and any approved amendment is frozen before the first planting.

## Calendar (computed in plan_E398.py from inputs_E398.json, hashed in FROZEN_E398.txt)
- **Crop cycles (E-287, P10):**
  - lettuce 28 days;
  - sweet potato, dry bean, pepper and kale 85 days each;
  - wheat 90 days;
  - peanut 104 days;
  - white potato 132 days.
- **Slot per crop:** 21 days of seedlings + the cycle + 7 days turnaround [CL]. That gives lettuce 56 days, the 85-day crops 113, wheat 118, peanut 132 and white potato 160.
- **Waves:** the longest crops go first, filling the bench.
  - **78 channels:** potato and peanut, then wheat and sweet potato, then bean and pepper, then kale and lettuce. 504 days.
  - **156 channels:** potato, peanut, wheat and sweet potato, then bean, pepper, kale and lettuce. 273 days.
  - **312 channels:** all eight at once. 160 days.
- **Second campaign:** the maturity rule needs a different seed lot, planted at least one crop cycle later. That roughly doubles the time unless the two campaigns overlap on a bigger bench.

## Where it could run (a choice for Christopher)
| Option | What it means | For | Against |
|---|---|---|---|
| A. Wait for the Earth twin | Run on the twin's benches, as TP-29 assumes | Exactly the planned setting | No site (OI-358) and no date; the test can't start |
| B. A stand-alone bench room first | An indoor room with night temperature control, power, water and benches; channels, slope, solution recipe and flow copied from D-300 | TP-29 already uses ordinary air on benches, so a matching room satisfies it; can start soon | Costs money (equipment, space, lights); needs at least two more people for blinding |
| C. A partner controlled-environment lab | A university or research greenhouse runs it with its own staff | Trained growers and independent scorers; their equipment | Needs outreach, which is on hold (DR-108); their schedule; data ownership to agree |

**Recommendation [CL]:** B, starting with the lettuce shakedown. It is the only option that can start without the twin or outreach, and the shakedown limits the first spend to one crop.

## People (minimum three; TP-29's blinding rule)
| Role | Does | Must not |
|---|---|---|
| Operator and grower | Daily care; the random draw; pump stops and restarts under lockout; environment logs; drain photos | Score anything |
| Scorer A | Wilting scores at the set times; root tips at day 7; growth harvests | Know which channels were stopped, which is the decoy, or the draw |
| Scorer B | Rescores from photos and root samples when Scorer A misses a decoy; second scorer on the shared subset (A3) | Same as Scorer A, and not see Scorer A's scores first |

Each campaign has 24 overnight sessions of about 12 hours each: 288 operator hours, plus scorer time at each scoring point.

## Equipment (quantities, not prices)
Per channel [CL, see A1]: one channel built to D-300; one tank; one pump with a lockable switch; coded tag.

Per bench or room:
- LED lighting matched to each crop's recipe. Wheat's light dose is very high (115 mol/m2/d), which sets the biggest lighting load.
- Air temperature and humidity loggers (10-minute logging).
- Solution temperature and dissolved oxygen probes (see A2).
- A camera on a fixed mount for each scoring time.
- Night temperature control.

Shared:
- drying oven and balance (0.01 g) for dry mass;
- root sampling kit;
- lockout and tag kit;
- a seed-lot record;
- the random-draw record.

**Cost:** not estimated. Nothing has been priced or quoted, under the zero-cash mandate. A priced bill of materials needs vendor quotes and Christopher's approval to ask.

## Proposed amendments to TP-29 (not in force until approved)
- **A1. One tank and pump per channel.**
  - TP-29 makes the channel the independent unit. Shared solution would link the channels, for example through disease or oxygen in the solution.
  - Cost of the rule: one pump and tank per channel.
- **A2. Dissolved oxygen logging.**
  - TP-29 says "in the tank". With a tank per channel, log every stopped channel's tank and its paired control's tank in each cell: 8 probes per cell.
  - Or, cheaper, one stopped and one control tank per cell [CL]. The choice must be fixed before planting.
- **A3. Scorer agreement.**
  - Scorer B also scores a fixed, randomly drawn quarter of the plants at the 6-hour and restart scoring times.
  - Agreement is reported, with no pass mark. It shows whether the 0 to 4 wilting scale is used the same way by two people.
- **A4. What the shakedown counts as.**
  - The lettuce shakedown counts as lettuce's first campaign only if no change to the procedure follows it.
  - If anything changes, it is a shakedown only, reported in full, and lettuce runs again.

## Decision points
| Gate | Decision | Who |
|---|---|---|
| G0 | Where (A, B or C); how many channels at once; which amendments to approve | Christopher |
| G1 | After the lettuce shakedown: procedure unchanged, or amended; go or no-go on the full campaign | Christopher, on the shakedown report |
| G2 | Campaign 1 verdicts for each crop and age (PASS, FAIL, NOT SHOWN, void), reported whichever way they land | Reported; any HARMED crop triggers TP-29's fail options |
| G3 | Campaign 2 (independent seed lot) before the design may say "tolerates" | Christopher |

## Known risks to the plan
- Potato, sweet potato and peanut are not usually grown in channel trays. TP-29 uses D-300's trays as designed, so a poor-growth control could void pairs. TP-29 voids a pair if its control fails.
- Overnight sessions for three people, 24 times per campaign, are the hardest part to staff.
- A NOT SHOWN result adds 4 pairs and a replanting. The 25% channel reserve covers about one extension per crop [CL].
