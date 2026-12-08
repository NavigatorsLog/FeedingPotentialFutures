"""Write drawing_questions.md (readable bank) from drawing_questions.json. Kept separate so the frozen build_dq.py is untouched."""
import json, sys
d = json.load(open("drawing_questions.json"))
MOD = {"CORE": "Every drawing, diagram, scene or image", "PID": "Piping and instrument diagrams (P&ID sheets)", "PLAN": "Plans, sections, arrangements and details",
       "ONELINE": "Electrical one-lines", "SITE": "Site plans", "SCENE": "3D walkthrough scenes", "IMAGE": "AI concept images"}
STG = {"B": "Before drawing", "D": "While drawing", "R": "At release (after)"}
status = sys.argv[1] if len(sys.argv) > 1 else "Being tested (E-330)."
L = ["# Drawing question bank (DQ)", "",
     "AI safety gate not yet passed; human review required (DR-25).", "",
     "Decided by Christopher Blake Head on 2026-12-08 (DR-103): one long list of questions that every drawing must answer before, while and after it is drawn: schematics, P&IDs, plans, site plans, one-lines, 3D walkthroughs and AI concept images alike. The questions were written by Claude [CL]; every reference in them was checked against its record before use (eleven were corrected).", "",
     f"**Status.** {status}", "",
     "## Plain-language summary", "",
     f"There are {len(d['questions'])} questions. {sum(1 for x in d['questions'] if x['module']=='CORE')} apply to every drawing; the rest apply only to one kind (P&ID sheets, plans, one-lines, site plans, 3D scenes, concept images). Each says when to ask it: before drawing, while drawing, or at release. Each also says why it is there, usually a mistake this project has already made. Answering them is also how missing values come to light: every value a drawing needs either comes from a record or becomes a placeholder that says exactly what is needed and what will settle it.", "",
     "## The placeholder rule", "",
     "A placeholder is allowed only when it carries all of these, so that even a guess is useful:", ""]
L += [f"- {p}" for p in d["placeholder_rule"]] + [""]
for m in MOD:
    qs = [x for x in d["questions"] if x["module"] == m]
    L += [f"## {MOD[m]} ({len(qs)})", "", "| ID | When | Topic | Question | Why it is here |", "|---|---|---|---|---|"]
    L += [f"| {x['id']} | {STG[x['stage']]} | {x['topic']} | {x['q']} | {x['why']} |" for x in qs] + [""]
open("drawing_questions.md", "w").write("\n".join(L))
print(len(L))
