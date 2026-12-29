# E-482: the crop plan fits the racks again, with the escape tunnels where they work

Date 2026-12-28. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Desk work and a 3D model, no hardware. Not for construction.

## Plain-language summary

- **The racks now hold every crop, with 5 places to spare.** Each growth room gets four more rack bays at its far end, two on each side of the cooling coil. No crop loses area, so the 4.8% harvest margin stays.
- **I had the shortage wrong, and it was bigger than I said.** I told Christopher the racks were three trays short in two rooms, and nine short once the tunnels moved. I had divided the wrong column: old floor area with aisles counted in, not crop area. The real shortage was 7 places as drawn and 27 with the tunnels moved.
- **Some wheat and peanut change rooms.** G4 takes 15 more places of wheat. Crops only move into rooms that already grow them, so no room needs a new plant-food recipe.
- **G4 works harder.** Its wires, breakers and fans have room for that. Its cooling exchanger doesn't quite: it needs to grow from 72.2 to 76.7 kW.
- **G1's air is a little slow, and already was.** The sheet shows 0.19 m/s over the plants, under the 0.20 limit. Running its fans slightly faster fixes it.
- **The drawings and the walkthrough both show it.** Rev FT moves the tunnels, adds the hatch sheet D-404, and has 54 sheets.

## The correction

| | Said before | Right |
|---|---|---|
| What was divided by the tray size | room floor with aisles, 334.8 m2 | lit crop area, 355.3 m2 |
| What one place grows | the 0.33 m2 tray | the 0.350 m2 of shelf it stands on, as the rooms were sized (E-115) and as NASA counted its own chamber (SRC-360) |
| Places the plan needs | 1,013 | 1,031 |
| Short, as drawn | 3 in G1 and 3 in G3 | 7 in all |
| Short, tunnels moved | 9 | 27 |

A "place" is one shelf of one bay. A pepper tray takes two, because peppers need the full height. The first control in this run compares the columns, so this mistake can't come back unseen.

## The options, on the same rules

| Option | Places | Left over | Result |
|---|---|---|---|
| As drawn, tunnels blocked | 1,024 | 7 | fails |
| Tunnels moved, nothing else | 1,004 | 27 | fails |
| Trim the plan | 1,004 | 0 | fails: margin falls to about 2.2% (DR-87 set at least 4.5) |
| Two rooms longer by one bay | 1,036 | 0 | fails: changes two vessels, about 780 kg |
| Pepper on two levels | 1,017 | 14 | fails, and needs a shorter pepper |
| Sweet potato on three levels | 1,024 | 7 | fails |
| Keep the shelf above each escape hatch | 1,014 | 17 | fails, and cuts head height |
| **Four more bays at the far end** | **1,036** | **0** | **passes, about 250 kg (a guess)** |

## Places by room [CL]

| Room | Holds | Uses | Crops |
|---|---|---|---|
| G1 | 260 | 259 | potato 210, pepper 26, kale 17, lettuce 6 |
| G2 | 256 | 256 | sweet potato 158, bean 69, peanut 29 |
| G3 | 260 | 260 | wheat 202, peanut 58 |
| G4 | 260 | 256 | wheat 256 |

## Rules

| Rule | Result |
|---|---|
| C0 control: 355.3 m2 of crop and 179.10 m2 of racks | **Pass**, and the column used in E-478 fails it, as it should |
| C1 to C6, the far-end bays | **Pass**, after amendment A1 |
| L0 control: today's printed loads | **Pass** |
| L1 wires and breakers | **Pass** in every room |
| L2 fans and air | **Failed in G1 as frozen.** Passes with G1's fans at 4.5 m3/s instead of 4.2 (A3) |
| L3 cooling | **Fails in G4.** Exchanger to be 76.7 kW. The other three pass |
| L4 totals unchanged | **Pass**, within 0.2% |
| L5 decoy, 30% more wheat in G4 | **Caught** |

**Predictions:** the far-end bays win: right. Wires and fans pass, G4's exchanger misses by a little: right for the wires and the exchanger, wrong about the fans.

## What went wrong on the way

- **The first run found no winner.** My search tried chains of two moves, and this needs three. I replaced it with an exact method and a second, independent one. They agree on all options. This change helped the option I had predicted, so I re-ran every option and planted two impossible cases. Both were caught.
- **I let G1's air through at 0.19** because the sheet prints that. The frozen rule says 0.20. I sent the plan back and fixed the air.
- **My first plan forgot to check G4's loads at all.** Amendment A2 added that before anything was adopted.

## The walkthrough

It now shows the tunnels at their new places, the escape hatches shut, the bays left out beside them and the new bays at the far end. The tray count passes for the first time: every room matches this plan exactly. All 158 sizes are within 1%, nothing overlaps, the space in front of all six escape hatches is clear, and the walk test still crosses nothing. You can walk up to an escape hatch but not climb through it yet.

## Still open

- Rerun the light, air, water and feeder tables room by room with this plan (OI-583, HOLD 173). The sheets say so at the top.
- The cooling coil's real size and air path, and how light and water reach the new bays (OI-584).
- A mock-up of the hatches (OI-580) and a pressure-vessel engineer for the openings (OI-581).

## Files

prereg_E482.md, run_E482.py, amendments A1 to A3 with their scripts, all results including the failed first run, FROZEN_E482.txt, drawing_system_RevFT, walkthrough_src. Inputs: E-340, E-481, E-214, E-115.
