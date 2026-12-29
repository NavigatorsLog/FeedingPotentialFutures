# E-517 and E-518: change one number and see what follows, and an air valve a hand can open
2026-12-29. AI safety gate not yet passed; human review required (DR-25). Desk work and computer models only. [CL] marks Claude's choices.

## In plain words
- **We turned up the light in room G4 by 10% and watched.** That was the best advice in the outside AI review (R-12). Power, heat, cooling, fans, wires and breakers all follow, on 8 sheets. Oxygen, water, plant food and harvest don't move at all: our tables take them per square metre and have never heard of light.
- **It turned up three faults.** One wrong number on a safety sheet. A sharing rule that made three rooms' coolers shrink when a fourth got brighter. And 33 places on sheets and web pages where a number had been typed in by hand, with nothing to notice if it went stale.
- **All three are fixed.** The numbers on the sheets now come from the tables. Every typed copy on the site is tied to its table, and a release stops if one falls behind.
- **The air valve beside each hatch had to change.** Christopher saw the round disc flip in the walkthrough. Drawing it properly showed that in a bad leak the rushing air could twist a single disc with up to 16 times all the effort the door lever has left. It is now a sleeve that slides over holes, so the air can't push it along.

## E-517: one number
| What should follow more light | Does it? |
|---|---|
| Lamp power, room heat, exchanger, coolant and pump, air and fan, feeders, main board, heat for the habitat loop | Yes, all eight |
| Light left with a reactor out (E-216) | No |
| Oxygen made, carbon dioxide used, water through the plants, plant food, harvest | No |
| Number or mass of lamps | No |

**My rules and how they came out**
| Rule | Result |
|---|---|
| R1 every link exists | **Fails**, 8 of 14 |
| R2 no sheet keeps an old number | **Failed**: 13 sentences on 8 sheets. After the fix: none |
| R3 old numbers on the site get caught | **Failed**: 20 places on 5 pages, none caught. After the fix: all |
| R4 a changed table with sheets not redrawn sets off an alarm | **Failed**: silence. After the fix: 34 complaints |
| R5 changing nothing changes nothing | Passes: 5,660 table values and all 57 sheets, to the letter |
| Decoy: the other rooms stay put | **Failed**: 422 of their values moved. After the fix: none |

- **The wrong number:** D-600 said that with only the lights off, a room still gives 20 to 55 kW of heat. It is 20 to 61. The point it makes still stands: that is about all one cooling loop can carry.
- **The sharing rule:** the allowance for pumps, fans and the rest was one fixed total, split by each room's share of the light. More light in G4 took some from the others. For any what-if, a room now keeps its own. Today's numbers don't change by a digit.
- **What light does to wheat:** BioSim's wheat model gives 6.5% more grain, 6.3% more oxygen and 4.1% more water use for 10% more light. But at normal light it makes 72% more oxygen than the planning figure we use, and my limit was 15%. So I report its answer and don't use it (OI-610).
- **A mistake of mine on the way:** my first redraw left out the file of saved values that the normal build uses, so 13 sheets seemed to have gaps. Redone as the normal build does it, there are none.

## E-518: the air valve
The valve evens out the air so the hatch can be pulled open. The lever that opens it also draws the bolts, and has 5.8 J of work left over (at a push of 58 N). I let the valve use half.

| | Single disc | Two half discs | Sleeve [CL] |
|---|---|---|---|
| Against what I let it use (half of what is left), in a 100 mm leak after two minutes (17 kPa) | up to 32 times | up to 16 times | 0.6 |
| Against all the lever has left | up to 16 times | up to 8 times | 0.3 |
| With no air at all on one side (56.5 kPa) | far over | far over | 5.5 J of the 5.8 |
| Verdict | Fails | Fails | **Passes** |

- **The disc and half-disc figures are upper bounds I worked out by hand**, not test data. Even at a quarter of the bound, both fail.
- **Two half discs were my first idea, and it was wrong.** I had thought the two would cancel. They add up.
- **The sleeve:** the bore stays 0.25 m. It opens into a short cage with a closed end and holes all round. A thin sleeve slides 75 mm to cover or free them. Pressure left on the door: 0.87 kPa, with both guards on (limit 0.93).
- **The guards** are wire baskets with 10 mm holes, 25 mm clear of the sleeve (ISO 13857), and 0.05 m deep on the corridor side. On the room side they are 0.19 m deep. My first sum said 0.12; building it in 3D showed the open sleeve needs somewhere to go.
- **A hand laid on the basket** is pulled with at most 25 N. On a flat guard over the bore it would be up to 452 N.
- **A yellow arm on each face** shows it: flat is shut, pointing at you is open.
- **For the maker:** the seals may press with no more than 480 N per metre, and the sleeve's end must be a thin edge, 1.5 mm. With a blunt 12 mm edge it fails (the decoy).
- **The gauge** keeps its scale of 5 kPa each way, for judging when the door will move. It must survive 66 kPa. The display PDT-Gn-138 shows the full range.

## Also in this release (Rev GC)
- **Thirteen of the 20 headline claims stood too high on the 1 to 5 maturity scale.** The page said no claim could show more than its evidence supports. A blind reader found one that did, and I found twelve more. They are lowered (14 claims are now at 1, three at 2, three at 3), and a release now stops if a claim shows more than the best experiment it cites. None of the claims' numbers changed.
- Three experiments (E-377 to E-379) stated no limits. They do now, and a release stops if one is blank.
- The data file behind the claims page now holds each claim's current wording, and the check compares its numbers with the sheet it names.
- PC-13's note on the Earth generator said 32 to 43 kW of survival load; D-202 says 36 to 63.
- Every main page's footer names the release.

## What is not shown
No valve has been built. Friction, seal force and air loss are assumed or from tables. The cam that carries the lever's push from the moving door to the fixed plate is not designed (OI-609). The one-number test covered light only; a water flow and a lost cooling loop come next (OI-606).
