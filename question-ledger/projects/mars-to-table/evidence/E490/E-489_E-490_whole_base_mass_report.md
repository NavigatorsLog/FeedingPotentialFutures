# E-489 and E-490: what the base really weighs, and the last sizes from the drawing review

Date 2026-12-29. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Desk work, no hardware. Not for construction.

## Plain-language summary

- **The base is heavier than we said.** The Moon base comes to 224 to 252 t, not 207 to 209. That is 8 to 21% more. The Mars base comes to 243 to 281 t, not 216 to 217. That is 13 to 29% more.
- **Nothing on the drawings got bigger. The old total had left things out.** It was built in November and added to one step at a time. Nobody had gone back and checked it against the drawings. I went through all 159 kinds of tagged equipment on the sheets, then the things with no tag, and gave each one a home.
- **The biggest thing left out on Mars is the insulation around the rooms:** 11 to 20 t. It has no tag on the drawings, so my first check could not see it.
- **8 to 21 t of the extra is water and air.** If they can be made on site, that part need not be flown.
- **Most of the rest is five things:** the emergency cooling loop, the second way out, the food reserve, the panels that hold the freeze water and, on Mars, the power-free heater.
- **The allowance for the structure still holds, but most of what is in it was never sized.** We set aside 52 t for shells, floors, hatches, passages and rack frames together. The shells take 39 to 48 t. That leaves 4 to 13 t for all the rest. The doors are about 84 kg each.
- **Some things are in no total yet,** such as breathing sets, sensors, shutoff valves and the Lookout window. They are listed, not guessed. The real total is higher again.
- **The last three open sizes from the December drawing review are settled:** the nutrient tanks and pumps, where the kitchen's condensate goes, and the cables that feed the safety systems.
- **I also found a wrong number in our freeze sums.** Three runs had given every growth room the reserve tank's water. The rooms are still safe: an unpowered room on the Moon stays above 5 C for 108 to 114 hours, not 117 to 122. The goal is 100.

These totals are equivalent masses: the launch mass plus a charge for the power, heat, room and crew time each thing needs. That is NASA's usual way to compare designs.

## The whole-base total (E-489)

| | Moon (t) | Mars (t) |
|---|---|---|
| Published before (E-241, 3 December) | 207.0 to 208.6 | 215.7 to 217.3 |
| Left out until now | 17.5 to 43.0 | 27.6 to 63.7 |
| **Total now** | **224.5 to 251.6** | **243.3 to 281.0** |
| Of the addition, water and air | 7.6 to 21.2 | 7.6 to 21.2 |

What had been left out:

| Line | Moon (t) | Mars (t) | Why the range |
|---|---|---|---|
| Crop and freeze water beyond NASA's allowance | 4.4 to 17.5 | 4.4 to 17.5 | NASA's figure for growing crops already holds 36.8 kg per m2 for roots, water and nutrients. The low end takes that off |
| Insulation around the shells | 1.7 to 2.9 | 11.5 to 20.0 | Low: the four growth rooms. High: every shell and the second connector. Mars uses 50 mm of aerogel, the Moon a thin foil blanket |
| Panels and light loop for the freeze water | 0.6 to 3.0 | 0.6 to 3.0 | Film bags or solid plastic panels |
| Reserve water and its tank | 0.7 | 0.7 | |
| Emergency cooling loop, main part | 2.2 to 4.6 | 2.2 to 4.6 | Radiator weight per m2 |
| Second connector and segment hatches | 3.6 to 6.2 | 3.6 to 6.2 | Charge for room volume. The low end leaves out 0.9 t of hatches, which the structure allowance may already hold |
| First fill of air | 2.6 to 3.1 | 2.6 to 3.1 | Two cabin pressures |
| Food reserve of 2.5 t (1.08 was counted) | 1.4 | 1.4 | |
| Four more rack bays in each room | 0.2 to 0.4 | 0.2 to 0.4 | A band around a guess [CL] |
| Electrical hardware on today's plan | 0.4 | 0.4 | |
| Larger CO2 store and dryer | 0.1 to 0.3 | 0.1 to 0.3 | |
| Power-free heater | 0.2 | 2.4 to 6.6 | On Mars its gas tanks are composite (low) or steel (high) |
| Robots as drawn | -0.7 to 2.2 | -2.5 to -0.5 | On Mars the drawn robots are lighter than the ones counted |

**How the rules came out**

- **R1, everything has a home: PASS as written, but the rule was too narrow.** It only looked at tagged equipment. A second pass through the text of every sheet found the insulation, and a few smaller things with no mass. Of the 159 tagged kinds, 77 were already counted, 9 belong to others, 11 are only on the Earth twin and 9 are labels. 20 were missing and have a worked-out mass. 33 were missing and are in no total.
- **R2, is it material: YES,** by a wide margin. The old totals are struck.
- **R4, does the structure allowance still have room for floors and hatches: PASS.** Shells take 38.8 to 48.0 t of 52.0 t, which leaves 4.0 to 13.2 t.
- **My predictions:** one of three was right. I expected R1 to need a second try, and it passed on the first. R2 was material, as I expected. I expected R4 to fail, and it passes.

