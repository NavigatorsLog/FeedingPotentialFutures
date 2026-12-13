# Tray root-zone specification, version 1 (E-400, OI-529)

AI safety gate not yet passed; human review required (DR-25).

Navigator's Log R&D · Mars to Table / Feeding Potential Futures · 2026-12-13 · Decision DR-133 · Frozen run: FROZEN_E400.txt

Choices marked [CL] were made by Claude, not Christopher.

## In plain language
- Every crop now has a written root zone that fits the 0.55 × 0.60 m tray.
- Five crops (wheat, white potato, sweet potato, peanut, lettuce) copy a method that NASA or Tuskegee grew to harvest. Three (dry bean, kale, pepper) rest on weaker evidence and need a grow test.
- The potato tray is heavy: at least 18 kg before counting stems and roots, so it probably goes over the 20 kg limit at harvest.
- The big finding: thin-film trays hold very little water, about 9 to 13 L per m2 with the tank, not the 50 L the freeze models assumed. With the real water, a powerless module on the Moon cools to 5 °C in about 22 to 90 hours, not the 100 hours needed, and on Mars in under 2 hours. The drawings (Rev FJ) now say this, and a new hold (HOLD 166, OI-530) asks how to get the warmth back.

## 1. What the tray is
| Item | Value | Source |
|---|---|---|
| Footprint | 0.55 × 0.60 m (0.33 m2) | E-132 |
| Loaded limit | 20 kg | D-415, OI-335 |
| Hatch | passes 0.56 m | E-139 |
| Flow per channel | 1 L/min (0.5 at planting, 2 at most) | SRC-190 |
| Channel slope | 2% (12 mm fall over 0.6 m) | SRC-190 (1% is not enough for channels) |
| Tray body | 2.0 kg planning value, 1 to 3 kg band [CL] | none recorded; open (OI-533) |
| Wall and gap allowance | 0.01 m [CL] | |

## 2. Root zone by crop
| Crop | Method | Channels per tray | Depth | Plants per tray | Plants per m2 | Trays | Evidence |
|---|---|---|---|---|---|---|---|
| Wheat | Flat-tray nutrient film, covered | 1 (0.53 m wide) | 0.10 m | 264 | 800 | 486 | Direct: BPC wheat, 800 seeds per m2 (SRC-185) |
| White potato | Nutrient film over 2.5 cm arcillite under a light-tight cover | 1 (0.53 m) | 0.10 m | 1 | 3.0 | 223 | Direct: Wheeler, 0.2 to 0.4 m2 per plant; film over 2 to 3 cm media (SRC-181, SRC-182) |
| Sweet potato | Channel nutrient film | 2 × 0.15 m | 0.15 m | 4 (0.25 m apart) | 12.1 | 166 | Direct: Tuskegee channels 5 to 15 cm deep, spacing 13 to 38 cm (SRC-183) |
| Peanut | Channel nutrient film | 3 × 0.15 m | 0.15 m | 6 (0.30 m apart) | 18.2 | 91 | Direct: Tuskegee 0.15 × 0.15 m channels, 0.045 m2 per plant (SRC-184) |
| Dry bean | Flat-tray nutrient film | 1 (0.53 m) | 0.10 m | 20 | 60.6 | 73 | Partial: density from a perlite trial; film culture to dry seed shown only for soybean (SRC-189) |
| Kale | Flat-tray nutrient film | 1 (0.53 m) | 0.10 m | 6 | 18.2 | 18 | Partial: film culture shown only for young kale; density outside that band (SRC-188) |
| Pepper | Channel nutrient film | 1 × 0.15 m | 0.15 m | 1 | 3.0 | 14 | Partial: grown to fruit by film culture; density from a container trial (SRC-187) |
| Lettuce | Flat-tray nutrient film, covered | 1 (0.53 m) | 0.10 m | 8 | 24.2 | 9 | Direct: BPC lettuce, six plants per 0.25 m2 tray to 28 days (SRC-186) |

Totals: 1,080 trays (356.4 m2 of tray for 355.3 m2 of crop), 1,428 channels. Plants per tray, channel counts and spacings inside the source ranges are Claude's choices [CL].

Potato is the one crop that must not sit in standing solution: tubers barely formed in solution or mist culture, and grew well only under a thin film over a thin media layer (SRC-182). The decoy run (potato in 5 cm of standing solution) was rejected on that ground even though its water would have helped the freeze hold.

## 3. Film, flow and pumping
- **Film depth** (laminar film, SRC-192) at 1 L/min and 2% slope:

  | Gravity | Flat tray | 0.15 m channel |
  |---|---|---|
  | Earth | 0.8 mm | 1.2 mm |
  | Mars | 1.1 mm | 1.6 mm |
  | Moon | 1.4 mm | 2.1 mm |

  At 1% slope the films are about a quarter deeper. Low gravity thickens the film; it does not stop it draining.
- **Circulation:** about 5.2 to 5.9 L/s per room at 1 L/min per channel. At a 50 kPa head and 50% pump efficiency [CL] that takes 0.5 to 0.6 kW, inside the 2.14 kW P-NS duty of E-386. Even at 100 kPa it takes about 1.2 kW.

