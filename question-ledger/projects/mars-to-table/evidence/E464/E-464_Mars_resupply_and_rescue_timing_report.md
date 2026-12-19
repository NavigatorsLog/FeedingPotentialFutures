# E-464: Mars resupply and rescue timing, and a Mars food margin option (OI-306, OI-559)

Date 2026-12-19. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Both reserve options are reported (DR-176), with and without the collapse reserve (DR-166). These are draft assumptions for Christopher to accept or change; nothing here is decided yet.

## Plain-language summary

- **No help from Earth can reach a Mars crew during its stay.**
  - Ships can leave Earth only in a window a few weeks wide, once every 26 months.
  - The next ship lands after the crew's planned departure, whatever the trip length from 180 to 275 days.
  - Everything a crew needs for its stay has to be on Mars when it lands.
- **A crew that misses its ride home waits for the next ship:**
  - 266 days with a 275-day trip (the record's 275 was 9 days on the safe side);
  - 201 days with a 210-day trip, 171 days with a 180-day trip;
  - about 950 to 1,050 days if that ship is missed too.
- **Extra cargo has to be called early.** With a 275-day trip, the next window is on stay day 505. A kit kept ready must be called by about stay day 445; cargo built from scratch by about stay day 140.
- **A per-flight food margin is the same food as a bigger reserve, carried a different way.** To cover the 266-day wait with wheat lost at full power, M4 needs 1.7 t more: that makes it about the same mass as M2. M2 needs at most 0.2 t, and M2 with the collapse reserve needs nothing.
- **With a reactor out, no margin is light:** 1.1 to 3.9 t, depending on the reserve.

## What was frozen

- prereg_E464.md, inputs_E464.json (DR-136: PASS), run_E464.py (FROZEN_E464.txt), all fixed before the run. No amendments.
- Part A is window arithmetic. Part B reruns E-462's frozen model, unchanged, and finds the smallest extra food that makes each reserve last to the next ship.

## Controls

| Check | Result |
|---|---|
| C1: with no margin, Part B gives E-462's days (127 for M4, 291 for M2 with collapse, wheat lost, full power) | Pass |
| C2: with no crop loss, full power gives E-457's 162 and 203 days | Pass |
| D1 (decoy): a target of 0 days needs no margin | Pass |

## Part A: when help can land (Earth window = day 0; Mars departure fixed at day 789 [CL])

| One-way trip | Stay | Next Earth window (stay day) | Next ship lands (stay day) | Days after planned departure | If that ship is missed too | Help before departure? | Call extra cargo by (stay day): kit ready / built new |
|---|---|---|---|---|---|---|---|
| 180 d | 609 d | 600 | 780 | 171 | 951 | No | 540 / 235 |
| 210 d | 579 d | 570 | 780 | 201 | 981 | No | 510 / 205 |
| 275 d (record) | 514 d | 505 | 780 | **266** | 1,046 | No | 445 / 140 |

The record used 275 days for the wait (E-457, E-462) and 1,055 days if that ship is missed. The window arithmetic gives 266 and 1,046. The record's values are 9 days on the safe side; I suggest keeping 275 as the planning value [CL].

## Part B: extra food (margin) needed to reach the next ship

Tonnes of margin to reach 266 days (275 in brackets). Ranges run across the two robot light tiers; the wheat case takes the worst loss day.

| Case | M4 2.0 t | M4 2.5 t | M2 3.5 to 3.7 t | M2 4.0 to 4.2 t |
|---|---|---|---|---|
| Full power, no crop loss | 1.28 (1.39) | 0.78 (0.89) | 0 (0) | 0 (0) |
| Full power, wheat lost | 1.71 (1.82) | 1.21 (1.32) | 0 to 0.20 (0.09 to 0.31) | 0 (0) |
| One unit out, no crop loss | 3.14 to 3.51 (3.27 to 3.64) | 2.64 to 3.01 | 1.63 to 1.78 | 1.13 to 1.28 (1.26 to 1.41) |
| One unit out, wheat lost | 3.49 to 3.85 (3.63 to 3.99) | 2.99 to 3.35 | 1.98 to 2.12 | 1.48 to 1.62 (1.62 to 1.76) |

- **The Moon's 30-day margin (369 kg, DR-91)** closes only the small gaps: M2 with wheat lost at full power (0.09 to 0.31 t at 275 days), and the shorter waits of faster trips (for example 42 kg for M4 with collapse at 171 days).
- **For a 180 or 210-day trip** (171 or 201-day wait), the needs are smaller; the full table is in results_E464.json. These runs keep the 514-day stay model, so they are a sensitivity only.

## Predictions

- P1 (no Earth help before departure for any trip from 180 to 275 days): right.
- P2 (M4 needs 1.6 to 1.8 t at full power with wheat lost, to reach 266 days): right (1.71 t).
- P3 (with one unit out and wheat lost, even M2 with collapse needs more than 1.0 t): right (1.48 to 1.62 t).

## Draft assumptions for decision

| # | Assumption | Basis |
|---|---|---|
| T1 | No help from Earth reaches a crew during its stay; the stay's needs are all on Mars at landing | Part A; SRC-334 to SRC-337 |
| T2 | The next ship lands about 266 days after planned departure; plan with 275 | Part A; E-457 |
| T3 | If that ship is also missed, the wait is about 1,046 days (plan with 1,055); no reserve option covers this | Part A; E-457 |
| T4 | No off-window or fast-propulsion rescue is assumed [CL] | SRC-338 (proposals only) |
| T5 | Extra cargo rides the next window only if called in time: by stay day about 445 with a kit kept ready, about 140 if built new [CL lead times] | Part A |

**Margin options (adopter's choice, paired with the reserve as in DR-176):**
- **G0, no margin:** rely on the reserve. Only M2 with the collapse reserve covers the full-power wait with wheat lost.
- **G1, 30 days like the Moon (369 kg per flight):** closes M2's small gap; leaves M4 0.9 to 1.5 t short.
- **G2, sized to the full-power wait with wheat lost:** M4 +1.8 t, M4 with collapse +1.3 t, M2 +0.3 t, M2 with collapse 0.
- **G3, sized for one unit out as well:** 1.1 to 4.0 t per flight; moderate to heavy in every case.

[CL] I'd suggest accepting T1 to T5, G2, and the ready kit. G2 makes M4 and M2 about equal in total food, so the M4 or M2 choice then turns on where the food sits: M2 holds it as a standing stock; M4 with G2 brings it on each ship.

## Limits

- Part A treats every window as exactly 780 days apart and the Mars departure as fixed. Real windows vary by weeks to months from one opportunity to the next.
- The 60 and 365-day cargo lead times are my assumptions; no source is in the record.
- The 171 and 201-day margins reuse the 514-day stay model; a longer stay would change the crop timing.
- One unit out is assumed all stay; two out leaves nothing after departure (E-457).
- Maturity 1: one desk look, no independent check yet.

## Sources

SRC-334 (National Academies 2021, conjunction-class trips 180 to 210 days, stays 500 days or more, 26-month cycle); SRC-335 (NASA DRA 5.0 summary, NTRS 20090012109: material pre-deployed ahead of the crew); SRC-336 (NASA NTRS 20140012705: a missed window means waiting 26 months); SRC-337 (Sterngucker: windows every 779 days, a few weeks wide; secondary source); SRC-338 (Universe Today: 45 to 90-day nuclear-propulsion transits as proposals; secondary source).
