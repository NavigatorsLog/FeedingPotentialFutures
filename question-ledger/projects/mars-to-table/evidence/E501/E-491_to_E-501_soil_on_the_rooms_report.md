# E-491 to E-501: what half a metre of soil does to a room

Date 2026-12-29. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Desk work, no hardware. Not for construction.

## Plain-language summary

- **Every room gets half a metre of soil in bags on top,** against radiation and small meteoroids. Our heat sums had left the soil out, and its weight had only been checked as an even squeeze all round (E-112, E-117). Now both are done properly for the growth rooms, and there is a drawing of it (D-802).
- **On Mars the soil helps, for free.** With the power off, a room with its soil on stays above 5 C for about 12 hours in the worst case, not 7. Our longest repair estimate plus two hours is 11.5. Without the soil we did not reach that.
- **On the Moon the plan had a real problem.** The insulation there is a thin foil blanket that only works if nothing presses on it. The plan laid the soil bags straight on top. An unpowered room would then hold 63 to 66 hours, not the 100 we want.
- **The fix is a light aluminium deck on short posts, 15 cm tall, that keeps the bags off the blanket.** With it every growth room holds 106 to 111 hours in our worst case. It weighs 6.0 t for the four growth rooms and 8.1 t for the whole base.
- **The rooms can carry the soil, even with no air inside.** But they need a wider bed: 6 m, shaped to the round shell, not 3 m. And soil must go on both sides together. Soil on one side only could roll a room off its bed.
- **Nothing has been built, so no one is at risk.** This changes the plan, not a machine.

## The runs

| Run | Question | Result |
|---|---|---|
| E-491 | Is the soil worth counting? | Mars, 50 mm of aerogel: 12.1 h in the worst case, 23.8 h in the middle one, against 7.0 h with no soil. Moon: 22 to 64 h if the pressed blanket does nothing |
| E-492 | How badly does soil press the Moon's blanket? | On measured data it leaks three to five times as much. *Moon sums replaced by E-500* |
| E-493 | What if some bags slide off? | With insulation only outside the bags, a slipped patch is bare metal and the room lasts 3.5 to 5.3 h |
| E-494 | What while the soil is still cold? | New soil takes months to warm. A blanket laid over the bags holds 20 h at two weeks |
| E-495 | Can more water close that gap? | Yes, 0.95 t, but see E-496 |
| E-496 | Do these plans survive the build order? | No. Rooms are heated three months before the last soil goes on. On Mars only 45 or 50 mm of aerogel against the shell passes. On the Moon nothing passed |
| E-497 | Can a deck on posts keep the soil off the blanket? | Yes. *Sums replaced by E-500* |
| E-498 | Can one ring of the shell carry its soil? | Wrong tool: it treats a room as loose rings. It did show that soil on one side only rolls the room |
| E-499 | Can a closed room, with its domed ends, carry it? | Yes for strength, at twice the load. On a 3 m bed a room on Mars sags 35 mm; our limit is 19. On a 6 m bed it sags 15 |
| E-500 | The Moon's blanket again, with the soil where it really sits | Bags on the blanket: 63 to 66 h, or 76 to 80 h with posts under the room. Deck on posts: passes |
| E-501 | How big and heavy is the deck, and would more water be better? | 6.0 t for the growth rooms. The same job with more water takes 7.4 to 10.4 t |

"Worst case" means: the higher of two measured soil conductivities, 0.4 m of soil instead of 0.5, 15% of the shell with no soil on it, and the coldest night the whole time.

## The plan now (DR-202) [CL]