**What is in no total yet:** breathing sets (one weighs about 14 kg), hoods, extinguishers, mist and refuge kits; sensors, controllers and the safety boards; safety shutoff valves; the Lookout window; trace heating; the Moon dust lock; soil-bag cloth; ground supports; the crane and the lander's offloading gear; floors, floor beams and rack frames; the inside liner; ducts and pipes; cable trays; furniture and hand tools.

**What went wrong on the way**

- The first run failed its control. I had checked the register file against the totals of E-241, but the file still held the slightly older range of E-239. That slip in the file is now corrected in version 1.8.
- E-490 then showed that my water line used a tank that is not on the drawings. I summed the water again from its parts. That moved the low end down 1.4 t and the high end 0.2 t. Both sets of results are kept.
- **My first runs said the structure allowance was used up. That was wrong.** I had weighed the shells of the old rooms, which were 3.9 m longer. The mistake agreed with what I had predicted, so I did not look twice. Note 3 on sheet D-400 gave it away. A new control now checks the sum against an older run, and the shells use today's length.
- The second connector's line held 0.9 t of hatches that the structure allowance is meant to cover. They are now out of the low end.
- **The insulation nearly stayed out.** I found it only when a ledger question asked whether insulation is in the mass, just before release.
- **I said some things had no mass on record without searching the record.** Blind readers found two that do: the diggers, 66 kg each, and the breathing sets, about 14 kg each. I then searched for every kind and found three more part-masses. No total changes, because nobody has worked out how many of each there are, and the diggers build the base and are not part of the food system. The wording is corrected everywhere.
- The times written in the two preregistrations are wrong. I typed them without looking at a clock. The files' own times show the rules came before the results (time_note.md in each folder).
- An earlier note (OI-535) said to add 15.2 to 17.8 t for the freeze water. Part of that was already inside NASA's allowance, so adding it all would have counted it twice.

## The last three sizes (E-490)

**Nutrient tanks and pumps (HOLD 183).** Every room gets the same tank: 0.80 m3, normally about a third full (256 to 278 L). That keeps two hours of daytime use in hand, and leaves room for everything that drains back when the pumps stop.

| | G1 | G2 | G3 | G4 |
|---|---|---|---|---|
| Two hours of daytime use (L) | 54 | 41 | 148 | 176 |
| Drains back when pumps stop (L) | 432 | 431 | 458 | 443 |
| Pump flow (L/s) | 4.4 | 8.3 | 6.6 | 4.5 |
| Pump power (kW) | 0.4 to 0.9 | 0.8 to 1.7 | 0.7 to 1.3 | 0.5 to 0.9 |
| Hours above 5 C with no power, Moon | 108 to 109 | 111 | 114 | 112 to 113 |

Condensate tanks are 0.12 m3 a room. The recovered-nutrient tank is 0.19 m3, three days' worth. All pumps fit the 2.14 kW already allowed.

The single level for all four rooms is a choice I made after seeing the results, not a tested prediction.

**The kitchen's condensate (HOLD 182).** Up to 10 kg an hour while cooking and eating, and up to 83 kg a day. It drains through an air gap into the kitchen's wastewater tank and goes to the habitat to be cleaned. It does not go to the crops, because it can carry grease and detergent. The cooling coil must carry 17.1 kW at the peak, 0.8 more than before, for the moisture people breathe out.

**Cables for the safety systems (HOLD 184).** The emergency pumps, the two safety boards and the battery breakers now have loads, cables and breakers on D-205. All six lines pass the same rules as every other cable. The safety boards' own load is still a planning value (HOLD 22).

**The wrong tank in the freeze sums.** E-400, E-401 and E-486 gave each room 595 L and cited sheet D-301. That sheet gives 595 L for the reserve tank in the corridor. The nutrient tanks had no size on any sheet. Even with those tanks empty every room holds 101.6 hours or more, so no room was ever unsafe on paper. On Mars the hold is 7.0 to 7.3 hours instead of 7.5 to 7.8, and the power-free heater is still the answer there.

## Drawings: Rev FX

Nine sheets change: D-200, D-205, D-210, D-300, D-301, D-400, D-501, D-610 and D-801. Holds 182, 183 and 184 are resolved. A script checks ten points. All ten pass on Rev FX and all ten fail on Rev FW.

## What this does not show

- It is a desk sum. Many lines are ranges from other desk sums, and no vendor or structural engineer has looked at it.
- The low and high ends add every low and every high together. The truth is unlikely to sit at either end.
- Equivalent mass is not launch mass. It is for comparing designs, not for booking landers.
- One look only. The old register had a second, independent look at its base. These additions have not.

## Next

- Size floors, floor beams, door frames, passages and rack frames, so real numbers can replace the structure allowance (OI-598).
- Ask whether 50 mm of aerogel is the best choice on Mars now that its full weight is known. Thinner insulation with a bigger heater, or soil doing part of the job, could be lighter (OI-600).
- Count and weigh the 33 kinds of equipment that are in no total, and the few things with no tag (OI-599).
- A second, independent look at the new lines.
