# E-484: putting the base together and starting it up

Date 2026-12-28. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Answers most of OI-305, which the series scene list (E-479) was waiting on.

## The short version

- **There is now a full order.** An outline for the Moon was written in November (below). Now 36 steps take phase 1 (two growth rooms, the commons and two lengths of corridor) from the first cargo landing to a base that has run empty for 14 days. The script found no step that depends on a later one, and it caught every wrong order planted to test it.
- **The time is not settled.** Mars cargo lands 505 days before the crew launches. With eight small diggers the build takes 269 days at my middle guess and 552 at my slow guess. So it fits if things go as expected and does not if they drag.
- **Soil is the biggest lever.** My first plan had four diggers and took 387 days, too long to leave 30% to spare. That is why the plan now has eight.
- **Two things have no answer anywhere I looked.** Nobody has shown how to get a 7.7 m wide, 9.5 t room half off a tall lander. And no robot has been shown doing 14 of the 36 steps, most of them joining and sealing the pieces.
- **Two faults found in our own drawings.** First, the corridor was to fly in two pieces with the joint at 13.05 m. That is the middle of two doorways. It now flies as three pieces of 8.7 m, one for each corridor segment, with the joints at 8.7 and 17.4 m, clear of every doorway. Second, nothing on the record says what holds the corridor up. If the rooms rest on the ground, its belly is 2.13 m in the air.

## What was asked

| Part | Question | Answer |
|---|---|---|
| A1 | Can a crane on record lift each piece? | **Moon:** yes for every piece but the reactor. **Mars:** only the corridor pieces |
| A2 | Can the corridor fly in pieces that miss the doorways? | Two pieces: no. **Three of 8.7 m: yes** |
| B | Least soil for 0.5 m of cover | **Soil bags against the shells:** 848 m3, 1,272 t for phase 1 |
| C | What fills an empty base? | 1.6 to 1.9 t of air gases and about 10 t of water, phase 1 |
| D | Is there time on Mars, with 30% to spare? | Four diggers: **only if every step is quick.** Eight diggers: **middle and quick yes, slow no** |
| E | Who does it? | Before the crew lands it must be robots, and 14 steps have not been shown |
| F | Is the start-up order safe? | Order passes; one step moved; three checks have no number yet |

## A. Lifting and flying

| Piece | Mass | Weight on the Moon | Weight on Mars | Crane study that covers it, with 25% to spare |
|---|---|---|---|---|
| Growth room half, racks in | 9.5 t | 15.4 kN | 35.3 kN | Moon: NASA 12 t study. Mars: none |
| Commons half, fitted | 9.0 t | 14.6 kN | 33.4 kN | Moon: NASA 12 t study. Mars: none |
| Corridor piece, 8.7 m | 1.0 t | 1.7 kN | 3.9 kN | NASA 7 t reactor study, both worlds |
| Reactor unit | 11 t | 17.8 kN | 40.8 kN | none |

- The crane has to lift about 22 kN on the Moon and 51 kN on Mars. These are paper studies. NASA's next real unit is meant to lift about 1 t on the Moon.
- Flying the racks separately brings a growth half down to 5.0 t, but then the racks go in on site. DR-39 stands.
- **Off the lander:** a cargo Starship's bay is some tens of metres up. NASA's 2026 paper says the 15 t cargo landers will have gear for offloading, and gives no detail. The rover NASA plans today carries 0.8 t, or 1.6 t at reduced performance.
- **Corridor flights:** two pieces stand side by side with their doorway necks fitted (7.30 m across, limit 7.70). Three fit only with the necks off (7.48 m). My rule picks the fewest flights, so it picks three with loose necks, which saves one flight. I have not taken that saving [CL], because it adds sealed joints on site, and those are the least proven work here. The count stays at 12 flights, 7 for phase 1.

## B. Soil

| Way to get 0.5 m of cover, phase 1 | Soil | Days with four diggers | With eight |
|---|---|---|---|
| Mound at its natural slope | 5,178 m3 | 1,438 | 719 |
| Rooms half buried, then mounded | 1,900 m3 | 528 | 264 |
| **Soil bags against the shells** | **848 m3 (1,272 t)** | **236** | **118** |

