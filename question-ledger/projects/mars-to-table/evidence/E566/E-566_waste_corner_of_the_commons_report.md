# E-566: the waste corner of the commons, with everything in it and room to work
2027-01-01. Rev GX, new sheet D-428. AI safety gate not yet passed; human review required (DR-25). [CL] = Claude's choice.

![Before and now](E566_waste_corner_before_after.png)

> **Correction, 2027-01-02 (E-567).** The reach test of this experiment looked for a free spot to stand, not for a way to it. Put right, 2 of its 48 places failed: the shut-off XV-W-C1 and the explosion stop ESS-C1-01. Both were put right in Rev GY, and all 48 pass now. The way to the breathing sets, which the refuge's CO2 kit had blocked since this experiment, is free again.

## In short
- I wanted to work out what holds the pipes and cables of the commons. First I checked whether everything that the drawings name is in the 3D model. **Half of it was not:** 50 of 106 machines, pipes and valves were missing.
- What was there could not have been used. The nitrifier, a tank 0.73 m wide, stood 1 cm before the door of the burner. Nobody could have got to the digester.
- Now everything is there, and each machine has a free place before it. A short woman and a tall man reach all 48 places that need a hand: from the floor, on their knees, or from a step of at most 1.2 m.
- Two faults turned up on the way, and both are older than today:
  - **The relief valves of the growth rooms ended in the soil.** In G2 and G4 the heads were 5 cm deep on Mars and 20 cm on the Moon. They are 0.73 m longer now.
  - **The floor under this corner was worked out without the nitrifier and the burner** (E-537). With them it fails on the Earth twin: 255 MPa where 241 is the limit. Wider beams and one more post bring it to 234.
- **The new work place had no escape light,** and the test of that light had passed: the place was on no way out, so the test never looked. Two lamps hang there now, 105 in the whole base.
- No sheet had a pump for the digestate, the press water or the plant food won back. There are three small ones now.

## What this corner does
Stems, roots and scraps go into the digester. Microbes break them down and give off gas that burns. A press squeezes what is left. The cake is burned with the gas. The water goes to the nitrifier, where bacteria turn ammonia into plant food, and then dissolves the ash. After two filters and a test it goes back to the crops.

## How it was judged
Rules, sizes and sources were written down and hashed before the list was judged (`prereg_E566.md`, `inputs_E566.json`, 18:08).

| Rule | Result |
|---|---|
| Everything on the sheets is in the model | 50 of 106 missing before, none now |
| Free place of 0.69 x 0.69 m before each machine, way of 0.66 m to it | none of 3 before, 7 of 7 now |
| Hands reach what they need to | 19 of 49 places out of reach at first, 0 of 48 now |
| 10 mm free of everything else | 267 shapes, no touch that is not a joint |
| Air round the digester changes 12 times an hour | 22 |
| All gas leaking out makes at most 1.1% methane | 0.9% |
| Flame arrestor at most 1.27 m of pipe from the burner | 0.94 m |
| Each relief has its own line, shut-off and a head above the soil | five lines, 31 cm or more above it |
| 42.4 m3 of food still fit | 43.5 m3 |
| Escape light in the commons, the new corner included | least 2.2 lux, 0.65 with one lamp dead (1.1 and 0.55 asked) |
| Floor | holds on Moon, Mars and the Earth twin with the new beams |

**Three layouts** were compared. Everything in the old space: no place found in 30,000 tries. A longer corner: passes with 1.10 m more. The two tanks under the floor: passes with 0.35 m more. The rule said to take the first that passes, so it is the longer corner. One food rack and 1.1 m of another made room. Their food is in the cellar's back row, which now goes on to stair B.

**Planted faults,** all caught: a tag dropped from the list, the nitrifier before the burner's door, a relief that ends in the room, and the arrestor at the start of the old pipe (3.1 m from the flame).

## What I expected
1. At least 12 machines missing: right.
2. The old space fails, the longer corner passes with 0.9 to 1.3 m: right.
3. 3 to 5 m3 of air in the digester's box: wrong, 2.7.
4. The flame arrestor has to move: right.
5. 0.5 to 1.0 t: wrong, 1.05 to 1.57 t with water.
6. The floor holds on Moon and Mars, the Earth twin needs something more: right.

## What went wrong
- **Two results went from fail to pass because I corrected something.** I had counted too much gas for a bigger crop (1.11% methane where 1.10% is allowed; with the right number 0.93%). And my reach program did not know that people can kneel, so low things failed. Both are named in the amendments.
- The first list of allowed touches was filled from the run itself. That proves nothing. I wrote it again by hand, with a reason for each pair. By then I had seen that the scrubber touched a hoop of the digester.
- I had not asked for light when I drew the new work place. By my own sum parts of it were black with the power off. New places where people work go on the list of ways in the same release from now on. The sign test then showed that nobody in the corner saw a way-out sign. One hangs at its mouth now.
- Drains from the corridor came down in the middle of the new work place. They come down at the wall now.

## What to know before building
- At the highest sulfide level on D-501 a full leak makes 45 ppm of hydrogen sulfide in the box. That is poisonous. Open the door only after a gas test. A sign says so.
- If all heat of the burner goes into the exhaust, it gets about 110 K warmer than the room. Most small fans do not stand that, and a catalyst works only when it is hot. Blowers for hot gas of this size are sold. Fan and catalyst need a maker's word (OI-651).
- Press and fan have sizes from makers. Scrubber, catalyst, sorbent, arrestors, hopper and pumps are planning values.
- It is a 3D model. Nobody has worked in this corner.

## Next
Cables of the commons, with its 40 sensors and its switch gear, which are not in the model yet. Then what holds its pipes, ducts and cables (OI-642).

## Records
E-566, C-525, DR-245, OI-651 (new), OI-642 (narrower), SRC-525 to SRC-529, HOLD 209. Sheets: D-428 new; D-418, D-500, D-501, D-513, D-514 changed. Mass register v1.28, line M-72: the Moon base about 252 to 314 t, the Mars base about 263 to 334 t.
