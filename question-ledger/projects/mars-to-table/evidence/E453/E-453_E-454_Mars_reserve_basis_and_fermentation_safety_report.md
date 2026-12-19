# E-453 and E-454: what the Mars food reserve must cover (OI-281); fermentation safety, alcohol and cabin air

Date 2026-12-18. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Basis: DR-173 (collapse reserve on top, Moon and Mars, confirmed by Christopher).

## Plain-language summary

- **On Mars no food flight can come, and the crew can't leave early.** So the reserve has to last until the planned departure, about 514 days after landing.
- **Covering one reactor out, or losing a whole crop, takes about 1.1 to 1.6 t of Earth food.** The 2.0 t already used on the Moon covers both, with room to spare.
- **Covering two reactors out to departure takes about 3.5 to 4.1 t.** One reactor left takes 5.9 to 6.9 t, and none left takes 7.6 to 8.0 t. Those last two are too heavy to be the answer. They are power-design problems: the base needs power that can't fail that badly, or can be repaired.
- **The collapse reserve (0.50 t) goes on top of whichever you choose** (DR-173).
- **A reserve sent ahead of the crew would be about 4.3 years old at departure.** That is past our 3-year shelf-life rule (DR-36) and near NASA's 5-year target, which NASA says has never been achieved.
- **Salt fermentation is safe if the brine's pH falls below 4.6 within a week.** Measure it with a calibrated meter and log it, about 9 checks per batch in the first week. A batch that misses is thrown out.
- **Vinegar must be made in a closed vessel.** An open crock could give off about 3.7 g of alcohol vapour a day, almost four times what the ISS allows its water recycler. A closed vessel gives off 0 to 0.4 g a day.
- **The in-between liquid is about 5 to 10% alcohol, like beer or wine.** Whether crew may drink it is your call. The ISS bans alcohol, mainly to protect its water recycling.

## What was frozen (FROZEN_E453.txt, before the run)

- prereg_E453.md, inputs_E453.json (every value carries its source text, DR-136: PASS), run_E453.py.
- **Instrument:** the E-220 day-by-day food model, copied unchanged, run with the Mars light levels from E-216.
- **Independent unit:** one failure case starting on day 0 after landing.

## Controls (after amendment A1)

- **First run:** three checks FAILED, all because I coded the checks wrongly; the model was not at fault. The original results are kept.
  - C1: my series was 600 days long, too short to reach 892.
  - C2 and D1: I tested a sum for exactly zero; it came to 1.1e-12 kg.
- **Amendment A1:** disclosed in amendment_A1_E453.md. No result changed.

| Check | Result |
|---|---|
| C1: 2.0 t reproduces E-220's Mars days (892, 314, 206, 185) | Pass |
| C2: full power needs no reserve | Pass |
| C3: none left matches the hand figure (514 d x 15 x 1.8 kg x 54.5%) | Pass (7,562 kg both) |
| D1 (decoy): losing a crop that isn't grown needs nothing | Pass |
| E-454: 46.07 g ethanol per 60.05 g acid; closed vessel releases nothing | Pass |

## E-453 results: reserve needed to reach departure (failure on landing day)

**Reading the ranges:**
- "Day by day" counts the crops already growing, which still give part of a harvest (robots paused to robots on).
- "Floor" assumes yield falls at once.
- The last column adds 30 days. That 30-day margin is not yet justified (OI-426).

| Case | Day by day | Floor | +30 days |
|---|---|---|---|
| One unit out | 1.10 to 1.32 t | 1.22 t | 1.17 to 1.41 t |
| Two out | 3.51 to 3.73 t | 3.88 t | 3.74 to 4.11 t |
| One left | 5.92 to 6.14 t | 6.55 t | 6.30 to 6.93 t |
| None left (crops die in darkness) | not valid | 7.56 t | 8.00 t |
| Wheat lost (also stops mushrooms), full power | 0.43 t | | 0.43 t |
| Wheat lost with one unit out | 1.49 t | | 1.56 t |

**Days covered by existing reserve sizes:**

| Reserve | One out | Two out | One left | None left |
|---|---|---|---|---|
| 2.0 t (DR-36) | whole stay | 314 d | 206 d | 135 d |
| 0.6 t (DR-17) | 302 d | 128 d | 95 d | 40 d |

**Other results:**
- **One unit left starting mid-stay (day 257):** 2.64 to 3.27 t to departure.
- **Rule P:** one left and none left need more than 4.0 t, so they are reported as power-design problems, not reserve sizes.
- **Reserve age at departure:**
  - sent one opportunity ahead (780 + 275 + 514 d): 4.3 years;
  - flown with the crew: 2.2 years.
  - DR-36 requires at least 3 years of documented shelf life.
  - NASA plans for up to 5 years to fit cargo pre-positioning (SRC-305, SRC-306) but notes there is no precedent for it.
  - NASA's reference mission sends part of each mission's assets one opportunity ahead, and verifies them before the crew launches (SRC-304). That fits DR-165's rule of no crew to an unknown food system.
- **Predictions:**
  - P1 (two out 2.5 to 3.5 t): wrong, it is 3.51 to 3.73 t.
  - P2 (one left over 4.0 t): right.
  - P3 (2.0 t falls short of departure in every case worse than one out): right.