- **This number was wrong at first.** I had 556 m3, counted as three quarters of the shells' surface. Setting the pieces out in 3D showed that bags can't hang under a round shell. Below its widest line they must stand as a wall from the ground. Counted from the real layout it is 848 (amendment A3). Bags still win.
- Each digger moves 2.7 t a day on NASA's figure for RASSOR 2.0, working half of each day [CL]. At the pace NASA's newer IPEx is aiming for, eight diggers would finish the whole build on day 374 instead of 269.
- Eight diggers weigh about half a tonne together.
- The whole base needs 1,382 m3. Phase 1 takes about 30,000 bags of one cubic foot.
- Not shown: that the bag walls stand, or what the weight on top does to the insulation under it.

## C. First fills

| | Phase 1 | Whole base |
|---|---|---|
| Oxygen | 0.58 to 0.59 t | 0.97 to 0.98 t |
| Nitrogen | 1.00 to 1.27 t | 1.67 to 2.12 t |
| Water | about 10 t | about 19 t |

The crop water was already on the record as thermal mass (DR-134, E-401). The air was not. The preregistration said neither was, which was half wrong. What nobody has settled is whether these fly or are made on site.

## D. Time on Mars, phase 1

| Case | Eight diggers (the plan) | Four diggers (as first planned) |
|---|---|---|
| Every step quick | 158 days | 241 |
| **Every step at the middle guess** | **269** | **387** |
| Middle, one of two teams lost | 284 | 401 |
| Middle, everything takes twice as long | 538 | 773 |
| Every step slow | 552 | 787 |
| Slow, one team lost | 636 | 849 |

The lines to beat: **354 days** (30% to spare), **505** (the crew launches; it should not until the base is up and checked, DR-185), and **648** (planting has to start, DR-107).

- With eight diggers, the quick, middle and one-team-lost cases beat 354. None of the slow or doubled cases beats 505, though all of them beat 648.
- With four, only the quick case beats 354.
- Going to eight diggers was my change after seeing the four-digger answer (amendment A4), so both are shown.
- Twelve diggers would bring the slow case to 510 days. After that the start-up itself sets the date, not the soil.
- **Making the soil wait for the leak hold** keeps every joint in reach. It costs 52 days: 321 at the middle guess, still under 354, but the slow case then misses even day 648 (672). I have not changed the plan for it. It is a choice to settle with the leak test (OI-586). (Amendment A1 named this case and its script left it out; it was run last.)
- The step times are my guesses. Read this as which way it leans, not a date.

## E. Who builds it

By my reading (a judgment, not a survey), of the 36 steps robots or automatic systems have been shown doing 6, parts of 8, and 8 only on paper. **14 have not been shown at all**: joining the corridor, the three 24 m room joints, joining rooms to the corridor, the pipes and cables across each doorway, the crossover, the far-end connector, the insulation, and the 14-day empty run.

The plan needs them done before anyone arrives, because the farm is planted 132 days ahead (DR-107). The fair comparison is letting the first crew build it. That crew would eat about 10 to 18% grown food instead of 52.5%, so it would have to carry most of its food.

**What I recorded (DR-198) [CL]:**
1. The robot build stays the plan, and stays marked as passing on paper only.
2. No step goes to robots on Mars until it has been done twice: once on the Earth twin and once on the Moon.
3. If a step is not shown in time, the fallback is that the first Mars crew builds the base on packed food, and the farm feeds the second crew.

This is a mission choice in the end, and it stays open for people to change (OI-587).

## F. The first start, with a go or stop at each step

| | Step | Go when | Where the number is |
|---|---|---|---|
| 1 | Power: cables, converter and reactors load tested | tests passed before energising | **no number yet** (OI-485) |
| 2 | Pressure raised in steps, gas only | relief valves lift at 73.0 kPa; shell holds 75.0 | D-611 |
| 3 | Safety system proved, every trip tried | all 14 trips act; five wait for a maker value | D-612, OI-582 |
| 4 | Heat on, still in nitrogen | all water lines above 0 C; heater trip proved at 16.0 C | D-612, D-321 |
| 5 | Leak hold | **no allowed leak rate on the record** | OI-586 |
| 6 | Oxygen in, in steps | 56.5 kPa with 34%, or 66.2 kPa with 28.5% | D-611, D-612 |
| 7 | Air proven before anyone breathes it | trace gases under NASA limits | **no balance yet** (OI-312) |
| 8 | Water in, loops filled, quality checked | tanks between 80 and 85% full | D-301 |
| 9 | Lights, fans, pumps, room by room | exchanger holds 21 C at full light; load shed tried | D-600, D-321 |
| 10 | Whole base runs empty for 14 days, one planned fault a day | 14 days GREEN | E-444 |

