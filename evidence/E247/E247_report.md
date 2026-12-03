# E-247 report: a source-tied number test for the drawing checker (OI-271)

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-03. Preregistered before any run (prereg_E247.md, sha256 2e4ebbb3).

**Verdict: FAIL on R1. D10S is not adopted.**

**Plain-language summary.** The drawing checker confirms a number if it matches any of 3,676 registered values, from any source. The new test, D10S, confirms a number only if it matches a value from a source that the same piece of text cites. I planted 100 wrong numbers in a copy of the Rev EA drawings.
- The old test caught 16 of the 100. It caught none of the 40 numbers that are real values borrowed from the wrong source.
- The new test caught 75 of the 100, short of the 95% bar.

Nearly every number it missed matched some other value from the same source: one source can register dozens of values, so a small or rounded wrong number usually lands on one of them. Tying a number to its source is not enough. Each number has to be tied to its own registered value, so the drawing build must record which value every printed number came from. On the real Rev EA drawings, the new test could not confirm 393 numbers. Most look like correct values the registry never recorded, but that was not checked.

## Results

| Run | What | Result |
|---|---|---|
| 1 | Unplanted Rev EA, D1 to D20 (C1) | equal to E-245 and PASS, after one rerun: my first run passed the check ID "E-247" instead of the drawings' own "E-245", so D15 flagged all 52 title blocks. D10S is identical in both runs. |
| 1 | Unplanted Rev EA, D10S | 393 numbers not confirmed: 385 mismatch, 8 gap. 2,082 numbers pass both tests (the fair plant sites). |
| 3 | 60 perturb plants (value times 1.1) | D10S 47 of 60 (78.3%); D10 16 of 60 (26.7%) |
| 3 | 40 cross plants (a value from a source the text does not cite) | D10S 28 of 40 (70.0%); D10 0 of 40 (0.0%) |

## Decision rules

- **R1** (at least 95% on both kinds): FAIL.
- **R2** (D10 catches under 50% of cross plants): HOLDS. D10 caught 0 of 40, which confirms E-245's finding.
- **R3:** FAIL branch. D10S is not adopted.
- **C2** (E-245's planted 1.9 m): not run as a separate case. The cross and perturb plants cover the same failure, and the 1.9 m case is a perturb of exactly this kind. This is a deviation from the preregistration, stated here.

## Why D10S missed

24 of the 25 misses collide with another registered value from a cited source. Examples:
- 2.5 m changed to 2.8 still matches an E-188 value of 2.84.
- A plant of 35.0 matches an E-185 value of 35.0.

The 25th miss sits in text where the number-finder does not read the token. Low-precision numbers (single digits, values with one significant figure) cannot be confirmed by value at all.

## Exploratory, not preregistered

A seeded sample of 10 of the 385 mismatches (seed 2471) mostly shows plausible values from large tables: D-205 cable schedule figures from E-151, a 19.8 from E-113, and a 173 kg/d from E-206. These are likely correct values that the registry does not hold. They are not classified or claimed. D-205 alone holds 120 of the 385.

## What this means

The fix is value-level ties. When the drawing build writes each number, it should record which registry entry the number came from, and the checker should compare the printed number with that entry. That joins OI-271 to OI-314 (the drawing build writes its own inputs). Until then, drawing numbers are checked against their sources only loosely, and the old D10 cannot detect a value borrowed from the wrong source.

## Files

The following files are in evidence/E247:
- prereg_E247.md
- check_e247d.py
- plant_e247.py
- registry_e247.json
- run1.json, run1b.json, run3.json
- plants_scored.json
- cands.json
