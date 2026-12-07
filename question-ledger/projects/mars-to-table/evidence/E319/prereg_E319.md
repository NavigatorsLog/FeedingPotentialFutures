# E-319 preregistration: walkthrough module 1 (one growth module's water side, D-300)

Date 2026-12-07. Decided by Christopher: build the walkthrough (DR-101), built here with finished files committed to the site (DR-101 addendum). Design and checklist by Claude [CL]. AI safety gate not yet passed; human review required (DR-25).

## What is built
site/walkthrough/: a static 3D page (three.js 0.187 vendored, no build step on deploy) showing D-300's typical growth module and its supply as a schematic: parts sit where the drawing puts them (drawing inches to scene units), raised into 3D by part type; pipes follow the drawing's own lines (E-317 register, Rev EG). Clicking a part or pipe shows its tag, line id, its connections from E-318's reviewed records, and its source. Data: site/walkthrough/data/module1.json, made by build_module1.py from connections_D300.json (E-318) and register_D-300.json (E-317), and checked by validate_module.py.

## Acceptance checklist (frozen before building)
- A1 every distinct end named in E-318's 48 records (parts, the header, off-sheet ends) is a selectable item in the scene.
- A2 every pipe in the scene carries its source: sheet D-300, the drawing line it follows, and its line id or "unlabelled on D-300".
- A3 for each of the 48 records, selecting either end lists that record (other end and line id) in the panel.
- A4 every panel shows: "Design, from drawing D-300 Rev EG. Connections reviewed by AI (E-318), not by a human. Nothing here is measured." and the page says the layout is schematic, not the real room.
- A5 decoy: validate_module.py rejects a copy of the data with one planted part that has no source record.
- A6 headless Chrome, page opened from disk: no console errors, and the canvas is not blank (pixel spread above a set floor).
- A7 the release gate and repository manifest pass, and no other page's content changes in this step.
PASS only if A1 to A7 all hold. Reported either way; a FAIL is fixed and rerun as a new attempt, recorded as such.
