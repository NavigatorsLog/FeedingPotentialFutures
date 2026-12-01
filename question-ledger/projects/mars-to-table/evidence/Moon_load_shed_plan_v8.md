# Moon load-shed plan v8 (DR-31, DR-51, DR-54, E-156, E-157, E-162, E-173, E-177, DR-67, E-199, DR-78, E-200)
Date 2026-11-29 (v8, about 10:50 PT). Replaces v7 (E-177), kept unchanged in E177/. AI safety gate not passed; human review required (DR-25).

## Plain-language summary
- **What changed.** With one reactor out, the harvest robots now stay on (DR-78) instead of pausing for hand harvest.
- **The cost.** Crop light drops from 90.0% to about 86.5 to 88.8% on the Moon (86.4 to 88.7% on Mars), with every conversion loss counted (E-200).
- **The gain.** About 8.4 crew hours a day of hand harvest are avoided (E-199).
- **Food still holds.** With one reactor out, the 2.0 t reserve lasts at least 1,038 days.
- **Two or more reactors out:** the robots pause as before, and the tiers below are unchanged.

## Crop light with one reactor out (E-200; DR-78)
| Case | Moon | Mars |
|---|---|---|
| v7, robots paused (control, reproduced exactly) | 90.0% | 89.8% |
| Robots on, average load 2.6 kW | 88.8% | 88.7% |
| Robots on, average load 7.7 kW | 86.5% | 86.4% |
| Robots on, 10 kW peak (lights dim briefly) | 85.5% | 85.4% |
| 2.0 t reserve lasts, robots on, worst average | about 1,048 days | about 1,038 days |

## Sequence change at one unit out
- **Step 1 (automatic, within one second).** ~~opens the harvest cells' feed, so the cells go to S8 hand mode (D-413)~~ The harvest cells stay on their feed. The LED drivers are set to the robots-on tier level above.
- **Two or more units out:** the cells go to S8 hand mode as in v7.

---

~~# Moon load-shed plan v7 (DR-31, DR-51, DR-54, E-156, E-157, E-162, E-173, E-177, DR-67)~~

Date 2026-11-28 (v7, about 14:05 PT). Replaces v6 (E-173), kept unchanged in E173/. AI safety gate not passed; human review required (DR-25).

v7 changes two things (E-177, DR-67):
- The commons loads that had never been rated are now counted, about 2.3 kW: room fan FN-C1-02, controller CTL-C1, commons lighting, grain mill ML-C1 and its dust fan FN-C1-03.
- Christopher chose (DR-67) to shed the mill and its dust fan with the crop lights when a reactor is out. Milling waits for power, using flour in stores. The room fan, controller and commons lights stay on.

## Crop light and reserve now (E-173 and E-177 loads counted; DR-67)
| Units running | 4 / 3 / 2 / 1 / 0 |
|---|---|
| Crop light, Moon (%) | 100.0 / 90.0 / 52.6 / 15.2 / 0.0 |
| Crop light, Mars (%) | 100.0 / 89.8 / 52.4 / 15.1 / 0.0 |
| 2.0 t reserve lasts, Moon (days) | none / 1406 / 298 / 166 / 141 |
| 2.0 t reserve lasts, Mars (days) | none / 1388 / 297 / 166 / 141 |

One reactor out now gives about 90.0% crop light on the Moon (89.8% on Mars). DR-62 accepted about 91%. The drop of about 1 point is the counted commons and spine loads; Christopher accepted it in DR-67 by choosing this option. With one reactor left the reserve lasts about 166 days; the extra food flight (DR-52) already covers that case.

The light and reserve columns in the v6 tier table below are superseded by this table. The rest of the v6 table (net power and food system load) is unchanged, apart from the added commons loads.

~~# Moon load-shed plan v6 (DR-31, DR-51, DR-54, E-156, E-157, E-162, E-173)~~

