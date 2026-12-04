# E-254 preregistration: general layer v3 and heading rule v2

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-03, before any screen, placement or judgment. Addresses OI-326 (two gaps) and OI-325 (the "required" heading trap).

## Changes (fixed now)
- Layer v3 (audit_layers_v3.json): adds two general questions.
  - M5: "Can everyone who needs to use, reach or operate it do so, including people with limited mobility, sight, hearing or other abilities?"
  - N5: "Does the software fail safely and visibly when its input is bad, missing or out of range?"
  - Their keywords are added to areas M and N. Nothing else changes.
- Heading rule v2 (e254.py): words that describe the form of a checklist rather than its subject (required, questions, scenario, challenge, adversarial, investigation, section and so on; the list is in the script) are ignored when matching a heading to an area. The stem "requi" counts only where the heading spells out "requirement". Hand-linked questions are untouched.
- Hand parents: Q-2170 moves from NOFIT to N5 and Q-2476 from NOFIT to M5. Both are assigned now, before any run.

## Claims and decision rules
- R1 Screen: neither new question is flagged by the E-251 word screen, and all 6 decoys are flagged.
- R2 Generality, self-graded and not blind: each new question has a real answer for PITCHGATE, the Palm Plaza garden and the Bear Bots curriculum. Pass: both new questions apply to all three.
- R3 Placement change, blind: sample up to 40 questions (seed 254) from those whose area is newly assigned or changed by rule v2. Each is shown with its new area and a random other area, key hidden. Pass: new area chosen in at least 34 of 40 (85%), or the same proportion if fewer than 40.
  - This tests only what changed. Questions whose area is unchanged keep their E-253 status.
- Also reported: counts of same, new, changed and dropped placements. "Dropped" (an area under E-253 but none now) is accepted as a removal of a link.

## Verdict rule
- ADOPT if R1, R2 and R3 pass. v3 and rule v2 then replace v2 and rule v1 in the ledger and on audit.html.
- If R3 fails: v3 is adopted (if R1 and R2 pass), and rule v2 is not. The 181 trapped questions stay unplaced.
- Reported either way. Self-graded, one look.
