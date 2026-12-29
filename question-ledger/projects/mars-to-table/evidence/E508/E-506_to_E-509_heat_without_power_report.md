# E-506 to E-509: with no power, does the heat reach the plants?

Date 2026-12-29. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Desk sums, no hardware. Not for construction.

## Plain-language summary

- **The Mars figure we had been giving was too good.** We said that a growth room on Mars with no power and no heater stays above 5 C for about 12 hours under its soil. As drawn it is **about 9**. Before the soil goes on it is about 5, not 7. Our own repair rule needs 11.5 and 6.1, so both failed.
- **Why:** the old sum treated the room as one well-stirred pot. But nearly all the warm water sits under the floor, there are no fans, and the floor was closed. The plants would be cold while the water below them was still at 17 C.
- **The Moon was the other way round.** We said 106 to 111 hours. As drawn it is **134 or more**, because nobody had counted the heat in the room's own metal shell.
- **The fix is simple.** Long slots along both walls and a grating down the walkway, about 4 m2 each, let cold air sink and warm air rise by itself. Shiny metal under the floor gets a dull finish so it gives off heat. With both, Mars holds **12.9 to 15.2 hours** under its soil and 6.2 to 7.9 before it, and the Moon **155 to 158**. It still works with half of every opening blocked.
- **The Moon still needs its soil deck,** but only just. Without the top part it would hold just over 100 hours (100.6), which meets our 100-hour goal and misses the 110 I keep as a margin.
- **The freeze water does much less on Mars than we thought.** 3.8 t of water in a room buys 1.3 hours as drawn. Thicker insulation does more for less. **That is a choice for Christopher**, because he chose the water partly as a reserve and he was the one who suspected that 50 mm might be too thin. See below.
- **Nothing here is tested.**

## What was tried (E-506, E-507)

Coldest room, hard corner (poor soil, 15% of the shell bare, coldest night). Hours until the air among the crops reaches 5 C.

| Floor | Moon, soil on (needs 100) | Mars, soil on (needs 11.5) | Mars, before soil (needs 6.1) |
|---|---|---|---|
| Old one-pot sum | 106.0 | 12.1 | 7.0 |
| As drawn: closed floor, bare metal | 133.7 | **9.4** | **5.3** |
| Closed floor, dull finish | 153.6 | **11.1** | **5.5** |
| Dull finish, openings 2 m2 each way | 155.8 | 12.9 | 6.2 |
| The same, half blocked | 155.1 | 12.3 | **6.0** |
| **Picked: dull finish, 4 m2 each way, half blocked** | **155.4** | **12.9** | **6.2** |
| The same, nothing blocked | 156.7 | 13.5 | 6.5 |

Bold hours in the upper rows fail. The Moon figures are at 3 times the laboratory leak of the foil blanket, as DR-158 asks for the poor case.

**The openings (D-803, Rev GA) [CL]:** a slot 0.15 m wide along each wall, with a sheet skirt that leads the cold air 1.5 m down; a grating 0.6 x 6.7 m in the walkway. The skirt is notched where it meets the stock tanks. Skirts and plates weigh about 0.2 to 0.5 t for the base, too little to change the totals.

**The finish:** at least 85% of what a black surface gives off. White paint reaches about 90%. Ordinary anodised aluminium (77%) still passes, at 6.2 h. At 60% it fails before the soil.

## What the answer leans on

| Mars or Moon, as drawn | Hours to 5 C |
|---|---|
| Mars, soil on, everything counted | 9.4 |
| Mars, half the freeze water | 9.2 |
| Mars, no freeze water at all | 8.1 |
| Mars, shell metal left out | **0.9** |
| Moon, everything counted | 133.7 |
| Moon, half the freeze water | 102.3 |
| Moon, shell metal left out | **65.0** |

**The shell's 8.6 t of metal carries the hold.** It sits inside the insulation and touches the air all round. If the real shell were lighter, or cut off from the room by a liner that stands well clear, this must be worked out again. A liner that insulates came out longer on Mars and up to 0.4 h shorter on the Moon; the shorter figures are the ones used.

## How much freeze water is really needed (E-507)

With the picked floor, half blocked. Litres under the floor in G1 / G2 / G3 / G4.

