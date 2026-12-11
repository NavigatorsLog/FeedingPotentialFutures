# E-367: room water, condensate and nutrient stocks re-run on the bigger crop plan (HOLD 154): rule failed as frozen, hold stays open

AI safety gate not yet passed; human review required (DR-25). Claude's choices are marked [CL].

## Plain-language summary
- **The water design holds up on the bigger plan, but by the rule I wrote in advance, the hold does not close.** I re-ran the three water-sizing experiments, using each script unchanged and swapping in only the bigger plan's numbers:
  - E-185: condensate, make-up and the reserve tank;
  - E-186: nutrient stocks;
  - E-187: condensate treatment.
- **The design checks all come out as before:**
  - the drains are big enough on the Moon and Mars;
  - the 0.70 m³ reserve tank still covers about 7 days;
  - nutrient salt use rises 5.5%;
  - condensate rises 7.5%, to about 2,461 kg a day.
- **Two checks failed, and that was my mistake in writing the rule.** They are not design checks. They test that each model reproduces the earlier plan's published totals (2,337 kg of water a day, 6.88 kg of crop residue a day). On the bigger plan they cannot pass, so my rule should have left them out. I won't rewrite the rule now that I've seen the result. HOLD 154 stays open, and the water sheets keep their earlier-plan label.
- **A second reason to wait:** the reserve tank size depends on harvest figures that are still on the earlier plan. Raising the food-water figure by half steps the tank from 0.70 to 0.75 m³.
- **Your call (below):** accept the result as it stands, or wait for the harvest re-size and do one combined run with a corrected rule.

## What was frozen
- prereg_E367.md, frozen as 519e5e3f before any run.
- All five scripts unchanged; each hash matches its frozen record.
- **Controls:** each script on its original inputs reproduced its original results exactly (5 of 5).

## Inputs changed
- **E-185:** per-room transpiration, now from E-340.
- **E-186:** per-room crop areas, lit and floor areas and crop oxygen, from E-340. Menu energy 1,645.5 of 3,020 kcal, from E-213 option O1 under DR-87 [CL]; it is used only in a cross-check.
- **E-187:** this run's E-185 outputs, mapped exactly as E-187 took them before.
- **Unchanged, on the earlier plan:**
  - harvest events (E-141, HOLD 156);
  - water leaving in food (13 kg/d, C-253);
  - galley water (HOLD 157).

## Results

| | Earlier plan | Bigger plan |
|---|---|---|
| Crop water transpired | 2,337 kg/d | 2,512 kg/d |
| Condensate recovered (98%) | 2,290 kg/d | 2,461 kg/d |
| Room make-up water | 59.7 kg/d | 63.2 kg/d |
| Reserve tank | 0.70 m³ | 0.70 m³ (0.75 m³ with food water x1.5) |
| Reserve autonomy, 700 L | 7.5 d | 7.1 d |
| Condensate drain on the Moon (1-1/2 in) | passes | passes |
| Dry crop residue | 6.91 kg/d | 7.32 kg/d |
| Nutrient salt over 500 d | 0.76 to 1.51 t | 0.80 to 1.59 t |

**Rules:**
- **E-185:** K1 to K9 and the post hoc drain choice unchanged. C1 changed: the calibration control against C-253's 2,337, 2,290 and 60 kg/d.
- **E-186:** C2, K3, K4 and K6 pass; K1 and K5 failed as before (settled post hoc in E-186); C1 changed, the calibration control against C-253's 6.88 kg/d.
- **E-187:** all rules unchanged.
- **Food-water sensitivity (x1.5):** no rule changes, but the reserve tank steps from 0.70 to 0.75 m³.

**Predictions:**
1. Condensate +7.5%: held. Make-up rose +5.8%, not 7.5%, because the food water did not change. Half right.
2. Tank stays 0.70 m³: held.
3. Drain passes on the Moon: held.
4. Nutrients about +5.5%: held.
5. No rule changes: wrong.

## Decision for Christopher
1. **Accept now.** Treat the two C1 checks as calibration controls (the control runs show each model reproduces C-253 exactly on its own inputs) and resolve HOLD 154 with Rev EU. This is faster, but the rule is relaxed after seeing the result, and the reserve tank may move again when the harvest is re-sized.
2. **Wait for the harvest re-size (HOLD 156).** Then do one combined water and harvest run, under a rule written in advance that checks calibration controls on the earlier inputs only. This is cleaner, and it settles the tank size once. D-300 to D-302 stay labelled earlier plan until then.

My recommendation is option 2.

## Correction (E-371)
~~E-185: K1 to K9 and the post hoc drain choice unchanged.~~ This was not quite right. In this run, E-185's option B (not the design) changed one per-room check from fail to pass: K2 for G3, whether the make-up branch delivers its design flow. My comparison here checked only the top-level rules. E-371 caught it.
