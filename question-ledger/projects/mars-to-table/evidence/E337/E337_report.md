# E-337 report: HOLD 164 drawn by decision, and drifted hold numbers corrected

AI safety gate not yet passed; human review required (DR-25).

## Plain-language summary

- Christopher chose to draw the Earth twin cooling hold now (DR-105), rather than run a fifth blind round or leave it off the drawings.
- HOLD 164 is now on D-202 and D-409. It says the Earth twin's loads and cooling must be re-sized for the bigger crop plan: two of the three chillers carry 275.6 kW, and the cooling load rises to about 291 to 296 kW. Its text has only the two fixes the last review found, and it has not been reviewed again. That is said plainly on the hold record.
- Four open items (OI-239 to OI-243) had their hold numbers one too low. All are now corrected with the old numbers struck through. The drawings were always right.
- Rev EJ passes every drawing check.

## Checks (preregistered, prereg_E337.md)

| Check | Result |
|---|---|
| R1 HOLD 164 text: exactly the two fixes, every record fact checked in code | Pass: only P2 (D-202's food-system rows cite C-288 and E-048; its chiller and site rows and D-409 cite E-138) and P5 (OI-433 is new; OI-262 does not yet name it) changed; 5 of 5 facts pass |
| R2 pointers: each corrected number fits its item better than the old one; no other item changes | Pass: 12 pointers in OI-239, OI-240 and OI-242; each new number's register text shares 4 to 9 words with the item, the old number's 0 or 1. Missed at first: the status fields of OI-239 and OI-240 ('HOLD 102 to 106 still open', 'HOLD 107 to 109 still open') carried the same drift; found while preparing the Sheet and corrected the same way before publishing |
| R3 drawing | Pass: D1 to D20, frame 0; 164 numbered, 67 resolved, 97 open; content changes only on D-001, D-005, D-006, D-202, D-409 |
| R4 consistency after publishing | See the release check |

## What is not claimed

- HOLD 164's final text has not been reviewed by anyone since the fixes (DR-105). Its numbers are a first scaling [CL], not E-138's rerun; the re-size itself is still to do (OI-433).
- The pointer check is a word-overlap test, one look. Every pointer moved by exactly one, so the pattern is clear.

Files: E337 folder (prereg, final_164.py, hold_164_final.json, fix_pointers.py, pointer_fix_E337.json, provenance_ej.py).
