"""E-314 stage 3: writer-flagged bases (10) and fixes (18), each checked against the record by Claude, corrected in the batch records before recording."""
import json
P = "/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/batches"
BN = " [Basis corrected during E-314 stage 3 writing: the writer's flag was checked against the record; the answer holds; chosen by Claude [CL].]"
B = {  # qid: (old text, new text, extra evidence)
 "Q-2850": ("Only E-220 can be reproduced from the repository (its script, frozen inputs and hashes are in evidence/E220); other results need the off-repository scripts.", "Scripts with frozen inputs are in the repository for some experiments (E-220, E-228 to E-231, E-258, among others), and E-309 reran two archived experiments cleanly; most other results still need off-repository scripts. FACT-11, which names only E-220, is out of date (OI-419).", ["E-228", "E-258", "E-309", "OI-419"]),
 "Q-1851": ("An independent team could not reproduce results from the released materials alone; scripts are off the repository.", "An independent team could not reproduce most results from the released materials alone: some scripts are in the repository (E-220, E-228 to E-231, E-258), but most are off it, and E-309's clean reruns were made in the project's own workspace, not by an outside team (FACT-11 is out of date, OI-419).", ["E-228", "E-258", "E-309", "OI-419"]),
 "Q-2042": ("except TP-09, P4 and part of P3, which await desk numbers.", "except TP-09, P4, part of P3 and TP-28, which await desk numbers (FACT-04 as corrected by E-224; OI-371).", ["E-224"]),
 "Q-0036": ("but the word 'validated' is still the name for levels 4 and 5, which can read as physical validation; separate ladders are open (OI-272).", "and since E-225 no level is called validated; showing separate ladders for documented, reviewed and tested is still open (OI-272).", ["E-225"]),
 "Q-2295": ("thermal events and crop survival are not.", "a 100 h no-power hold of the crops at 10 degC is designed (E-069), and wheat seedlings recover after 2 days of darkness, not 4 (E-084, OI-83); survival of the other crops and other thermal events are not worked.", ["E-069", "E-084", "OI-83"]),
 "Q-2020": ("Thermal loads enter ESM as cooling power, not as a separate comparison.", "Peak habitat heat (297.5 kW) and radiator area (767 to 1,390 m2) are sized (E-205), but there is no closed heat account over the stay to compare options on (OI-297).", ["E-205"]),
 "Q-1071": ("(startup share, per-room re-sizing)", "(per-room re-sizing; the startup share was rerun on P10 in E-258)", ["E-258"]),
 "Q-2681": ("The 40.8% share is not independently reproducible from the repository.", "E-258's script and frozen inputs in the repository reproduce the 40.8% share on P9 (rule K1), with a separate day-by-day check at 42.36% on P10; no one outside the project has rerun it, and E-047's own files are not in the repository.", ["E-258"]),
 "Q-0899": ("software versions are not recorded.", "BioSim versions are recorded (E-259 pins the commit; E-261 on name the m2t_biosim version), but Python, Java and library versions are not.", ["E-259", "E-261"]),
 "Q-0725": ("AI model versions and prompts are not recorded.", "Prompts are kept for several AI runs (E-250, the E-311 sweep instructions, the E-314 writer template), but model versions are recorded only by family name (opus, sonnet), not the exact version.", ["E-250", "E-311", "E-314"])}
F = {"Q-2233": "OI-377", "Q-1102": "OI-350", "Q-3144": "OI-358", "Q-0069": "OI-372", "Q-0919": "OI-385", "Q-2247": "OI-380", "Q-1597": "OI-372", "Q-2734": "OI-386",
     "Q-2342": "OI-382", "Q-1506": "OI-356", "Q-2011": "OI-344", "Q-3128": "OI-388", "Q-0264": "OI-372", "Q-0918": "OI-372", "Q-1663": "OI-372",
     "Q-2444": "OI-420", "Q-2341": "OI-421", "Q-0698": "OI-422"}
done = set()
for b in ("B05", "B06"):
    f = f"{P}/b_E314_{b}.jsonl"; L = [json.loads(l) for l in open(f)]
    for a in L:
        q = a["qid"]
        if q in B:
            old, new, ev = B[q]; assert old in a["basis"], q
            a["basis"] = a["basis"].replace(old, f"~~{old}~~ {new}") + BN
            a["evidence"] = list(dict.fromkeys(list(a.get("evidence") or []) + ev)); done.add(q)
        if q in F:
            old = a.get("fix"); new = F[q]; assert old and old != new, q
            a["fix"] = new
            a["basis"] += f" [Fix changed from {old} to {new} during E-314 stage 3 writing: {old} does not name this gap; the writer's flag was checked against the open item texts; chosen by Claude [CL].]"
            fu = a["follow_up"]
            fu["why_not"]["text"] = fu["why_not"]["text"].replace(old, new)
            fu["links"] = [{"id": new, "why": "the open item for this gap"}] + [l for l in fu["links"] if l["id"] != new]
            fu["recheck_when"] = fu["recheck_when"].replace(old, new)
            done.add(q)
    open(f, "w").write("".join(json.dumps(a, ensure_ascii=False) + "\n" for a in L))
print(len(done), sorted(set(B) | set(F) - done))
