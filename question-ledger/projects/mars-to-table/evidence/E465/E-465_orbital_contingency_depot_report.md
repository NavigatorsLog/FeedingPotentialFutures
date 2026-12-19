# E-465: an orbital contingency depot against a surface cache and a food margin (DR-182)

Date 2026-12-19. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Basis: DR-182 (Christopher's four options), E-464, E-456. The depot is an adopter's option and a separate structure, not a change to our base (OI-560).

## Plain-language summary

- **For one base, the rocket-landed depot never pays off.** Landing from orbit on small rocket landers takes 1.9 to 2.4 times the mass of the same cargo in a cache on the ground.
- **With three or more bases sharing it, both depot types win in every case.** One stock in orbit can drop on whichever base calls. Caches or margins have to be repeated at every base.
- **The airbag capsule is cheap per tonne but small.** Flown missions landed at most about 445 kg per capsule. The food gaps need 4 to 9 capsules each, which is beyond anything flown.
- **The depot's best cargo is small and high-value.** A 50 kg seed and culture kit needs only 0.1 to 0.33 t in orbit, in one capsule. A spare power chain needs 0.6 to 9.2 t, in 1 to 4 capsules.
- **Only the depot covers losing the base and its nearby cache together,** or a crew moving to another site. Help then takes days (1 to 8 sols, my assumption) instead of the 266 or more days for a ship from Earth (E-464).

## What was frozen

- prereg_E465.md, inputs_E465.json (DR-136: PASS), run_E465.py (FROZEN_E465.txt), fixed before the run. No amendments.
- **Instrument:** the mass needed in Mars orbit to put cargo on the ground is the cargo divided by the share of landing mass that is useful cargo. The shares come from published landers (table below). A depot adds 10 to 30% for its own structure and upkeep [CL].
- **Shared cost removed:** both routes arrive in Mars orbit first, so the cost of getting there is the same for both and drops out [CL].
- **Coding fixed before the run [CL]:** which failures each option covers, and how long help takes.

| Landing method | Useful cargo share | Source |
|---|---|---|
| Big rocket lander (cache or margin) | 0.373 (28 of 75 t) | SRC-339 |
| Small rocket lander (depot D1) | 0.200 to 0.222 (2.0 of 9 to 10 t) | SRC-340 |
| Airbag capsule (depot D2) | 0.222 to 0.533 (185 to 445 of 835 kg) | SRC-341, SRC-342 |

The airbag range is wide. At 0.222, cargo rides in its own container, as the rover did. At 0.533, the lander's own frame is counted as the container.

## Controls

| Check | Result |
|---|---|
| C1: the cargo shares reproduce their sources | Pass |
| C2: zero cargo needs zero mass for every option | Pass |
| D1 (decoy): the win rule applied to the cache itself returns "not a win" | Pass |

## R1: tonnes needed in Mars orbit

| Cargo | Cache or margin | Depot, rocket landers | Depot, airbag capsules | Capsules at 445 kg |
|---|---|---|---|---|
| Seed and culture kit, 0.05 t [CL] | 0.13 | 0.25 to 0.33 | 0.10 to 0.29 | 1 |
| Spare power chain, 0.3 to 1.41 t (E-456) | 0.80 to 3.78 | 1.49 to 9.16 | 0.62 to 8.27 | 1 to 4 |
| Food gap, M2 with collapse, 1.62 to 1.76 t (E-464) | 4.34 to 4.71 | 8.02 to 11.44 | 3.34 to 10.33 | 4 |
| Food gap, M4, 3.63 to 3.99 t (E-464) | 9.72 to 10.69 | 17.97 to 25.93 | 7.49 to 23.41 | 9 |

## R2: what each option covers

| Failure | Margin at base (G) | Cache a few km away (S) | Depot (D1, D2) |
|---|---|---|---|
| F1 reactor out, base intact | Yes (food only) | Yes | Yes |
| F2 base stores lost | No | Yes | Yes |
| F3 base and nearby cache lost, or crew moves site | No | No | Yes |
| F4 several bases share one stock | No | No | Yes |
| Help time [CL] | 0 sols | 0 to 1 sol | 1 to 7 sols (rocket), 1 to 8 (airbag, plus a rover fetch) |

## R3: bases sharing one depot

The depot breaks even with one cache (or margin) per base at:
- **rocket landers:** 1.85 to 2.43 bases. It wins at 3 or more in every case, and at 2 only in its best case.
- **airbag capsules:** 0.77 to 2.19 bases. It wins at 3 or more in every case. At 1 or 2 bases it wins only in its best case, with the lander frame counted as cargo.

**Win rule (stated before the run):** a depot wins only if it covers a failure the cache cannot, for less mass than the margin.
- **Rocket-lander depot:** not a win for one base; a win from 3 bases.
- **Airbag depot:** a win for one base only in its best case; a win from 3 bases in every case.

## Predictions

- **P1 (neither depot wins at one base): wrong.** The airbag capsule's best-case cargo share (0.533) beats the big rocket lander's (0.373), so it comes out lighter per tonne. That best case counts the lander frame as cargo, and it was flown only below half a tonne. The worst case (0.222) loses.
- **P2 (the rocket depot breaks even at 2 or 3 bases): right** (1.85 to 2.43).
- **P3 (food needs 4 or more capsules; the seed kit and the low end of the power chain fit in one): right.**

## What this means [CL]

- **For one base:** keep the cache on the ground, the margin at the base, or both. A small depot for seeds, cultures, medicine and a spare power chain is the only depot cargo that is light. It also covers the one case nothing else does: losing the base and its nearby cache together.
- **For an island chain of 3 or more sites:** a shared depot beats one cache per site on mass in every case.
- **Not yet known:**
  - how long food and seeds keep in orbit, exposed to radiation and temperature swings;
  - how precisely a drop can be placed;
  - how a capsule system scales beyond 445 kg;
  - the depot's own design.

## Long-range ideas recorded, not run

- **A tether hanging from Phobos to the top of the Martian air** (SRC-344, SRC-345). It would slow cargo before entry, but it needs carbon nanotube cable that can't be made at scale yet.
- **A lunar space elevator.** Its cable could be made from existing fibres such as Kevlar (SRC-346, SRC-347). It matters more on the Moon, which has no air to brake with.

## Limits

- Cargo shares come from three published designs of different sizes and eras. A real depot lander would be designed to its own cargo.
- The 10 to 30% depot overhead, the help times and the 50 kg seed kit are my assumptions.
- Assumes one base calls on the depot at a time. Two calling at once would need more stock.
- Maturity 1: one desk look.

## Sources

- SRC-339 Price et al., AIAA 2016-0219 (75 t entry, about 28 t landed).
- SRC-340 Lemke, Red Dragon (2.0 t from 9 to 10 t).
- SRC-341 MER EDL paper, NTRS 20040085793 (835 kg entry, about 445 kg payload).
- SRC-342 MER spacecraft masses, JPL (rover 185 kg).
- SRC-343 Pathfinder, JPL (airbag landing).
- SRC-344 Weinstein, Phobos space elevators, NTRS 20030065879.
- SRC-345 Penzo, tethers for Mars, NTRS 19860044062.
- SRC-346 Pearson et al., the lunar space elevator.
- SRC-347 NBC News, lunar elevator from existing materials.
- SRC-348 Owens, MIT, mission endurance as the driver of supportability.
