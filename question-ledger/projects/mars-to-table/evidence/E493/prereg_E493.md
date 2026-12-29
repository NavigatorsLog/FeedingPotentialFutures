# E-493 preregistration: insulation over the soil, on Mars and the Moon (OI-600, OI-589)

AI safety gate not yet passed; human review required (DR-25). Decisions by Claude under DR-192, marked [CL]. Written 2026-12-29 02:13 PT by the clock, before the run.

## Why
E-492 found that the Moon's foil blanket works better over the soil bags than under them: nothing presses on it, and the soil becomes a warm store. An exploratory look at Mars after that (explore_mars.json) said the same: 10 mm of aerogel over the bags held longer than 50 mm under them.

**Already seen, so not predictions:** that exploratory table (Mars, pessimistic, 10 mm over the bags 13.9 h, 50 mm under them 12.1 h) and E-492's Moon figure (blanket over the bags 104.6 h).

**What neither run asked:** if bags slide off, a room with its insulation only on the outside has bare metal facing the sky.

## Options
Mars: every mix of an inner layer against the shell (0, 5, 10, 20 or 50 mm) and an outer layer over the bags on the crown and sides (0, 10, 20 or 30 mm). Today's plan is 50 inner, 0 outer.
Moon: blanket under the bags (today's plan); over them; both.

## Tests, fixed now, all in the pessimistic corner of E-491
- **T1 hold.** Mars at least 11.51 h (E-417's high repair estimate plus 2 h). Moon at least 100 h.
- **T2 heat (Mars).** Steady heat to hold 10 degC no more than today's 50 mm with no soil, 10.1 kW a room.
- **T3 slip.** 10% more of the shell loses its bags and the layer on top of them. It keeps its inner layer, or is bare metal if there is none. The room must still hold 6.12 h (OI-548's rule), on both worlds [CL].
- **Choice:** among options that pass all their tests, the least insulation mass. Mars at 130 kg per m3; the outer layer's area is 13% larger. Ties go to the thicker inner layer.
- **Fair comparison:** today's plan goes through the same three tests.

## Fixed numbers
Bare metal loses 3.75 W/m2 K on Mars: radiation from a dusty shell (emittance 0.9) gives 2.75, wind about 1 [CL]. On the Moon, radiation only, 2.26 (0.9 emittance, 20 degC to -170 degC sky). Doorways and passages, 15% of the shell, keep 50 mm of aerogel (Mars) or the unpressed blanket (Moon) in every option. The inner aerogel is taken at full thickness under the bags' 2.2 kPa [CL].

## Controls
- E-491's 50 mm and 0 mm holds and E-492's three Moon holds are reproduced within 1%.
- **Decoy:** 0 inner, 30 outer looks best on T1 and T2 for its mass. T3 must reject it.

## Predictions [CL]
Mars picks 10 inner and 10 outer. Today's plan passes all three. Moon: only "both" passes everything.

## Not covered
Wind and dust on the outer layer, sun, meteoroids, how the outer layer is tied down, bag cloth, ice in warmed soil, and the order of work: the outer layer goes on after the soil, so the shell waits longer with only its inner layer.

## Reported whichever way it lands.
