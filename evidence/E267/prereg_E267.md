# E-267 preregistration: BioSim dehumidifier set to the design humidity (exp fix kept)

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04, before any run. Christopher: "Proceed".

## Basis
- **E-266:** with BioSim's exp bug fixed, the growth room saturates by day 2. BioSim's dehumidifier acts only above 52% vapour mole fraction, which air at 56.5 kPa cannot reach (about 4.9% at saturation), so it returned 0 L.
- **E-052 A3 (2026-11) already met this constant.** It set the dehumidifier to Fan.java's 0.0219 and still saw almost no transpiration (C-278). E-266's exp bug explains why: crops thought air saturated at 0.93 kPa, below the 1.2 kPa that 0.0219 holds.
- **E-263 to E-266 retraced OI-92 (crop water sink, open since E-052).** This record now links them.

## The one change
- **New trigger.** Dehumidifier.java OPTIMAL_MOISTURE_CONCENTRATION goes from 0.52 to 0.03487 (biosim_dh_setpoint.patch).
  - This is the growth-room day setpoint on drawing D-311 (E-188): 70% RH at 23 degC, which is 0.70 x 2.8146 kPa / 56.5 kPa.
  - Saturation is computed with BioSim's own (now fixed) formula.
- **The same constant applies to both rooms' dehumidifiers.** BioSim uses one shared constant. 70% is within NASA's 25 to 75% habitat range; it is reported, not tuned [CL].
- **Everything else as E-266.** That includes the exp fix, config v0.4.0 (99148a19) with the 16,996 L shelf allowance, and the record-only counters.
- **Not changed:** growth-room CO2 (next test, E-268).

## Pass rule: B0, full 513.75 days, as E-266
- **R1:** all 15 crew alive at the end.
- **R2:** grown food rises, then falls.
- **R3':** O2 16 to 23 kPa while any crew are alive.
- **R4:** potable water never reaches zero.
- **R5:** CO2 at most 1.0 kPa while any crew are alive.

## Mechanism test T1 (separate from the verdict)
Over days 0 to 120, both must hold:
- transpiration at least 440 L;
- the growth-room dehumidifier returns at least 50% of the transpired litres.

## Controls
- **C1:** exp fix without the setpoint change (E-266's build). A crew member must die before day 200.
- **D2 decoy:** both fixes, crop power off, days 0 to 120. Transpiration must be under 5% of B0's.

## Prediction, written down, not a rule [CL]
- T1 confirmed.
- The crew may still die before the end, because the potatoes hold about 12,700 L at extreme CO2 (E-266).

## Reported either way
- Growth-room and habitat humidity.
- Habitat total pressure.
- Potato standing water.
- Grown share of food.
- First death day and cause.
