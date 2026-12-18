# TP-34: timing heater repairs in pressurized gloves on a mock-up of the heater's outside parts

AI safety gate not yet passed; human review required (DR-25). Written under DR-149 for OI-548. Frozen before any hardware exists; hash in FROZEN_E419.txt. [CL] marks Claude's choices.

## Plain-language summary
- E-418 kept 50 mm Mars insulation because the longest repair (about 4.1 hours) plus a 2-hour margin fits inside the 6.7-hour hold. But most of that 4.1 hours is my estimate:
  - finding the fault: 0.5 h;
  - swapping the part: 1.0 h;
  - checking heat is flowing: 0.5 h;
  - suit checks: 0.5 h.

  On my high estimates, 50 mm fails.
- This test measures those steps. People find and fix planted faults on a full-size mock-up of the heater's outside parts, through pressurized gloves, and every step is timed. The measured times then go back into the same rule.
- The answer could go either way:
  - if the repairs are faster than I guessed, 50 mm is confirmed;
  - if they are slower, 75 mm comes back.
- **Cost:** not estimated, and nothing is approved.

## What is measured (the instrument)
- **The clock:** every step's start and stop is marked on a tablet by the test director and checked against video from 2 fixed cameras. Video wins if the two differ by more than 30 s [CL].
- **Steps timed** (the same steps as E-417):
  - D, diagnose: the low-temperature alarm sounds, until the operator names the faulty part;
  - S, suit checks: the analog suit or gloves on, until ready, timed where the suit option allows;
  - F, fix: hands on the part, until the replacement part is fitted and leak-checked;
  - V, verify: until the flow indicator shows gas reaching the burner and the pilot-proven light is on.
- **Not measured here:**
  - prebreathe and getting outside, which stay at NASA's sourced figures (SRC-219, SRC-220);
  - crew muster and the walk to the module end, which stay [CL]. The walk can be measured under suit option B below.

## Test article: a mock-up of the heater's outside parts
- One full-size copy of D-340's outside parts for one gas train of each gas:
  - bank A and bank B tank valves;
  - the automatic changeover;
  - the regulator;
  - the excess-flow valve;
  - the hand shutoff valve;
  - the flame arrestor;
  - the pilot light and its igniter;
  - the burner-box access panel.

  Part types and fittings are the ones intended for flight, chosen and recorded before the test [CL].
- **No combustion.** Nitrogen stands in for both gases at the design pressures [CL]. A flow indicator at the burner and a "pilot proven" lamp, run off the igniter circuit, stand in for heat.
- **Faults the test director can set without the operator seeing:**

  | Fault | Stands in for |
  |---|---|
  | Dead igniter | H1 |
  | Blocked pilot orifice | H1 |
  | Regulator failed closed | H2 |
  | Excess-flow valve tripped | H2 |
  | Changeover failed closed | H3b |
  | Hand valve left shut | H2 |

## Analog for the suit (options)
- **Option A [CL]:** a pressurized glovebox. The mock-up's valve and burner-box faces sit inside the box, which is pumped down 29.6 kPa below room pressure. The gloves then press out at the same difference as a suit at the exploration suit pressure. This captures the main cost of working in a suit, which is the stiff, pressurized glove.
- **Option B:** a planetary-analog suit with pressurized gloves, worn at the mock-up. This adds suit checks and walking, but needs a suit, which means outreach (on hold under DR-108) or a purchase.
- **Either way:** the same trials are also done bare-handed, as the fair comparison. The ratio of gloved to bare-handed time is reported as the glove penalty.

## Who and how many
- **Operators:**
  - at least 4 [CL], none of whom helped build the mock-up;
  - each trained once on the written repair procedure only, so that what is timed is the procedure, not the builder's memory.
- **Independent unit:** one repair trial. Each operator does each of the 6 faults 3 times gloved and once bare-handed, in an order drawn at random before the test.
- **Learning:** first, second and third gloved trials are reported separately. The rule below uses the third trials, a trained crew [CL]. The first trials are reported as the untrained case.

## Decoys (checks that the test can catch a wrong result)
- **No-fault trial:** in 2 drawn trials per operator, nothing is broken: a temperature sensor reads low.
  - The right answer is "no heater fault"; any part swapped is logged as a wrong fix.
  - A wrong fix is counted against the procedure, not the person.
- **Two-fault trial:** in 1 drawn trial per operator, two faults are set (a hand valve shut and a dead igniter).
  - The verify step must not pass until both are fixed.
  - If the flow indicator or lamp passes with one fault still set, the mock-up's check is faulty and every result is void until it is fixed.

## Decision rule (fixed now)
For each fault, take the 90th-percentile time of D + F + V over operators' third trials [CL]. Put these into E-418's case model in place of the [CL] values:
- diagnose, fix and check are replaced;
- suit checks are replaced only under option B.

Everything else stays as frozen in E-417. Then:

| Verdict | Rule |
|---|---|
| **50 mm CONFIRMED** | The longest case at the 90th percentile, + 2 h, is 6.74 h or less |
| **50 mm ON MEDIAN ONLY** | The longest case at the median, + 2 h, is 6.74 h or less, but at the 90th percentile it is not. Reported as a weak pass and sent to Christopher |
| **50 mm FAILS** | Even the median case, + 2 h, exceeds 6.74 h. 75 mm comes back (E-418's option C) |

Also reported, whatever the verdict:
- the wrong-fix rate on no-fault trials;
- the glove penalty;
- the untrained times.

## Maturity
- One campaign gives maturity 2.
- "Measured repair time" may be used in the design only after a second campaign with different operators, and a cold-soaked mock-up if available, gives the same verdict.

## What it does not cover
- Mars cold: parts and gloves at Mars night temperatures are stiffer. A cold-box repeat is the natural next step.
- Dust, night lighting and the two-person EVA rule.
- Real combustion faults, which are found only on a lit burner.

## Equipment (quantities only)
| Item | Quantity | Options |
|---|---|---|
| Mock-up gas trains (methane-type and oxygen-type) | 1 each | Flight-type parts [CL]; nitrogen service |
| Spare parts for swaps | 6 of each swappable part (igniter, pilot orifice, regulator, excess-flow valve, changeover) [CL] | Enough for 4 operators x 3 trials of each fault, with reuse after inspection |
| Nitrogen supply with regulator | 1 cylinder bank | |
| Flow indicator and pilot-proven lamp | 1 each | |
| Pressurized glovebox (option A) | 1, with 2 glove ports and 1 pump | Gloves rated for 29.6 kPa difference |
| Analog suit (option B) | 1 | Outreach or purchase, both need permission |
| Cameras | 2 | Fixed, time-stamped |
| Tablet for the step log | 1 | |
| Leak-check solution or detector | 1 | |
