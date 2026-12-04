# E-251 preregistration: a general audit layer above the project questions

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-03, before any screen, mapping or judgment was run.

## Why
Christopher asked that the questions be kept but sit under general questions that apply to any project at any scale, with each answer linking to the next deeper layer. Example of a too-specific question: Q-0003, "Is the current 340 m² system the actual baseline, or is the intended baseline now approximately 355 m²?"

## Design [CL]
- Layer 1: 18 audit areas. Layer 2: 69 general audit questions (audit_layers_v1.json). Layer 3: the 3,155 existing project questions, each with one layer-2 parent. Layer 4: the existing answers and their evidence.
- What I am measuring with (frozen here): the word screen in e251.py (any digit, any project ID pattern, any of a fixed list of project nouns); the TF-IDF parent assignment in e251.py (question text plus its last two headings, against each general question plus its area name and keywords); seed 251.

## Claims and decision rules (fixed now)
- R1 Screen: none of the 69 general questions is flagged; all 6 decoys (Q-0003 plus the first 5 questions naming Mars, crew, kW or BioSim) are flagged. This is a wiring check of the screen, not a strong test.
- R2 Generality: for each general question I record whether it has a real answer for two other projects at different scales: PITCHGATE (a single browser tool for voice training) and the Palm Plaza community garden management system (a physical site plus a digital record). The 6 decoys are judged too. Pass: at least 62 of 69 apply to both, and every decoy fails for at least one. Self-graded and not blind: I wrote the questions and know the decoys.
- R3 Trace: every project question gets exactly one parent (mechanical). Blind pair test: 60 project questions sampled with seed 251; each shown with its assigned parent and a random general question from another area, order shuffled, labels hidden in a key file outside the folder until judging ends. Pass: assigned parent chosen in at least 51 of 60 (85%). Fair baseline: a random parent would be chosen about half the time.
- Also reported whatever lands: how many project questions are specific versus general as written; children per general question; any general question with no children (a gap in the project's questions) or more than 300 (too coarse).

## Verdict rule
- ADOPT (screen maturity): R1, R2 and R3 pass.
- ADOPT WITH REWORDING: R3 passes and R2 fails by 7 or fewer questions; the failing questions are reworded or retired and the change is recorded as an addendum.
- NOT ADOPTED: R3 fails; the parent links are not published.
- Either way the result is reported. Self-graded, one look: the layer can claim no more than screen maturity until someone other than me checks it.
