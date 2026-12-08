"""E-330 baseline: a generic drawing checklist written only from standard drawing-check practice found by web search on 2026-12-08
(title block, revision, views, dimensions and tolerances, P&ID tag and line checks). Written by Claude [CL] before any held-out defect was read.
It is the fair comparison: what an ordinary checker would ask, without this project's lessons."""
import json
B = [
 "Does the title block give the drawing title and number?", "Does the title block give the revision and date?", "Does the title block name who drew, checked and approved it?",
 "Does the title block state the scale?", "Are the units stated?", "Are material and finish specified where needed?", "Is there a default (block) tolerance?",
 "Is the type of projection stated?", "Is there a revision history listing changes?", "Are all views, sections and details needed to describe the item included?",
 "Are all dimensions needed to make the item present?", "Is any dimension duplicated?", "Are critical dimensions given specific tolerances?",
 "Do dimension precision and tolerance precision match?", "Are notes clear, and does each apply?", "Does every part appear in the parts list or bill of materials?",
 "Does the drawing follow the drawing standard for symbols and line types?", "Are reference drawings listed?",
 "P&ID: do equipment numbers and specifications agree with the equipment list and data sheets?", "P&ID: is every line numbered with its size and piping class?",
 "P&ID: do lines show flow direction?", "P&ID: is line continuity correct through off-page connectors, with the other drawing named?",
 "P&ID: is insulation shown where required?", "P&ID: does every instrument have a tag number?", "P&ID: are alarm and trip set points shown?",
 "P&ID: is control loop numbering consistent?", "P&ID: are valve types and normal positions shown?", "P&ID: are items still on hold marked as held?",
 "P&ID: do tags match the instrument index, line list and control philosophy?", "Has the drawing been checked against its source documents before issue?",
]
json.dump(dict(source="generic practice (web search 2026-12-08)", written_by="Claude [CL]", questions=[dict(id=f"GB-{i:02d}", q=q) for i, q in enumerate(B, 1)]),
          open("baseline_checklist.json", "w"), ensure_ascii=False, indent=1)
print(len(B))