Date 2026-11-28 (v6, about 13:20 PT). Replaces v5 (E-162), kept unchanged in E162/. v6 adds one note only: E-173 counted the new always-on spine fan coils (E-168), the Moon standby use of the emergency-loop spine coils (E-169) and the emergency pumps at standby flow, about 0.82 kW on the Moon and 0.58 kW on Mars. One-out crop light moves from 91.1% to 90.7% on the Moon (0.36 points) and to 90.6% on Mars (0.26 points), below the 0.5-point flag, so the tier table below is left as v5 stated it. With one reactor left the reserve lasts about 168 days instead of 169; DR-52 already calls up the extra food flight in that case. These loads are added to the never-shed list below.

~~# Moon load-shed plan v5 (DR-31, DR-51, DR-54, E-156, E-157, E-162)~~

Date 2026-11-27 (v5, about 19:15 PT). Replaces v4 (E-157), kept unchanged in E157/. v5 adds only the battery bay heaters to the never-shed list (E-162); on the Moon they change crop light by 0.02 points, so the tier table stands. ~~v4 replaces v3 (E-146), kept unchanged in E146/.~~ v4 changes only the tier numbers: E-156 counted the panel converters and cables inside the base (96.7% efficient), which E-136 had left out; E-157 reran the tiers and reserve days. Every other line is v3 unchanged.
Basis: E-156, E-157, DR-62, DR-31, DR-36 (about 2.0 t reserve), DR-51 (ac power chain, decided 2026-11-27), E-136 (every conversion loss counted), E-134 (harvest load), D-200, D-201, D-204, C-253, DR-18.
AI safety gate not passed; human review required (DR-25). Choices marked [CL] are Claude's proposals.

## Plain-language summary
- **Four reactors running:** full power.
- **One reactor out:** the harvest robots pause and the crew harvest by hand. The crop lights dim to ~~about 95%~~ about 91% (E-156). Christopher accepted ~~about 95% on 2026-11-27 (DR-51)~~ about 91% on 2026-11-27 (DR-62).
  - ~~Losing one changes nothing~~ (v1). That held only because v1 left out the transformer and converter losses.
- **Two or three out:** the lights dim further in set steps.
- **Never shed:** the survival loads.
- **New flag:** the 2.0 t food reserve now just covers one reactor left for the full 171-day wait for the next crew flight, with no margin. ~~I [CL] recommend calling up the extra food flight in that case too.~~ Decided (DR-52): the extra food flight is called up when one reactor or none is left.

## What is never shed
The survival loads in the food system, about 47.5 kW (E-091; C-253 gives 32 to 43 kW for the module part):
- commons;
- fans;
- coolant pumps;
- controller;
- the CO2 and O2 safety functions;
- the essential buses ESB-01 and ESB-02 (D-210);
- the battery bay heaters HTR-EB-01 and HTR-EB-02, about 18 W each on the Moon (E-160, E-162).
- the spine fan coils on TCS-HAB (E-168), about 0.55 kW of fans; on the Moon the TCS-EM spine coils as standby heat, about 0.24 kW (E-169); the TCS-EM pumps at standby flow (E-173).
- In an emergency loop start (TCS-HAB lost), the TCS-EM pumps run at full duty, about 1.8 kW (E-172, E-173).
- the commons room fan FN-C1-02, controller CTL-C1 and commons lighting, about 1.6 kW (E-177).

**Shed with the crop lights (DR-67):** the grain mill ML-C1 and its dust fan FN-C1-03, about 0.7 kW.

## Tiers (E-136, E-157; 95% bus margin [CL])

| Units running | Net to the base (kW) | Harvest robots | Crop light | Food system load (kW) | Daily shortfall (kg, Earth-food equivalent) | 2.0 t reserve lasts |
|---|---|---|---|---|---|---|
| 4 | 366.6 (~~388~~) | run | 100% | 272.7 plus 2.6 to 7.7 harvest | none | no shortfall |
| 3 | 274.9 (~~291~~) | paused, crew harvest by hand (S8) | 91.1% (~~100%~~, ~~94.9%~~) | 252.6 (~~261.2~~) | 1.27 (~~0.72~~) | about 1,580 days (~~2,770~~) |
| 2 | 183.3 (~~194~~) | paused | 53.7% (~~61%~~, ~~56.2%~~) | 168.4 (~~174.1~~) | 6.57 (~~6.21~~) | about 305 days (~~322~~) |
| 1 | 91.6 (~~97~~) | paused | 16.3% (~~20%~~, ~~17.6%~~) | 84.2 (~~87.1~~) | 11.86 (~~11.68~~) | **about 169 days (~~171~~), 2 days short of the 171.2-day gap; covered by the extra food flight (DR-52)** |
| 0 | 0 | off | none | power-free heaters only (DR-18) | 14.18 | about 141 days |

