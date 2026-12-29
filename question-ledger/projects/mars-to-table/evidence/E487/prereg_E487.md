# E-487 preregistration: services the commons needs that no sheet carries (drawing batch 3, OI-569)

AI safety gate not yet passed; human review required (DR-25). Decisions by Claude under DR-192, marked [CL].

Date: 2026-12-28, 23:50 PT. Written before the run.

## Why
Checking the drawing review's findings F7 and F21 against the sheets, I found both are right, and that each hides a number nobody had worked out:

- **CO2 (F7).** The commons uses CO2 to blanket the digester and to fill the mill box. No sheet sends it there, D-100 says "none", and the 300 kg store (IR-08) was sized on what the crops take up.
- **Recovered nutrient (F21).** Line NS-C1-01 ends in space. Tracing it showed that the crop residue takes water out of the growth rooms. NASA's BVAD (Rev 2, Table 4-90) gives 90% water for the inedible part of every crop. D-300 and D-301 count only the 2% lost to air and the water in food. E-185 named this in its limits ("the 90% recovery case brackets it") and it never reached a sheet.

**Seen before writing this:** I did these sums in my head while checking: about 66 kg a day in the residue, the reserve down from 8.8 to about 4.3 days, and a stuck-open blanket at about 1 kg an hour. The rules below were not chosen to fit them; the 7 day target and the crew CO2 limit are older rules.

## Questions
1. How much water leaves the growth rooms in residue, what is the true make-up, and does the reserve tank still last 7 days (E-185's target)?
2. If not, what is the lightest fix that does not rest on HOLD 146 (nutrient return proven by test)?
3. How much CO2 must the store hold for the commons as well as the crops?
4. How large a flow can each commons CO2 line pass, stuck open, without taking the room past the crew limit, and does the mill still fill in a reasonable time?

## Fixed inputs
inputs_E487.json, each with its source. Residue 7.33 kg dry a day (E-485); 90% water (BVAD); recovery 98% and 90%; reserve 560 L usable; mill box 0.25 m3, 2.4 box volumes to fill, at most 4 millings a day (E-189); store basis 14 days (E-217); C1 air 300 m3/h, 670 at meals; habitat air 3,000 ppm; room sources from E-191; crew limit 3 mmHg one-hour mean.

## Decision rules
- **R1:** PASS if the reserve lasts at least 7 days at 98% recovery with residue water counted and no nutrient return.
- **R2 (only if R1 fails):** options are A a bigger tank, B rely on the return line, C borrow thermal-mass water, D pause harvest while on reserve. An option qualifies if it reaches 7 days, does not rest on a held test, and breaks no older rule. Lightest qualifying option wins; ties go to fewer parts. B is the decoy: it reaches 7 days on paper but rests on HOLD 146, so the rule must reject it.
- **R3:** the store requirement becomes: 14 days of crop uptake, plus 14 days of the mill at its busiest, plus one day of a stuck-open blanket. Rounded up to 10 kg. PASS if 300 kg covers it.
- **R4:** the largest flow for each line is the one that, all going into the room, holds the steady room CO2 at or below the crew limit in the worst normal hour outside meals. PASS if the mill box still fills in at most 30 minutes [CL] at that flow.
- **R5 (drawing):** F2, F7, F21, F25 and F29 are closed only if the new sheet shows the item in the right place, a script reads the position from the sheet's own record, and the old sheet fails the same script.

## Controls
- **C1:** the water sum with residue left out gives E-185's refitted make-up (63.7 kg/d) and D-301's 8.8 days.
- **C2:** the residue loop's own balance: water in the residue equals liquor, plus water dried off, plus water in the pressed cake's dry basis, within 3% of E-194's 73.2 kg/d feed.
- **C3:** E-191's room CO2 model gives its printed 5,826 ppm for an endless meal at 300 m3/h.
- **C4:** the thermal-mass option uses E-486's room water, not E-401's.

If a control fails, that part is reported and not used.

## Predictions [CL]
R1 fails (seen). R2 picks D, the harvest pause. R3 fails: the store needs about 360 kg. R4 passes for the blanket line and is close for the mill line.

## Reported whichever way it lands.
