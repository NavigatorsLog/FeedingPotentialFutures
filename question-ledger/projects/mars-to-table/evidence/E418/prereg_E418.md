# E-418 preregistration: OI-548 re-run with an automatic tank changeover (B, adopted) and with 75 mm as well (C, compared)

AI safety gate not yet passed; human review required (DR-25). Decision DR-148. Frozen before the run; hash in FROZEN_E418.txt. [CL] marks Claude's choices.

## What changes under B
Each heater gets an automatic changeover for methane and for oxygen, of the kind used on hospital medical-gas manifolds:
- it switches from bank A to bank B when A runs low;
- it signals that the reserve is in use;
- a gauge or signal for each bank is read inside the room.

## Cases (E-417's, with H3 replaced)
- **H1, H2, H4 and H5:** unchanged from E-417; times taken from E-417's frozen inputs.
- **H3a, bank A empties:** the changeover switches to B and the heater keeps running, so it is not heater-out and is excluded by design.
- **H3b, the changeover itself fails closed:** counted, as an outside part swap (E-417's fix_part times).
- **H3c, both banks empty:**
  - Excluded by an operating rule: the empty bank is refilled as soon as "reserve in use" shows, and the gauges are read once a day.
  - Reported as a sensitivity with H3c counted at E-417's tank-swap time.
- **H6:** excluded as in E-417.
- **D1 decoy:** E-417's decoy, plus a new one: "bank A empties under B". It must be excluded by the case filter.

## Rule (OI-548, unchanged)
- T = the longest central repair across the counted cases.
- 75 mm if T + 2 h > 6.74 h; 100 mm if T + 2 h > 10.12 h as well; otherwise keep 50 mm.

Run twice:
- **B:** 50 mm hold (6.74 h).
- **C:** 75 mm hold (10.12 h).

Reported for each: the margin (hold minus T minus 2 h), on central and on high estimates.

## Control
- **C1:** with B switched off (H3 restored as in E-417), the run must reproduce E-417's T = 5.12 h and its 75 mm verdict.

## Other effects of C, reported (worked out now, before looking at the margins)
1. **Mass per base:** net added mass from E-401's results.
2. **Shell heat loss per room at the -100 degC Mars night sink, room at 20 degC [CL]:**
   - k = 0.01 W/m K and A = 459.2 m2 (E-401);
   - at 50 mm and at 75 mm;
   - the difference, per room and per base.

   In normal lit operation, that difference is heat the coolant loops must reject instead of losing it through the shell. In dark periods, it is heating the room no longer needs. Both directions are reported. Neither is scored.
3. **Heater endurance on the same tanks:** if heat loss scales with 1 / thickness [CL, conduction only], the 100-hour gas supply lasts 100 x 75 / 50 h at 75 mm.
4. **New parts under B:**
   - changeover units: rooms x 2 gases;
   - inside indicators: one per changeover unit.

## Report
Whichever way it lands. Maturity 1.
