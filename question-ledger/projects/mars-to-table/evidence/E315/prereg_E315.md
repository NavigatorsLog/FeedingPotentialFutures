# E-315 preregistration: walkthrough phase 0, water-module inventory from the drawings

Date 2026-12-06. Decision: Christopher, DR-101 ("We are going to do it", the 3D walkthrough; the R-10 specification is a brainstorming start, not binding). Plan by Claude [CL]. AI safety gate not yet passed; human review required (DR-25).

## Question
Can the water module's components and connections be taken from the authoritative Rev EG drawing generator (m2t_research/E071/draw_eg.py with lib_draw.py, the source of every PDF sheet) rather than drawn by hand, so the walkthrough shows only what the drawings say?

## Instrument (frozen before any output)
extract_E315.py: copies the generator to a scratch folder, wraps Sheet.sym and Sheet.line to record each symbol's type, tag and bounding box and each line's class, id and points, runs the generator, and keeps sheet D-300. A line end joins a symbol when it lies within 0.15 in of the symbol's box [CL]. Output: register_D300.json (components, lines, derived edges, dangling ends). Every derived edge is labelled "derived from drawing geometry, not reviewed".

## Fixed truths for the control (written from D-300's own notes before running)
- K1: P-CD-Gn returns condensate through UV-CD-Gn to the room's TK-NS-Gn on line CD-Gn-02.
- K2: LCV-SP-208 fills TK-W-RES.
- K3: P-W-RES feeds the header through CV-W-RES.

## Decision rules
- R1 coverage: every equipment tag in D-300's published record (texts with role tag; bare instrument letters and loop numbers such as "LT" or "201" excluded, and suffixes like "FC" or "(D-600)" stripped) appears as a symbol tag in the extracted register. Pass: 100%.
- R2 control: K1, K2 and K3 each appear as a chain of derived edges (for K1, through UV-CD-Gn, on lines with id CD-Gn-02). Pass: all three.
- R3 decoy: a copy of the generator with the UV-CD-Gn symbol call removed must fail R1 (UV-CD-Gn missing) and fail K1. Pass: both fail on the decoy.
- R4 reported, no pass mark: dangling line ends, and edges not named in any note.
- Verdict PASS only if R1, R2 and R3 pass. Reported either way.

## What a PASS allows
Building the walkthrough's water module from register_D300.json, with derived edges shown as "from drawing geometry, not reviewed" until checked. A FAIL means the register is hand-checked or the drawings gain explicit connection records first.