- Net power counts every stage at 91.6% of each unit's 100 kWe: step-up transformer, cable, step-down transformer, rectifier. Food system load is what reaches the loads after the panel converters and base cables (96.7%, E-156).
- Shortfalls count from day one, with no credit for crops already growing.
- ~~DR-36: one unit left about 176 days~~. That was from the E-093 rates, before the converter losses were counted.

## Sequence when a unit trips
1. **Automatic, within one second [CL].** The station controller CTL-PCS-01 (D-204) sees the drop and does three things:
   - opens the harvest cells' feed, so the cells go to S8 hand mode (D-413);
   - sets every LED driver to the tier light level;
   - leaves the survival loads, which are on the essential buses, untouched.

   The non-lighting loads follow on their own as the heat load falls.
2. **Automatic, within one minute [CL].** If the bus is still above 95% of net power, the normal sections on D-200 are shed in the D-200 order, lights first.
3. **Crew, within one hour [CL].**
   - Confirm the tier on the controller and log the time.
   - Start the reactor fault procedure with ground.
   - Pick the light policy below.
4. **Crew, daily while shed.** Check crop condition, the CO2 supply and the food reserve count.

## Light policy while shed [CL]
- **One out (~~95%~~ 91%):** dim evenly. The difference is small enough to show up only as slightly slower growth.
- **Two out (~~56%~~ 54%):** dim evenly, or stagger the light periods between rooms (E-060).
- **One left (~~18%~~ 16%):** if light has to be concentrated, rooms go dark in this order:
  1. lettuce and pepper;
  2. bean and peanut;
  3. the staples last.

  Whether crops survive weeks at this light is still unknown (HOLD 78).
- **None left:** the rooms go dark and hold temperature on the power-free heaters.

## Galley bursts (DR-54, E-146; new in v3)
- The galley may draw up to 13.5 kW (power-manager cap); its share in the tier sums stays 3.27 kW.
- During a cooking burst, PM-GAL-C1 sends the excess to CTL-PCS-01, which dims crop lights by that amount for those minutes [CL].
- Size of the effect: highest burst 13.1 kW (9.9 kW above the share); about 1.3 kWh a sol above the share; about 0.03% of a sol's crop light at the one-out tier, 0.13% with one reactor left.
- With four or three reactors the 9.9 kW excess fits inside the 5% bus margin (18.3 and 13.7 kW); with two or one left (9.2 and 4.6 kW) it does not, so the dimming is required.
- With no reactor running the galley has no power; v3 does not change the zero-reactor case. Mars uses the same four-unit ac chain and tiers (DR-50, DR-51), so the same rule applies there.

## Restore order
1. Survival loads confirmed.
2. Lights back in steps of at most 20% [CL], staples first.
3. Normal sections back.
4. Harvest cells back last, from S8 to S0.
5. Log the outage.

## Extra food flight (DECIDED 2026-11-27, DR-52: called up when one unit or none is left)
~~[CL recommendation, needs Christopher]~~
- **DR-36** calls up an extra food flight only if all four reactors fail.
- **With converter losses counted**, one reactor left uses up the 2.0 t reserve in ~~about 171 days, the same as~~ about 169 days, 2 days short of the 171.2-day crew-flight gap (E-157). The DR-52 flight covers this.
- **Recommendation:** call up the extra flight when one reactor or none is left. That restores the margin DR-32 had.
- **Alternatives:**
  - raise the reserve to about 2.1 t, which gives roughly 9 days of margin;
  - accept no margin.

## Open points
- **HOLD 78:** set points, timing and restore order are proposals, not yet reviewed or tested.
- **Unknown:** whether each crop survives weeks at about ~~18%~~ 16% light.
- **Ground tests to add to D-611:**
  - a staged trip test on the ground twin, with the harvest pause;
  - a crop low-light hold test.
