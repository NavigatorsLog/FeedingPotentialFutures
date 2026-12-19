# TP-37: automatic seed cassette bench test

AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Frozen before any hardware exists. Nothing here approves spending; building and running it needs Christopher's approval.

**Decisions:**
- DR-165: automate T0's crew-absent days.
- DR-168: grow autonomy toward 289 days.
- DR-169, Christopher 2026-12-18 20:02: "Write the bench test for the automatic seed cassette"

**Design check:** E-446, frozen before running. With 10 batches the rule passes an equal cassette 99.9% of the time, and passes a cassette that is 15 points worse 0% of the time.

## Plain-language summary
- **What is tested:** a box that takes freshly picked wheat heads, dries them, chills them, and then waters them on a command from far away. It should give seed that sprouts as well as seed handled by hand in the usual lab way.
- **The fair comparison:** the same heads are split in half at random. One half goes in the cassette; the other half goes through the published hand method (warm-air drying, then 4 C for 4 days, then hand sowing). Each batch of plants is one independent result.
- **What counts as a win, fixed now:**
  - The cassette passes if, with 95% confidence, it loses no more than 10 points of germination against hand processing. This holds for heads picked both 2 and 4 weeks after flowering.
  - It fails if it is clearly worse than that.
  - If unclear, add 5 batches once, then decide.
- **Faults are planted on purpose,** to prove the test can catch them: a heater switched off, a chiller that doesn't chill, and a watering command that never arrives. The remote monitor must flag each one, never show GREEN.

## Setup
- **Crop:** Apogee wheat, grown on the bench in staggered weekly cohorts. Each cohort is one batch; there are 10 batches, plus up to 5 more once.
- **Harvest:** each batch's heads are picked at two timings: 14 d after flowering (expect about 80% viability) and 28 d after (expect about 100%) (SRC-276).
- **Split:** within each batch and timing, seed-bearing heads are assigned at random, by coin toss, to the cassette arm C or the hand arm H. Each arm gets 50 seeds per batch per timing.
- **Arm H (fair baseline, the published method):** dry 3 to 5 d at 28 to 30 C, chill at 4 C for 4 d, then sow by hand on the same substrate (SRC-276).
- **Arm C (cassette):** heads go into the cassette at harvest. The cassette dries, chills, and holds them until a remote "water" command starts germination on its built-in substrate. No hands touch it after loading.
- **Cycle limit:** loading to watering within 9 days (E-440 budget).

## Measurements
- **Germination:** normal seedlings counted at day 8 after watering [CL; check against ISTA wheat counting rules before running]. Counted by a person who does not know the arm (photos coded by number).
- **Seed moisture after drying:** gravimetric on a 10-seed subsample per arm [CL method, to be confirmed].
- **Cassette logs:** air temperature and humidity every 10 min, water delivered, command received and acknowledged, power draw.
- **Mould:** any visible mould recorded and photographed.
- **Remote link:** every cassette reports to the E-440 classifier, and its daily state is logged.

## Planted faults (decoys)
Each is run once on an extra cassette, in a batch chosen by lot:

| Fault | Planted how | Must happen |
|---|---|---|
| Heater off | Drying stage left unpowered | Humidity stays high; classifier AMBER or RED before day 5 |
| Chiller fails | Chill stage held at room temperature | Temperature out of band; classifier RED; germination reported |
| Command lost | The watering command is not delivered | No water logged; the cassette shows UNKNOWN or RED for the missed step, never GREEN |

A fault that is not flagged means the test FAILS, whatever the germination numbers.

## Decision rules (fixed now)
- **Independent unit:** a batch. Paired difference d = germination(C) minus germination(H) per batch and timing.
- **Interval:** 95% bootstrap over batches, 2,000 resamples.
- **PASS:** lower bound at least -10 points at both timings, every planted fault flagged, every cycle within 9 days, and no mould on more than 5% of cassette seeds [CL].
- **FAIL:** upper bound below -10 points at either timing, or any planted fault missed.
- **NOT SHOWN:** anything else. Add 5 batches once and decide again; then report as it lands.
- **Report:** everything is published whichever way it lands, with photos and raw logs.

## Parts (quantities only; no purchase approved)
- **Plant growth:** bench growth chamber or shelf with LED lights at 20 to 24 h days, space for 15 staggered cohorts of Apogee in small pots. Apogee seed: enough for 15 batches with spares.
- **Hand arm:** one drying oven or dehydrator at 28 to 35 C; one refrigerator at 4 C; germination trays and substrate.
- **Cassettes:** 3 working prototypes plus 3 for planted faults. Each prototype:
  - one sealed seed chamber;
  - one heater;
  - one small fan;
  - one thermoelectric cooler able to hold 4 C;
  - one temperature and humidity sensor;
  - one water reservoir with a valve or small pump;
  - one germination substrate insert;
  - one networked microcontroller;
  - power supply and wiring.
- **Scoring:** a camera or phone for coded germination photos; a balance (0.001 g) for seed moisture.

## Limits
- Earth gravity and air only. The space version would be checked on T0's first run.
- Thresholds, batch counts and the batch spread used in the design check are Claude's choices [CL].
- The germination count day and the moisture method need checking against ISTA rules before running.
- E-446 ran 1,000 trials per simulated truth (the frozen code divides the listed 4,000 by four). This is disclosed.