- **Moved after the first run:** heat now comes before the leak hold. A cooling room looks like a leaking one.
- **Leak hold, a planning value [CL]:** a leak of 0.23 kg a day is the largest allowance NASA lists for one space station module. Ordinary sensors need 10.2 days to see that in a growth room, so hold each room 11 days.
- **Gas for it:** testing everything at once at 75 kPa takes 2,016 kg of nitrogen. Testing G1 and G2 together, then passing the gas to the rest, takes 1,280 kg, about what the first fill needs anyway. Two rounds take 22 days, not the 14 I first planned. Amendment A2 put that in the schedule, and the start-up ends on day 243 instead of 235.

## An earlier outline I had missed

E-479 said nothing on record gave an order. That was wrong. "Moon build sequence v1" and "Earth build sequence v1" were written on 2026-11-25 and sat in Drive, not in the repository. A question-ledger reviewer pointed to them. I read them after the run.

- The Moon outline has eight steps in the same order as mine, with no times, loads or machines. It agrees, but it has the same author, so it isn't an independent check.
- **It starts with something I left out: the landing pad.** It should be ready before heavy cargo lands, so later landings don't blast finished work. How a pad gets built before the first cargo ship lands is not worked out (OI-585, HOLD 81 and 106). Its time is not in the figures above.
- It put the soil on before the pressure test. Mine checks each joint as it is made, before the insulation, but the soil is still going up during the long leak hold. A leak found then means moving bags.
- The Earth outline covers the twin in six steps. It still stands.

## Predictions

| Predicted | Came out |
|---|---|
| Crane covered on the Moon, not on Mars | Mostly right. The reactor isn't covered on the Moon either |
| Bags win | Right |
| Phase 1 fits with time to spare | Wrong for the plan I had. Right at the middle guess once the diggers were doubled |
| The bolted room joint is the furthest from shown | Not settled. It is one of 14 with nothing shown, and I had no scale to rank them |

## What went wrong on the way

- The first attempt stopped on a missing software package before giving a number. The frozen script then ran unchanged.
- The start-up order I froze had the leak hold before the heat. Amendment A1 moved it and says so.
- The landing pad was left out, and two earlier outlines were missed until after the run (see above).
- My 14 days for the leak hold did not match my own later sum of 22 (amendment A2).
- The soil sum was a third too low, and the corridor's height off the ground was missed, until the 3D layout showed both (amendment A3).
- The check on the new soil count failed its 3% limit as first written, at 5.3%, because my hand formula left out rounded edges. With them it is 2.2% (amendment A4).
- My starting note guessed the mound at 11,000 m3. It came out at 6,739 for the whole base.

## What it changes

- **Drawings, Rev FU:** new sheet D-801, build and start-up sequence. D-400 and D-800 show three corridor pieces. Holds 175 to 179 are new.
- **Series:** the 2 km trip and the first start can now be shown with a "not decided yet" label. Coming off the lander still has to wait.
- **3D walkthrough:** a new view, "How it is built", shows the build in eight stages for Mars and the Moon. A script checked its sizes and days against this study, and the older checks (158 sizes, no clashes, the walk) still pass. Machines nobody has chosen are purple and see-through. Bags are drawn bigger and fewer than real ones, and the gap for the Lookout window isn't drawn.
- **Open items:** OI-585 lander and lifting, OI-586 leak limit, OI-587 who builds it, OI-588 first fills, OI-589 soil bags, OI-590 what the rooms and corridor stand on. For now: rooms on packed soil beds, corridor on steel stands [CL].

## Limits

One look, no hardware. Phase 1 only. The step times and the way equipment is shared between rooms are my planning choices. The crane check is weight only, not reach or tipping. Not covered: the lander, building the landing pad, the habitat, strength of the shells under soil, cost. Maturity 1.

Files: earlier_build_outlines_2026-11-25.md, stage_check_E484.py with results, walkthrough_src, drawing_system_RevFU, prereg_E484.md, amendment_A1.md to amendment_A4.md, inputs_E484.json, start_checks_E484.json, run_E484.py and run_E484_A1.py to _A5.py, results_E484.json and results_E484_A1.json to _A5.json, FROZEN_E484.txt.