### Options for OI-281 (your decision)

| Option | Covers to departure | Mass without collapse reserve | With collapse reserve on top |
|---|---|---|---|
| M4: keep 2.0 t (Moon figure) | One unit out, and the worst crop loss with one unit out, with 0.4 to 0.5 t to spare; two out lasts 314 d | 2.0 t | 2.5 t |
| M3: size to one out plus worst crop loss | Same as M4 with no spare | 1.49 to 1.56 t | 2.0 to 2.1 t |
| M2: cover two out | Two out (and everything lighter) | 3.51 to 4.11 t | 4.0 to 4.6 t |
| M1: cover one left | One left | 5.92 to 6.93 t | 6.4 to 7.4 t |

**Recommendation [CL]: M4.**
- It keeps 2.0 t, the same as the Moon, with the 0.50 t collapse reserve on top, so 2.5 t in all.
- It covers every case short of losing two reactors, all the way to departure.
- Two or more reactors out becomes a Mars power requirement instead of extra food. It is tracked as new OI-556:
  - enough reactor redundancy or repair capability that two units can't stay down for more than about 314 days;
  - otherwise, M2's extra 1.5 to 2.1 t.
- The closed vinegar vessel is tracked separately as new OI-557.
- I'd send the reserve with the crew, not ahead, unless foods with a documented 4.3-year shelf life are found.

## E-454 results

### F1: salt fermentation safety rule (from SRC-312 and SRC-313)

- **Salt:** 2.0 to 2.5% by weight, iodine-free.
- **Temperature:** 18 to 23 C.
- **Safety check:** the brine's pH must fall below 4.6. That is the one point that controls safety: below it, botulism spores can't grow, and the acid also deals with E. coli O157:H7 (the most acid-tolerant germ of concern), Salmonella and Listeria.
- **Checks:** every 12 hours for the first 2 days, then daily to day 7 (9 checks). Use a calibrated meter and log every reading.
- **Discard rule [CL, from SRC-312's "within a week"]:** a batch that hasn't reached pH below 4.6 within 7 days is thrown out.
- **Imports:** the meter, calibration buffers and salt.
- **Not yet counted:**
  - crew time for the checks;
  - the CO2 and small amounts of alcohol some fermenting bacteria give off.

### A1: vinegar vapours and cabin air

E-452's weekly 34 g of acid needs about 26 g of alcohol in theory.

| Vessel | Alcohol released | Acetic acid released | Verdict (rule: at most 0.5 g/day) |
|---|---|---|---|
| Closed, gas recycled (SRC-309) | 0 g/day | 0 g/day | ADOPT |
| Submerged, 5% loss | 0.20 g/day | 0.26 g/day | ADOPT |
| Submerged, 10% loss (SRC-309) | 0.41 g/day | 0.54 g/day | ADOPT |
| Open surface crock, up to 50% loss (SRC-310) | 3.7 g/day | 4.9 g/day | REJECT |

**Why the limit is the water system, not health:**
- The ISS limit for breathing ethanol over 180 days is 2,000 mg/m³ (SRC-307), and cabin levels run near 5 to 8 mg/m³.
- What limits ethanol on the ISS is its water processor. NASA aims to keep ethanol added beyond the normal background near 1 g a day, above which the water processor's reactor is at risk (SRC-308).
- Acetic acid has no NASA limit (SMAC); the US workplace limit is 25 mg/m³ (SRC-311).
- Our own water recovery's tolerance is unknown, so the ISS figure stands in.

**Tagging (DR-156):** looking after the vessel is CROP care; the vapour load on cabin air is a BOUNDARY item.

### A2: alcohol policy

- **Strength of the in-between liquid:** 4.9% alcohol in theory. At 80% conversion it is 6.1%, and at 50% it is 9.7%. That is beer or wine strength.
- **What the ISS does:** NASA does not permit alcohol for drinking on the ISS (SRC-314); the reason given is its effect on life support.
- **Options:**
  - **Process only (no drinking) [CL recommended]:** the liquid goes straight into the sealed vinegar vessel.
  - **A small drinking allowance:** it would need its own vapour and water-system check, and a crew-conduct rule.

## Limits

- **One model, one look:** by the maturity gate, nothing here strengthens a public claim.
- **Same untested yield rule as E-220:** yield in proportion to light is untested below 13.5% light (TP-26, OI-280).
- **Things I assumed or left out:**
  - that the crew can't leave before departure [CL];
  - reactor repair is not modelled;
  - only failures on landing day and mid-stay are shown.
- **Vapour figures are borrowed:** release fractions come from industrial and patent sources, and nobody has measured our vessel. The 0.5 g/day rule is mine [CL].

## What changes

- **DR-173 recorded** (collapse reserve on top).
- **OI-281:** options M1 to M4 are set out; it waits on your decision.
- **New OI-556:** the Mars power requirement for long outages (two units out no longer than about 314 days, or M2's extra food).
- **New OI-557:** a closed vinegar vessel with exhaust through a carbon bed. Its release is to be measured before use (rule: at most 0.5 g/day).
- **OI-555:** the fermentation rule (F1) and the vessel verdicts are added; the alcohol policy waits on your decision.

AI safety gate not yet passed; human review required (DR-25).
