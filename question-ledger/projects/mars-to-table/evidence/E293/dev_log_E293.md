# E-293 dev log (Claude [CL], 2026-12-05). AI safety gate not passed; human review required (DR-25).
- First inventory scan (GLOSS/inventory.json) seen; then rule_GLOSS.md written and hashed (4c4f9f99) before classifying any token.
- D-001 table read verbatim from E245/draw_ea.py ABBR by ast.literal_eval (257 entries).
- Uncertain tokens traced in catalog Sources: LAM-GTD (SRC-61), GHM (SRC-72), TDA (SRC-87), FWI (SRC-133), MRES/SDSU (SRC-144), SCP (E-005 inputs), PHARMS (E-036 text).
- check_gloss.py run 1: FAIL, 15 tokens the hand pass had skipped. Classed them; run 2: PASS. Controls C1 (ZQXV) and C2 (TRL row removed) both flagged.
- Wired into fpf.py (built before the site map), sitemap group "Evidence and checking", footer link in build.py. Release gate passed.
