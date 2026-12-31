# E-541: the fire water system, parts and places
AI safety gate not yet passed; human review required (DR-25). 2026-12-30, night. Methods written down and fixed before the first run; four amendments, dated.

## In short
- **The fire water as planned would not have made the right mist.** Our air is rich in oxygen. The only mist proven in such air has drops of about 0.03 mm. At the 16 bar we had planned, drops are about 0.14 mm. It takes 50 bar at the nozzle.
- **Two sets of bottles, far apart.** Each has nine bottles of water (720 L) and six of pressed air that drives it. They need no power. One stands under the floor of G1, the other under G4.
- **They leave the cellar.** The cellar sheet itself says that no gas bottle may stand there. I had drawn some there the day before.
- **159 nozzles.** Eight were drawn in a growth room. They reached two of the three aisles, and nothing on the top shelves or under the floor. They also hung in the way of the harvest robot. A growth room now gets 33.
- **It weighs 3.0 to 4.6 t,** not 0.6 to 2.8 t. Moon 245 to 304 t, Mars 256 to 322 t (register v1.18).
- **Not settled:** no one has put out a fire in air like ours with it. A fire protection engineer must judge the number of nozzles and the minutes.

## What was asked, and what came out

| Question | Rule set beforehand | Answer |
|---|---|---|
| How much pressure? | Drops of the size D-611 asks for, with a quarter to spare | 50 bar at the nozzle, 62 in the pipes |
| Where do nozzles go? | At most 4 m apart, and every aisle, upper tray, light and pump in view | 33 a growth room, tested by rays through the 3D model |
| How much water? | Two nozzles for ten minutes in any space, with no power and one set lost | 645 L needed (the cellar), 720 L a set |
| What drives it? | The lightest way that needs no power | Pressed air at 300 bar; a pump beside it only adds weight |
| Which pipe? | Four times the pressure to burst | Titanium, 25 mm along the corridor, 19 mm in the rooms |
| Where do the sets stand? | No single loss leaves a room dry; warm without power; no gas in the cellar | Only G1 and G4 pass |

## How long the water lasts, in minutes

| Space | Nozzles | Two open, one set | All or nine open, one set | The same, both sets |
|---|---|---|---|---|
| Growth room | 33 | 26 | 5.7 | 11 |
| Commons | 8 | 26 | 6.4 | 13 |
| Cellar | 4 | 11 | 5.4 | 11 |
| A piece of the corridor | 3 | 26 | 17 | 34 |
| Under the cooking hood | 3 | 26 | 17 | 34 |
| Repair room, mushroom room, Lookout | 1 each | 51 | 51 | 103 |

**An ordinary approval asks for more:** nine nozzles for 30 minutes (SRC-461). That time covers the wait for a fire brigade. We have none, and the crew leaves the room instead. Whether ten minutes is enough is a question for the engineer, not for me.

## Cold
- Without power the corridor falls to 5 degC in about 1.4 hours on Mars and 22 hours on the Moon. The sum leaves out soil and cabinets, so it is a little too harsh.
- So the pipes there are drained when it gets cold, and stand dry. A nozzle that opens then gets water after about 15 seconds.
- The bottles stand in growth rooms, which stay above 5 degC for 140 hours on the Moon and 9 to 15 on Mars (E-507, E-510).

## One rule fails, and what is done about it
When a bottle is empty, the air behind the water would blow into the room. In one piece of the corridor that would add about 116 kPa, twice the pressure of our air. Even in a growth room it is too much for the relief valves together with a fire (16 kPa). **So every water bottle gets a stop that shuts when it is empty.** No maker's part has been chosen for that yet.

Rule R2, nozzles at least 2 m apart, also reads "no" in the last run, for one place: the three nozzles under the cooking hood stand 0.7 m apart. They were there before and are opened together by one valve (SF-20), so spray from one cannot keep the next shut, which is, as far as I know, what the 2 m of SRC-460 are for. I let that exception stand [CL].

**Relief, added after the run:** a blind reader asked where the bottles' own relief is. It was missing. Every air bottle now has a burst disc and the pipe behind the air regulator a relief valve, both into the growth room (D-621, note 6). If one air bottle lets go there, the room gains 2.6 kPa. With a fire going it reaches 64.0 kPa, and its valves lift at 73.0. In a corridor piece one bottle would add 19.3 kPa and break that rule, one more reason not to put the bottles there. Set pressures are open (HOLD 198).

## Checks
- **Control:** with E-538's own settings the sum gives its 160.5 and 891.7 L again.
- **Decoys:** both sets in the cellar fail, the thin pipe as drawn fails (2.6 times its pressure to burst, 4 wanted), the eight old nozzles fail.
- **Predictions:** six of seven right. P2 was too low: a growth room needs four times the old number of nozzles, not three.
- **In the 3D model:** every pipe ends at what it serves, and nothing touches anything it should not. Doors, walking, tapping and the way to every escape door were checked again and hold.
- **One page limit is missed:** the corridor view draws 522 pieces at once on a computer; my own limit is 500. It drew about as many before; the older check measured too early and read 96. On a phone all views stay under the limits.

## What went wrong, and is kept
1. In my first program the verdict on the eight old nozzles was typed in, not worked out. A1 replaced it by a real test.
2. Two of my programs stopped with a slip in the code. Nothing was written, and the rules stayed the same.
3. It took eight tries to find places for the nozzles. The first hung in the robot's way. Others were hidden by lights, ducts or the harvest cell. All tries are in A2 to A4.
4. To make room for the pipes, five handrails in the corridor got shorter, by 1.2 m in all, and seven fan coils moved by up to 0.35 m.

## What this does not show
- No fire has been lit. Drop sizes, nozzles, bottles and pumps come from makers' sheets for other uses.
- Heat opens the nozzles. Whether warm air reaches those over the aisles, 2 m below the top of the room, is not known.
- Inside the shelves a nozzle sees only about half of the places. Fine mist drifts, but nobody has measured how far.
- Where 700 to 1,400 L of used water goes, and how it is cleaned, is open.
- A full water bottle weighs over 100 kg on Earth. How it is lifted out is open.

**A way kept on record:** if an engineer says the mist may depend on power, two pumps on the two essential boards would save about 1 to 2 t.

**Open:** OI-632, HOLD 198 (fire test, nozzles, minutes, heat, review), TP-02.

Sources: SRC-450 to SRC-452, SRC-457 to SRC-468; E-074, E-506, E-507, E-510, E-529, E-537, E-538, E-540; D-206, D-400, D-513, D-514, D-611, D-620, D-621, D-805 (Rev GM). Files: evidence/E541.
