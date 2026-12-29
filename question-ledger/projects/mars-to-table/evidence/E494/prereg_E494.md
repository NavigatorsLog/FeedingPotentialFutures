# E-494 preregistration: cold soil, and a shiny shell for the Moon (follows E-493)

AI safety gate not yet passed; human review required (DR-25). Decisions by Claude under DR-192, marked [CL]. Written 2026-12-29 02:15 PT by the clock, before the run.

## Why
Two gaps in E-491 to E-493.
1. They start with soil that has already warmed next to a 20 degC room. New soil is cold, and dry soil warms slowly: 0.5 m takes about two months on Mars and most of a year on the Moon by the usual depth-squared rule (worked out by hand before writing this). Until then the soil gives less.
2. On the Moon, the blanket over the bags passed the hold and failed the slip test, because a slipped bag leaves bare metal facing the sky. A shiny film on the shell would cut that loss. It weighs almost nothing.

## Options carried from E-493
Mars: 50 mm inside (today); 10 mm inside with 30 mm over the bags (E-493's pick). Moon: blanket under the bags (today); over them; over them with a shiny film on the shell.

## Method
E-493's model and its pessimistic corner. Bags go on at the cold sink's temperature (-100 or -170 degC, pessimistic: real soil averages warmer). The room is then held at 20 degC for 14, 30, 90, 180 or 365 days, and the power is cut.
Film: emittance 0.5 with soil dust left on it [CL], against 0.9 for bare metal.

## Rules, fixed now
- **T4 young soil.** At 90 days after heat-on the room must pass the same hold as before: 11.51 h on Mars, 100 h on the Moon. 90 days [CL]: E-484's slow case finishes the build on day 552 and planting must start by day 648, 96 days later. In its middle case the gap is 379 days.
- **T3 with the film (Moon):** 10% slip holds 6.12 h.
- An option is adopted only if it passes T1, T2 and T3 (E-493) and T4. If none passes on a world, today's plan stays there and the gap is an open item.
- **Reported, not scored:** extra heat the cold soil draws in the first 30 days, in kW a room.

## Controls
- Soil left for 20 years gives E-493's holds within 1%.
- Decoy: "over the bags" on the Moon at 14 days must hold for less time than at 365 days.

## Predictions [CL]
Today's Mars plan passes T4. The 10 and 30 mix fails T4 at 90 days. On the Moon nothing passes T4 at 90 days. The film passes T3.

## Reported whichever way it lands.