## 4. Mass of a loaded tray (lower bound)
Tray body, wet media, film water at the worst case, and the edible crop at harvest. Stems, leaves, roots and water held in the root mat are not included, so the real mass is higher.

| Crop | Lower bound (kg) | With a 3 kg tray body (kg) |
|---|---|---|
| White potato | 18.1 | 19.1 |
| Kale | 6.4 | 7.4 |
| Sweet potato | 5.7 | 6.7 |
| Lettuce | 3.9 | 4.9 |
| Wheat | 3.4 | 4.4 |
| Peanut | 3.1 | 4.1 |
| Dry bean | 3.0 | 4.0 |
| Pepper | 2.7 | 3.7 |

The potato tray is flagged (over 16 kg before its haulm and roots). Its wet arcillite alone is 8.5 to 11 kg. Ways out, for decision later (OI-531): a thinner media layer (2 cm, the low end of the source), harvesting potato trays in two lifts, or a higher tray limit for potato trays only.

## 5. Water held, and why it matters
| Where | L per lit m2 |
|---|---|
| Trays (film, plus potato media water) | 2.6 to 5.5 |
| Trays plus the full 595 L tank, per room | 9.3 to 13.2 |
| Assumed by E-064 and E-068 (BioSim, C-268) | 50 |

OI-88 had already asked whether 50 L/m2 was right; this answers it. The freeze model on the current room (E-376) was rerun with only the water changed:

| Result | With 50 L/m2 | With the specified trays |
|---|---|---|
| Moon, no power, insulation only | 105 to 316 h (passes 100 h) | 22 to 90 h (fails 100 h) |
| Mars, no power, 50 mm aerogel | 6.7 h | 1.4 to 1.9 h |
| Shell loss allowed for a 100 h hold | 1.6 W/m2 | 0.3 to 0.5 W/m2 |
| Tray-water bridge for the emergency heat sink (E-064) | 2.5 h | 0.5 to 0.7 h |

The Moon freeze hold moves from pass to fail. Under DR-116 the drawings were redone (Rev FJ): D-400's freeze note and D-330's heat-sink note now carry these values, and HOLD 166 (OI-530) asks how to restore the warmth. Options for that decision (not taken here):
- **Add water as thermal mass:** about 37 to 41 L per m2 more, about 12.5 to 14 t over 340 m2. Heavy, but it doubles as a water reserve.
- **Better insulation or a small powered keep-warm duty:** keeps the mass down but leans on the batteries or the power-free heater (D-340).
- **Accept short holds** and rely on the power-free heater, with its own proof (OI-138).

## 6. Still open
- OI-530 (HOLD 166): module thermal mass for the unpowered freeze hold.
- OI-531: potato tray mass at harvest.
- OI-532: dry bean, kale and pepper need a direct source or a grow test of this root zone; kale's density needs a basis.
- OI-533: the tier clearance for 0.10 to 0.15 m deep trays, and the tray body mass, are not on record.

## 7. For TP-29
The lettuce shakedown can now be built to this sheet: flat-tray film culture, 8 plants per tray, 1 L/min, 2% slope, 10 cm deep covered trays. Under amendment 1 (A4) it counts as a real round only if this specification does not change after it.

## Sources
- SRC-181 Wheeler et al. 1990, Potato growth and yield using nutrient film technique, American Potato Journal 67:177-187.
- SRC-182 Wheeler and Tibbitts, potato culture systems for CELSS, NASA NTRS 19950005536.
- SRC-183 Morris et al. 1991, channel size and sweet potato, NTRS 19910018752; Mortley et al. 1991, plant spacing of hydroponic sweet potato.
- SRC-184 Mortley et al., peanut by nutrient film technique (0.15 × 0.15 × 1.2 m channels); HortScience 35(1):46.
- SRC-185 Wheeler et al. 1990, NASA TM 103494, Biomass Production Chamber early tests (wheat).
- SRC-186 Wheeler et al. 1994, lettuce in the Biomass Production Chamber, J. Amer. Soc. Hort. Sci. 119(3):610.
- SRC-187 'Friariello' pepper in nutrient film technique, Horticultural Science 2017; Jovicich et al. 2004, HortTechnology 14(4):507.
- SRC-188 Noboa et al. 2022, hydroponic kale spacing, Australian Journal of Crop Science 16(5):596.
- SRC-189 García-Esteva et al. 2003, bean in a hydroponic system and soil; Wheeler et al., NASA Biomass Production Chamber testbed (soybean), NTRS 20040089951.
- SRC-190 Oregon State Extension EM 9457 (2025); Morgan, NFT production of lettuce; University of Saskatchewan hydroponic leafy greens guide.
- SRC-191 Steinberg et al. 2005, baked ceramic aggregates, J. Amer. Soc. Hort. Sci. 130(5):767.
- SRC-192 Bird, Stewart and Lightfoot, Transport Phenomena, laminar falling film.
