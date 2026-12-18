# BT-1: timing annex for the planned bench runs (camera review and automation upkeep)

AI safety gate not yet passed; human review required (DR-25). Written under DR-152 for OI-543 (E-421). Frozen before any bench run; hash in FROZEN_E422.txt. Applies to TP-29, TP-31, TP-32 (module D), and TP-30's supply grow area, whichever run first. It adds logging only; it changes none of their treatments, rules or verdicts. [CL] marks Claude's choices.

## Plain-language summary
- E-421 found that plant care can fit the budget if one of two things I guessed turns out true:
  - **the daily camera check grows with the number of rooms, not with their size;**
  - **automated equipment needs less upkeep than the 25% extra I assumed.**

  Either one closes the last 1.2 hours a week.
- The benches we already plan come in different sizes:
  - TP-31: 24 channels;
  - TP-29: 39 to 312 channels;
  - TP-30: 62 supply trays.

  Timing the same daily camera check on each shows how review time grows with area. Logging every minute spent keeping the bench equipment running gives a real upkeep figure.
- The measured values go straight back into E-421's model, by a rule fixed now. Then we see whether the gap closes on evidence rather than on my guesses.
- No new procedure steps for the plants. The only parts needed are fixed cameras on benches that do not already have them (TP-31: 2), and a tablet log.

## Part R: the daily camera review
- **What is timed:**
  - every scheduled camera review session, from opening the image set to signing it off;
  - who reviewed;
  - the bench's lit area shown, and the number of channels or trays;
  - the number of flags raised;
  - for each flag, whether a real problem was found.
- **How:** one review session a day per bench, by a person who does not tend that bench that day. The reviewer sees the day's fixed-camera images only, without walking the bench.
- **Planted anomalies (the check that the review is real):**
  - on a random 1 day in 5, the test director plants a visible anomaly in that day's images [CL]: a tray tagged as leaking, a plant with a marker card for wilting, or a light shown off;
  - the reviewer must flag it;
  - the catch rate is reported for each reviewer;
  - sessions from a reviewer who catches fewer than 80% of planted anomalies [CL] are reported separately and left out of the fit, because a fast review that misses problems is not the review the design needs.
- **Analysis (fixed now):**
  - fit log(minutes per session) = a + b x log(lit area reviewed, m2) over all included sessions, with a 90% interval for b by bootstrap over days (10,000 draws) [CL];
  - predict the P10 base review: 4 rooms, each with 88.8 m2 lit (355.3 / 4), one session per room per day, times 7;
  - take the upper 90% prediction.

  A b near 0 means review grows with the number of rooms; near 0.5, with my geometric-mean assumption; near 1, with area.

## Part U: upkeep of the automated equipment
- **What is logged:** every minute anyone spends keeping the bench's automated items working, by item type and cause:
  - pumps;
  - tanks and dosing;
  - sensors and loggers;
  - lights;
  - cameras;
  - the salt dissolver or straw cutter if the bench has them.

  Routine plant care is not logged here; it is already in each test's own log.
- **Analysis (fixed now):**
  - the measured upkeep per m2 per week is compared with what EDEN ISS spent on the same categories of maintenance per m2 per week (SRC-206 Table 3: illumination, atmosphere, nutrient delivery, water). That ratio is the measured upkeep factor, with a 90% interval by bootstrap over weeks;
  - cleaning and the daily check are excluded, because they are measured elsewhere.

## Decision rule (fixed now)
E-421's test path is recomputed with:
- the measured review (upper 90% prediction) in place of the camera-review term (with no extra upkeep factor on it, because it is already a measured time);
- the measured upkeep factor (upper 90% bound) in place of 1.25 on the maintenance lines.

| Verdict | Rule |
|---|---|
| **GAP CLOSES ON MEASUREMENT** | The recomputed total is 47.4 h a week or less |
| **GAP NARROWS** | It falls but stays above 47.4 h; the remaining gap is reported |
| **GAP WIDENS** | The measured values make it worse than 48.6 h; reported as such |
| **NOT SHOWN** | Fewer than 60 included review sessions, or fewer than 3 different bench sizes, or fewer than 8 weeks of upkeep logs |

- Reported whichever way it lands, together with the robot-cell watching break-even (TP-30), which still applies.
- **Maturity:** bench sizes (at most about 100 m2) are far smaller than the base (355 m2), so the review prediction is an extrapolation and is labelled as one. Maturity 2 at most; "measured" may be used in the design only after a second campaign gives the same verdict.

## What it does not cover
- Automatic image flagging software: the bench measures people reviewing images. If flagging software is added later, it is timed again.
- The base's own equipment mix. The bench has fewer kinds of automated items than a growth room.

## Equipment (quantities only)
| Item | Quantity | Note |
|---|---|---|
| Fixed cameras for benches without them | 2 (TP-31) | TP-29 and TP-30 already list cameras |
| Tablet log | 1 shared | The same event form as TP-30, with a review and an upkeep page |
| Planted-anomaly kit (marker cards, tags) | 1 | |
