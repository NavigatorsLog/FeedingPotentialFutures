# E-247 preregistration: a source-tied number test for the drawing checker (OI-271)

AI safety gate not passed; human review required (DR-25). Written by Claude [CL] on 2026-12-03, before the new test was run on any drawing.

Plain-language summary: the drawing checker's number test (D10) passes a number if it matches any of 3,676 registered values from any source. So almost any one-decimal number passes, and E-245 showed a planted 1.9 m passing where 1.7 m belonged. The new test, D10S, passes a number only if it matches a value registered to a source that the same piece of text cites. This test asks whether D10S catches planted wrong numbers that D10 lets through, and how much of today's Rev EA drawing set it cannot yet confirm because the registry has no values for the cited source.

## Instrument (frozen with this file)

| File | sha256 |
|---|---|
| check_e247d.py (the E-245 checker; D1 to D20 unchanged; adds D10S, report-only, and a list of fair plant sites) | 3db56bbb5a94fb1622fe6377f6a156a83e3e4dfc46a6f6bfd94c5ecc90bbfbc1 |
| plant_e247.py (copies the manifests and plants wrong numbers) | c9626c5adac57e16357142e1a317f5e697400e771aaa8ce14e75a2a518b4589e |
| registry_e247.json (the E-245 registry, unchanged) | 8a09b2c6a78a88d5c1406204fe06378d0ac2f88a8c278575a534601d3437d55d |

Data: the Rev EA manifests as published (E-245), copied, never edited in place.

Independent unit: one planted number in one piece of drawing text.

Fair baseline: the old D10 test, run on the same planted copy.

## Runs

1. Run the checker on unplanted Rev EA. Record the D10S count, split into **gap** (no registered value for any cited source) and **mismatch** (the cited sources have values, but none match). List the fair plant sites: numbers that pass both D10 and D10S.
2. Plant with seed 247: 60 **perturb** plants (value times 1.1 at the same decimals) and 40 **cross** plants (a value registered to a source the text does not cite). Each plant goes in a different text, drawn only from the fair plant sites.
3. Run the checker on the planted copy. A plant is caught when D10S (or D10) lists that sheet, value and text.

## Decision rules (fixed now)

- **R1 sensitivity:** D10S catches at least 95% of perturb plants and at least 95% of cross plants.
- **R2 baseline:** report D10's catch rates on the same plants. The finding that D10 is weak holds only if D10 catches under 50% of cross plants.
- **R3 adoption:**
  - **GATE:** R1 holds and unplanted Rev EA has zero D10S failures. D10S replaces D10's value test.
  - **REPORT:** R1 holds but Rev EA has D10S failures. D10S runs beside D10 as a published list, not a gate. Each mismatch is reviewed; a seeded sample of up to 20 is classified now (real drawing error, value derived from registered values by arithmetic, or registry incomplete). OI-271 stays open, naming the registry work needed for GATE.
  - **FAIL:** R1 fails. D10S is not adopted; say why.
- **C1 control:** the unplanted run's D1 to D20 counts must equal E-245's, which shows the change touched only D10S.
- **C2 control:** E-245's planted 1.9 m on D-321 (the 1.7 m vent clearance) must fail D10S.

Reported either way.

## Maturity

A pass here makes D10S a desk-checked tool on one drawing set (one look). It is not proof that every drawing number is right. It only shows whether each number matches what its cited source registered.