- **Moon: a deck over every shell.** Waved aluminium sheet 0.8 mm thick, on box-section hoops, on glass-epoxy posts 1 m apart. The foil blanket lies loose underneath. The rooms rest on the same kind of post.
- **Both worlds: beds 6 m wide,** 1.44 m deep at the edges. That is 102 m3 more soil in phase 1 and about 14 more days with eight diggers: 283 days at our middle guess, not 269.
- **Both worlds: fill both sides together.** One side is never more than half a metre ahead.
- **Mars: keep 50 mm of aerogel, and count the soil.** Quote 7.0 to 7.3 hours before a room has its soil and 12 after. The rule in E-496 picked 45 mm because it is lighter. I did not follow it: it passes by 0.1 to 0.2 hours, which the model can't tell.
- **More water stays the backup on the Moon.** It loses to the deck if it is flown. If water is made on the Moon first, it wins, with 0.4 to 1.9 t of hardware flown.

| Moon, worst case, with the deck | G1 | G2 | G3 | G4 |
|---|---|---|---|---|
| Hours above 5 C with no power, soil warm | 106.0 | 108.4 | 111.1 | 109.7 |
| Two weeks after the soil goes on | 102.3 | 104.7 | 107.2 | 105.9 |
| A tenth of the soil and deck gone | 106.3 | 108.7 | 111.3 | 110.0 |
| Before any soil | 94.2 | 96.4 | 98.7 | 97.5 |

Before the soil is on, a room holds 94 to 99 hours, a little under the goal. That lasts a few months during the build, before anyone depends on the room.

**The whole-base mass on the Moon goes up again,** from 224.5 to 251.6 t to **230.5 to 259.7 t**. The low end counts the growth rooms only. Mars does not change.

## What I got wrong

- **Where the soil presses.** E-492 and E-497 had bags pressing on the sides of the shell. An earlier study of ours (E-484) had already found that bags can't hang under a round shell: below its widest line they stand as a wall, clear of it. I had not carried that over. A strange result in E-498 made me look.
- **The build order.** E-491 says the soil goes on before the heat. The build chart shows the opposite. I had read the order of the list and not the bars. Four runs went by before I looked at the drawing.
- **The tool.** E-498's loose rings sagged 12 to 55 cm. I had listed "the domed ends stiffen it" as a footnote. It was the main thing.
- **What was already on the record.** I first wrote that the shells had never been checked under soil. E-112 and E-117 had checked them, as an even squeeze. Blind readers caught it.
- **The posts.** E-492 threw the deck out because I had sized its posts for 2 MPa, far below what the material can take. And I had left out that a deck hanging over a round room pulls downhill and doubles the push on its posts.
- **Predictions.** Most were wrong. I expected thinner aerogel to do on Mars, twice, and the pressed blanket to be nearly good enough.
- **A clock time** in E-491's preregistration was typed from memory and is wrong (time_note.md).

Runs with mistakes are kept beside the ones that replaced them.

## What this does not show

- **Nothing has been tested.** Soil numbers come from two landers on Mars and the Apollo probes. The site is not chosen, and dug and bagged soil may differ.
- **The Mars hours are on paper.** Still air can't carry heat out of the water tanks fast enough there (E-401), so the real figure is lower. The power-free heater stays the answer on Mars.
- **The blanket's pressure data** is from one 10-layer sample in a 1971 report, scaled to 30 layers.
- **How the shell would give way under uneven soil has not been worked out.** Our figure is for an even squeeze: 101 kPa, 18 times the largest pressure the soil and the bed put on a room (5.5 kPa, on Mars). Stress and sag do use the soil where it really sits.
- **The shell sum leaves out openings:** hatches, crossovers and the bolted joint in the middle. It also needs both domed ends to hold their shape. If one end gave nothing, the room would still not break, but it would sag well past the limit.
- **The corridor** has only the older, even-squeeze check (E-117). Its soil is not on D-802 yet.
- **The deck is a first sizing.** How its feet stand on the shell through the blanket, how robots set it, its edges, and dust in the gap are open (OI-601). Setting it is not in the build days yet.
- **Whether a 4 m wall of bags stands** is still open (OI-589).
- The 3D walkthrough still shows the old bed and no deck.
- One model by one author. A structural engineer and a second look are needed.

## Next

- Add a pressed and a free blanket to the blanket test in vacuum (TP-33).
- Put the deck and the beds into the 3D walkthrough.
- Openings in the shell and their frames (OI-598).
