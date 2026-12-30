# E-527: where the pipes run, how the water gets back, and rails a person can hold
Navigator's Log R&D, 2026-12-30. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Open items OI-617 and OI-618, from Christopher's screenshots of 2026-12-29.

**Why.** Our sheets said what joins what, not where a pipe runs. The 3D model showed plant food going up to the trays and nothing bringing the water back. The corridor handrails came from no standard.

## In short
- **The water had no way back.** Up to 8.3 litres a second goes up to the trays in G2. No sheet and no part of the model showed how it returns. Now every tray drips into a gutter behind it, and the water falls back to its tank with no pump.
- **On the Moon water runs slowly, and that sets the pipe sizes.** The collectors need a bore of 110 to 123 mm. Pipes sized for Earth would carry 38% of the water there.
- **The feed main in the model was too small.** At 56 mm the water would have run at 3.4 m/s, nearly three times our limit.
- **Two tanks were drawn at the wrong size.** The plant food tank was 0.70 m3 where the sheet says 0.80, the condensate tank 0.23 where it says 0.12. Both now match.
- **The old handrails failed on three counts:** too close to the wall, too high, and too weak. The new ones follow NASA and OSHA figures.
- **It adds about 2.1 t to the base,** 1.15 t of it water standing in the pipes.

## Results
| Rule | G1 | G2 | G3 | G4 | |
|---|---|---|---|---|---|
| P1 fastest pumped line, limit 1.2 m/s | 0.59 | 1.11 | 1.08 | 0.61 | passes |
| P2 pump power on Earth, limit 2.14 kW | 0.68 | 1.43 | 1.14 | 0.70 | passes; less on Mars and the Moon |
| D1 fullest drain on the Moon, 1.0 = half full | 0.43 | 0.85 | 0.92 | 0.42 | passes |
| D2 clashes with anything else | 0 | 0 | 0 | 0 | passes; a tray on its way out keeps 17 mm |

| Rail and grip | Rule | Old | New |
|---|---|---|---|
| H1 gap to the wall | 57 mm (NASA, OSHA) | 50 | 57 |
| H1 height | 0.76 to 0.97 m (OSHA) | 1.02 | 0.91 |
| H1 holds 1,370 N, share of breaking used with a factor of 2 | 1.00 at most | 1.53 in thin tube | 0.74 |
| H2 grip within 305 mm of each corridor hatch, both faces | NASA | 130 mm | 126 mm |
| H2 gap behind the grip, room side | 57 mm | 30 | 58 |
| H2 length free for a hand | 150 mm (NASA) | 138 | 263 |

**Control.** My first drain formula gave 13% more flow on the Moon than our own sheet D-301 and was replaced before anything was judged (amendment A1). The new one matches D-301 within 1% at all three sites. The old model fails P1, D1, H1 and H2, as I expected. **Decoys.** Drains sized for Earth are 2.6 times overloaded on the Moon. A collector moved 60 mm and a downpipe moved 80 mm are both caught.

**S, page checks.** All earlier checks pass on the new model: 0 loose pipe ends, 0 floating parts, 0 overlapping faces, every tap answered, both views the same, 493 drawing calls and 593,000 triangles on a phone. The rails have 150 mm or more of free air all round, apart from the wall behind them.

**A mistake of mine, caught.** My first layout passed every sum and still had two downpipes in each room that ended in the air, 0.2 m from the collector. The older check on the 3D model, which asks where every pipe ends, found them. They are joined now, and my own check asks the same question.

## How it runs
- **Up:** one pump carries the whole room (the second is a spare). A trunk with the filter F-NS-Gn splits into mains above the water panels. One riser serves each pair of trays, in the 85 mm gap between two rows of racks or behind the wall racks.
- **Back:** each tray lets its water go at its back edge into an open gutter, 80 mm wide with 1% fall. A downpipe takes three levels, slips through the 60 mm gap between two water panels, and joins a collector that falls 2% to the tank.
- **One list.** The 3D model and sheet D-303 are drawn from the same list of 536 routes.

## Found on the way
- **When the pumps stop, 300 to 375 litres run back.** That fits every tank. In a freeze with no power the mains empty too, and G2 and G3 would then pass the overflow lip at the present level. So G2 keeps 225 L and G3 228 L instead of 265 [CL]. Both still protect the room for more than 100 hours on the Moon (E-490). G3 would still spill about 3 L into its tray.
- **The bigger waste unit of E-526 is on the sheets now** (D-500, D-501), and so is the sowing rule (D-801). That closes OI-620, except its mass.
- **Rails are 25 m in ten stretches,** wherever the corridor wall is free.

## Mass
| Line | Before | Now |
|---|---|---|
| M-41 ducts and pipes | 1.72 to 2.68 t | 2.67 to 3.55 t, if the tubes are aluminium |
| M-43 handrails and grips | not counted | 0.04 to 0.06 t |
| M-44 water standing in the plant food pipes | not counted | 1.15 t |
| Whole base, Moon | 237.6 to 296.5 t | 239.7 to 298.5 t |
| Whole base, Mars | 248.2 to 314.3 t | 250.3 to 316.4 t |

## Limits
- Desk sums. No gutter, drip or drain has been tried in any gravity.
- **The tube material is open (HOLD 191).** It must stand weak acid and salts, hold no copper or zinc, and not burn easily in our air. Aluminium is a planning value for the mass and would need a lining.
- Roots, slime and salt can clog gutters. The walls are taken ten times rougher than new tube, and that is a guess.
- NASA's figures are for suited people outside, and OSHA's are for stairs on Earth. Indoors a bare hand needs less room.
- Nobody has drawn how a rail bracket meets the shell. The rooms and the commons have no rails (HOLD 192).
- The filter and the drips are taken at 20 and 10 kPa.
- The file that names a source for every input number was written after the run, because two blind readers saw it was missing. 39 other recent experiments still have none (OI-623).
- Two collectors cross the way beside the tanks under the floor, about 0.6 m below it. Whether a person can still work there has not been checked (OI-606, OI-618).

Sources: SRC-419 to SRC-421. Evidence: `question-ledger/projects/mars-to-table/evidence/E527`.
