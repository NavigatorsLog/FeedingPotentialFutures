# E-469: covering a Mars crew that misses its return (OI-562, DR-189)

Date 2026-12-28. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Worked from recorded results only: E-464, E-466, E-462, E-285, DR-183, DR-185. The crop-model chain behind E-453 and E-462 was lost with the workspace (DR-189), so nothing here is re-modelled.

## Plain-language summary

- **The next ship leaves Earth 9 days before the stranded crew was due to leave Mars.** The launch window opens on stay day 505, and the crew's planned departure is day 514. So if the crew misses its ride on departure day, the next ship is already on its way. Nothing can be added to it in time.
- **Only one option covers that worst case: a standing food module on every ship.** It holds the 10.9 to 11.5 t a stranded crew needs. If nobody gets stranded, the next crew simply eats it in place of the same weight of its own Earth food, and the following ship brings a fresh one. So it is a one-time stock that keeps rotating, not 11 t of extra cargo on every ship.
- **Calling for food when needed works only for problems known early,** by about stay day 445, when the ready kit must be called (DR-183).
- **Growing extra food helps, but only a little.** Even a 50% boost in farm output, which may not be possible on the farm's power, saves only 2.3 to 2.6 t.
- **Two mission-side gaps remain:**
  - **Seats home:** the stranded crew's next departure window is the same one the next crew leaves in, so 30 people need seats home at once.
  - **Air, water and room:** the base would hold 30 people for 514 days.

## What was frozen

- prereg_E469.md, inputs_E469.json (DR-136: PASS) and run_E469.py (FROZEN_E469.txt), fixed before the run. No amendments.
- **Instrument:** timeline and mass arithmetic on recorded numbers. Each missed return is treated by the day it becomes known.

## Controls

| Check | Result |
|---|---|
| C1: the stranded-crew food rebuilds to E-466's 10.89 to 11.49 t | Pass |
| C2: the next ship's window (day 505) opens before the planned departure (day 514) | Pass |
| D1 (decoy): calling for food after the next ship has launched counts as not covering | Pass |

## Results

**Timeline (stay days, 275-day trip):**

| Event | Stay day |
|---|---|
| Last day to call the ready kit (60-day lead) | 445 |
| Next ship's launch window opens | 505 |
| Planned departure (the missed return) | 514 |
| Next ship lands | 780 |
| Ship after that lands | 1,560 |
| Stranded crew's next departure window (with the next crew) | 1,294 (514 days after day 780) |

**Which options cover a missed return, by the day it becomes known:**

| Option | Known by day 445 | Known on day 500 | Found on departure day 514 | Mass |
|---|---|---|---|---|
| S1: standing food module on every ship, rotated | Yes | Yes | **Yes** | 10.9 to 11.5 t once, kept rotating |
| S2: food called when needed, with the ready kit | Yes | No | No | 10.9 to 11.5 t, only when called |
| S3: farm grows extra | No (helps a little) | No (helps a little) | No (helps a little) | saves 0.46 to 0.52 t (10%), 1.14 to 1.29 t (25%), 2.29 to 2.58 t (50%) |
| S4: make missed returns rarer (mission side) | No food | No food | No food | BOUNDARY |

- **The wait before the next ship lands** (266 days) is covered at full power only by M2 with the collapse reserve (E-462: 291 to 309 days). M4, and any reactor-out case, falls short. That stays with the reserve choice (DR-176).

## Predictions

- **P1 (only S1 covers a departure-day miss; S2 covers misses known by day 445): right.**
- **P2 (a 50% farm surge saves less than 3 t): right** (2.3 to 2.6 t).

## Choices this raises [CL]

1. **S1, a standing food module on every Mars ship.** It means about 11 t of extra stock on Mars at all times, rotated through the next crew's diet. It is the only option that covers a crew stranded at the last minute.
2. **S2 only:** accept that a last-minute miss is not covered, and plan food only for problems seen by day 445.
3. **Hand OI-562 to the mission side,** with S1 offered as the food system's part. Missed returns, seats home for 30, and air, water and room for 30 people are the mission's to decide.

## Limits

- The food mass assumes the farm feeds one crew, with BioSim's crop share (E-285). It does not count the extra air, water and waste load of 30 people.
- Rotating the module depends on stored food keeping for at least one stay plus one wait (about 2 to 4 years). Shelf life is not checked here.
- The farm surge figures are arithmetic only; whether the farm could grow more on its power is not shown.
- Maturity 1: one desk look.