| | Today | Least that still passes | Free to use as a reserve |
|---|---|---|---|
| Moon (110 h) | 2,972 / 3,783 / 3,877 / 3,828 | 1,000 / 1,800 / 1,800 / 1,800 | 8.1 t |
| Mars | the same | 700 / 3,300 / 3,200 / 3,200 | 4.1 t |

E-401 had put the usable reserve at 0.87 t. So the water Christopher chose as a double-duty reserve is a much bigger reserve than we said.

## A choice for Christopher: Mars insulation (OI-534, OI-548)

| Mars, with the floor openings half blocked | Hours, soil on | Hours, before soil | Mass against today, whole base |
|---|---|---|---|
| Today: 50 mm, all the water | 12.9 | 6.2 | 0 |
| 60 mm, half the water | 12.4 | 7.1 | 5.5 to 6.9 t lighter |
| **75 mm, half the water (Claude recommends)** | 14.7 | 9.1 | 2.5 to 4.1 t lighter |
| 75 mm, all the water | 18.1 | 10.4 | 4.6 to 5.0 t heavier |
| 100 mm, no water | 11.9 | 8.6 | 5.1 to 8.3 t lighter, but no reserve |

75 mm with half the water passes even with a closed floor (12.0 and 7.8 h), so it does not lean on the openings. It keeps about 7 t of water as a store. Nothing changes until he decides: DR-134 and DR-146 stand.

## Does the Moon still need its deck? (E-508)

| Moon, picked floor, coldest room | Soil warm | Two weeks after the soil |
|---|---|---|
| Deck on top, posts under the room (today) | 155.4 | 150.0 |
| No deck on top, posts and plates under the room | 107.6 | **100.6** |
| Bags straight on the blanket | 89.4 | 82.1 |

The middle row passes the 100-hour goal. I had set 110 in advance for dropping the deck, because the figures for a pressed blanket come from one sample. So the deck stays and the middle row is the backup.

## My guesses, checked

- Mars with soil: guessed 4 to 8 h, got 9.4. Before soil I guessed a fail: right.
- The Moon: guessed 90 to 105 h, got 134. Wrong, because I had not seen how much the shell's metal holds.
- Openings: guessed 4 m2: right. Moon water: guessed about 1,500 L a room, got 1,000 to 1,800.
- The deck: guessed it stays, with about 105 h without it. Right.

## Are the grids fine enough? (E-509)

Some of these sums cut soil, steel or time into small steps. I ran the four newest models again with steps up to four times finer. **Every figure stayed within 0.06%, and no rule changed sides.** The closest one, Mars before its soil, is 6.24 h either way against 6.12 needed. One figure, the stress in the shell under soil (E-499), wobbles by up to 0.3% instead of settling smoothly, so it fails that part of the check. This shows only that the steps are small enough, not that the models are right.

## What went wrong on the way

- **The warning was in our own record.** E-401 said on 13 December that still air could not carry the water's heat out fast enough on Mars, and C-456 repeated it. The 12 hours went on the sheets and into my messages anyway, with the warning in the small print.
- E-506's first run gave every result and then stopped while writing its file. Only the writer was changed (amendment A1).
- The skirt as first drawn would have touched the largest stock tank by up to 0.1 m. The 3D model showed it.
- The plan said to use the shorter figure if an insulating liner shortened a hold. It did, by 0.4 h on the Moon, and I first left that out of the sheets. Corrected before release (amendments A1).
- **A blind reader found our scope statement out of date:** it said that no model cuts anything into a grid. Several do since 28 December. Corrected (Scope statement v1.1), and E-509, above, checks the grids.

## What this does not show

- Real air paths among leaves, racks and tanks, cold corners, condensation, or how plants do at 5 C.
- How the openings behave with the fans on, how smoke, spills and litter move through them, and how the finish wears (OI-603, HOLD 187).
- The heat in plants and growing media is left out, which makes the figures a little low.

## Files

evidence/E506 to E509: plans fixed before each run, models, results, the checks on the sheets, and the Rev GA drawing patch. Still-air formulas: SRC-386, SRC-387. Finishes: SRC-388, SRC-389.
