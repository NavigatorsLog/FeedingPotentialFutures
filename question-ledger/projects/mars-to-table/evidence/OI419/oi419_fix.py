"""OI-419: re-record answers citing FACT-11 whose basis or follow-up rests on scripts being absent from the repository for E-220 on (plan_OI419.md eabf757d). Answer words unchanged; rewording chosen by Claude [CL]."""
import json, copy
A = "/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/answers"
def cur(q):
    h = json.load(open(f"{A}/{q}.json"))["history"][-1]
    a = {k: h[k] for k in ("qid", "answer", "basis", "evidence", "facts")}
    for k in ("codes", "maturity", "stage", "reopen_if", "fix", "follow_up"):
        if h.get(k) is not None: a[k] = copy.deepcopy(h[k])
    return a
NOTE = " [Basis corrected under OI-419: FACT-11 had said scripts are off the repository except E-220's, but 89 experiments from E-220 to E-322 keep scripts and frozen inputs in it; the answer word is unchanged; chosen by Claude [CL].]"
R = "scripts and frozen inputs for experiments before E-220 are off the repository (Drive and D: only), while 89 experiments from E-220 on keep them in it"
NEW = {
 "Q-0002": f"Three things would stop an outside team today: {R}, but the BioSim program is not archived and internal reruns reproduced only 2 of 10 recent scripts (E-309); no person other than Christopher has reviewed the design (DR-25); and no test has run, so nothing physical backs the numbers.",
 "Q-0115": f"Methods are in scripts and reports for most experiments, but 45 (E-056, E-087 to E-130) have no report in the repository, and {R}.",
 "Q-0255": f"Inputs and results are kept for most experiments; {R}, so retention can be checked from the repository only for those later experiments.",
 "Q-0256": f"Not for an outsider in general: {R}, but several use local paths or arguments never recorded, the BioSim program is not archived, and internal reruns reproduced 2 of 10 recent scripts (E-309).",
 "Q-0301": f"The repository keeps every release of the site, but not every experiment file behind it: {R}, and 97 hash-listed files are absent (E-309).",
 "Q-0392": f"The site and drawing package can be rebuilt from git and hashes, but experiments cannot in general: {R}, and the BioSim program is not archived.",
 "Q-0426": f"Dimensional consistency is not shown: equations are not written out for each model, {R}, and no script carries unit checks.",
 "Q-0463": "Changes are hashed and post hoc changes disclosed, and scripts from E-220 on are under the repository's version control (89 experiments), but nobody besides the AI that made them reviews them, and earlier scripts are not under version control.",
 "Q-0464": f"Not by an outside reviewer: {R}, but the simulations rely on the BioSim program, which is not archived (E-309: its three reruns failed).",
 "Q-0743": f"Not every important result: {R}; earlier results need those files and local paths, and internal reruns reproduced 2 of 10 recent scripts (E-309).",
 "Q-0744": f"Not for all: {R}; earlier ones sit with their results on Drive and D:, which cannot be checked from the repository, and some (E-047, E-049, E-050) hash no script.",
 "Q-0749": "Partly: the drawing packages are built by generators in the repository (E-298 to E-305) and the site by its release tools (tools/site_pages/fpf.py), but report pages were made from markdown by one-off commands that were not kept, and plots from experiments before E-220 need off-repository scripts.",
 "Q-0750": "Files are kept on Google Drive and the D: drive and the reports, and scripts from E-220 on, in GitHub, but no backup or restore procedure is written and scripts before E-220 are not in GitHub.",
 "Q-0900": f"Only partly: hashes identify inputs, and {R}; the BioSim program is not archived.",
 "Q-0925": f"Not from the repository alone in general: methods are in reports and {R}, but internal reruns reproduced 2 of 10 recent scripts (E-309).",
 "Q-0958": "Calculation logic is kept as hashed scripts for most experiments, in the repository from E-220 on (89 experiments) and on Drive and D: before that, but some hash no script (E-047, E-049, E-050).",
 "Q-0965": f"Not yet: {R}, but some use local paths or unrecorded arguments, and only 2 of 10 recent scripts reran cleanly (E-309).",
 "Q-1222": f"Not in general: the transformations are scripted, and {R}, but only 2 of 10 recent scripts reran cleanly (E-309).",
 "Q-1231": f"Critical inputs trace to DataValues and sources, but {R}, some inputs are [CL] or ASSUMED, and 24 sources are NOT YET CHECKED.",
 "Q-1236": f"Not yet: {R}, but the BioSim program and some run arguments are not recorded (E-309; OI-282).",
 "Q-1274": "Inputs and outputs are kept with hashes for every experiment: in the repository from E-220 on (89 experiments) and on Drive and D: before that.",
 "Q-1279": f"Not completely: {R}, but the BioSim program and some run arguments are missing (E-309).",
 "Q-1312": f"The configuration records do not yet allow a full reconstruction: {R}, and the BioSim program is not archived.",
 "Q-1342": "Model scripts and outputs are archived with hashes per experiment: in the repository from E-220 on (89 experiments) and on Drive and D: before that.",
 "Q-1343": f"Not in general: earlier versions are archived, but {R}, and the BioSim program is not archived.",
 "Q-1592": f"Reasoning can be followed through reports and decision records, but not every calculation: {R}.",
 "Q-1851": "An independent team could not reproduce most results from the released materials alone: 89 experiments from E-220 on keep scripts and frozen inputs in the repository, but earlier ones do not, the BioSim program is not archived, and E-309's clean reruns (2 of 10) were made in the project's own workspace, not by an outside team.",
 "Q-2739": "Partly: scripts from E-220 on are under the repository's version control (89 experiments), but earlier scripts and the BioSim program are only hashed, not version-controlled here.",
 "Q-2821": "Only a few: experiments from E-220 on keep scripts and frozen inputs in the repository (89), and internal reruns reproduced E-306 and E-307 byte for byte (E-309), but most critical calculations rest on earlier off-repository scripts or the BioSim program, which is not archived.",
 "Q-2850": "Scripts with frozen inputs are in the repository for 89 experiments from E-220 on, and E-309 reran two archived experiments cleanly; earlier results still need off-repository scripts, and 3 of E-309's 10 need the BioSim program.",
 "Q-3089": "Partly checkable: from E-220 on the hashed scripts and inputs are in the repository and can be checked here (E-309 found 296 evidence files matching their hashes and 97 absent), but for earlier experiments the hashed files are off the repository, so their authenticity cannot be checked here.",
}
OUT = []
for q, new in NEW.items():
    a = cur(q); b = a["basis"]
    if "~~" in b:
        i = b.rindex("~~") + 2; j = b.find(" [", i); j = len(b) if j < 0 else j
        core = b[i:j].strip(); assert core, q
        a["basis"] = b[:i] + f" ~~{core}~~ {new}" + b[j:] + NOTE
    else:
        a["basis"] = f"~~{b.strip()}~~ {new}{NOTE}"
    OUT.append(a)
fu = [x for x in OUT if x["qid"] == "Q-1607"]
a = cur("Q-1607"); b = a["basis"]
a["follow_up"]["why_not"]["text"] = "Scripts and frozen inputs for experiments before E-220 and the BioSim program are off the repository (89 later experiments keep theirs in it, FACT-11 as corrected); E-309 reran only 2 of 10 recent scripts cleanly, and OI-282 is open."
a["basis"] = b + " [Follow-up corrected under OI-419: it cited FACT-11's old wording that most scripts are off the repository; chosen by Claude [CL].]"
OUT.append(a)
with open("/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/batches/b_OI419.jsonl", "w") as f:
    for x in OUT: f.write(json.dumps(x, ensure_ascii=False) + "\n")
print(len(OUT))
