# E-491 preregistration: is the soil cover an insulation, and does Mars need all its aerogel? (OI-600)

AI safety gate not yet passed; human review required (DR-25). Decisions by Claude under DR-192, marked [CL]. Date: 2026-12-29, about 03:20 PT, before the run.

## Why
E-489 found that the 50 mm of aerogel on Mars weighs 11.5 to 20.0 t and was in no total. While looking for something lighter I noticed that our freeze sums (E-068, E-400, E-401, E-486) put every room in the open, facing a -100 degC (Mars) or -170 degC (Moon) night sky. But the plan covers every shell with 0.5 m of soil in bags (D-801), laid before the heat goes on. Dry soil in thin air is a good insulator. Nobody has counted it.

**Worked out in my head before writing this, so not a prediction:** InSight measured 0.039 W/m K in Mars soil. At 0.5 m that resists heat about 2.5 times as well as 50 mm of our aerogel. So I expect a large effect.

## Questions
1. How long does an unpowered room stay above 5 degC with the soil counted?
2. On Mars, how thin can the aerogel be?
3. On the Moon, soil bags may squash the foil blanket flat. Does the room still hold 100 h if the blanket then does nothing?

## Model
One room with E-486's water and air as one lump, 20 degC to 5 degC. Heat passes through the insulation, then 0.5 m of soil that stores heat, to an outside face held at E-068's cold sink the whole time (pessimistic: real soil sees the daily mean). Soil layers grow in area outward, as around a cylinder of 3.85 m. Soil starts in balance with a 20 degC room. A share of the shell is bare of soil (doorways, passages, slipped bags); there the insulation stands alone.

| | Middle | Pessimistic |
|---|---|---|
| Mars soil conductivity (W/m K) | 0.039 (InSight) | 0.085 (Phoenix) |
| Moon soil conductivity | 0.013 (Langseth 1976, top of range) | 0.030 (first Apollo reading, 1977 report, top of range) |
| Soil thickness (m) | 0.5 | 0.4 (gaps between bags) [CL] |
| Bare share of the shell | 5% [CL] | 15% [CL] |
| Room water | tank at 256 L | same |

At bare places the Mars aerogel stays 50 mm in every option [CL], because doorways can't have soil.

## Rules, fixed now. Every rule is judged in the pessimistic corner
- **R1:** with today's 50 mm and the soil, does Mars hold at least 11.51 h? That is E-417's high repair estimate, 9.51 h, plus 2 h. Without soil it fails that (7.0 h).
- **R2:** the thinnest of 0, 10, 20, 30, 40 and 50 mm that (a) holds at least 11.51 h and (b) needs no more steady heat than 50 mm with no soil. That is the proposal.
- **R3:** Moon, blanket flattened to nothing under the soil, E-486's 3x lab flux at bare places: at least 100 h?
- **R4, slip test:** at R2's thickness, 10% more of the shell loses its soil and is left with only the thin aerogel. It must still hold 6.12 h (OI-548's rule).
- **Reported, not scored:** the temperature of the soil touching the insulation while the room is lit. Above 0 degC, any ice in the soil would turn to vapour.

## Controls
- **C1:** with no soil the model gives E-486's formula for both sites within 1%.
- **C2:** steady heat flow equals the hand formula for layers around a cylinder within 0.5%.
- **C3:** half the soil step and half the time step move every hold by less than 1%.
- **Decoy:** damp Earth soil at 1.0 W/m K, offered as Mars soil, must fail R2 at 0 mm, and must give a shorter hold than real Mars soil.

## Predictions [CL]
R1 passes. R2 gives 20 mm. R3 passes. R4 passes. The touching soil is above 0 degC at R2's thickness.

## What this can't show
Whether bags stay put, what the load does to the aerogel, or the real soil at a site not yet chosen. No change is made to the design from this run alone if R4 fails.

## Reported whichever way it lands.
