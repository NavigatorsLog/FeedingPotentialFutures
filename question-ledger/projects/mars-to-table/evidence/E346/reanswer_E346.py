import json
A="/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/answers/"
REL="2026-12-09-RevEO-E-346"
def cur(q):
    h=json.load(open(A+q+".json"))["history"]; return [x for x in h if x["release"]==REL][0]
TP="question-ledger/projects/mars-to-table/evidence/Earth_twin_test_procedures_v7.md"
NOTE=" [Re-answered for release %s in E-346 (OI-445): %s; the 'no test has been run' N/A answered a question that applies now; chosen by Claude [CL].]"%(REL,"%s")
NEW={
"Q-2990":("No","No: no procedure requires the data acquisition clocks to be synchronised, and the procedures do not set how each reported value traces to a run time (OI-268). Matches Q-2989.","OI-268",["ND"],[TP,"OI-268"],None,"read at procedure level, as sibling Q-2989"),
"Q-2996":("No","No: no procedure says how a safety-related deviation is escalated or to whom; stop authority is written for one procedure only (TP-28, Q-2864), and stop conditions and emergency arrangements for the rest are open (OI-370).","OI-370",["ND"],[TP,"OI-370"],None,"an escalation rule should exist before any run"),
"Q-2997":("Yes","Yes, as a rule: common rule 2 of the test procedures requires every run to be reported, including failed and aborted runs and their reasons. No run has happened yet, so no aborted run has been kept or lost. Matches Q-2772.",None,[],[TP],"a procedure version drops common rule 2, or any run (aborted or not) is found unreported","the rule exists now"),
"Q-3001":("No","No: no written rule lets a test anomaly invalidate earlier results or routes a result to the records it changes; each procedure says what a pass or fail changes in the design, but not which earlier evidence it voids (OI-379).","OI-379",["ND"],[TP,"OI-379"],None,"an invalidation rule should exist before any run"),
"Q-3006":("Yes","Yes, as a rule: common rule 4 says each repeat is a fresh specimen, batch or start, not a re-read of the same one, and procedures name their independent unit (for example TP-19: one person, repeats within a person averaged). No data exist yet to apply it to.",None,[],[TP],"a procedure counts re-reads or re-processing of one specimen as independent repeats, or drops its independent unit","the rule exists now"),
"Q-3011":("No","No, partly: every pass rule requires all of its parts to hold, and a failed control or decoy makes the run invalid and unscored (common rule 3), but no rule defines an inconclusive result or says it cannot be counted as a pass (OI-268).","OI-268",["ND"],[TP,"OI-268"],None,"the rule should exist before any run"),
"Q-2771":("No","No: some predictions are compared with observations (E-037 against facility non-lighting power; E-007 against EDEN ISS), but no model is compared with data at mission conditions (OI-349). Matches Q-2826 and Q-2766.","OI-349",None,["OI-349"],None,"sibling Q-2826 asks the same thing and is answered now"),
"Q-2870":("No","No: the test interfaces are not identified in the procedures (Q-2982), so whether they are representative cannot be shown; representativeness of articles and interfaces is listed in OI-370.","OI-370",["ND"],[TP,"OI-370"],None,"representativeness can be judged from the written procedures, as sibling Q-2982"),
}
for q,what in (("Q-2942","whether it invalidates previous evidence"),("Q-2943","whether it requires a revised model"),("Q-2944","whether it requires a revised safety analysis"),("Q-2945","whether it requires a new physical test"),("Q-2947","whether it changes resource consumption"),("Q-2948","whether it changes mission endurance"),("Q-2949","whether it changes the architecture decision")):
    fix="OI-379" if q=="Q-2942" else "OI-274"
    NEW[q]=("No","No: when a design change supersedes earlier work, there is no standing step that checks %s; changes are traced case by case (OI-262 for the bigger crop plan), and the impact list is still open (%s). Matches Q-2946."%(what,fix),fix,None,[fix,"OI-274"] if fix!="OI-274" else ["OI-274"],None,"read as the superseding change, as sibling Q-2946 was in E-341")
sib={"Q-2771":"Q-2826"}
out=[]
for q,(ans,txt,fix,codes,ev,reopen,why) in NEW.items():
    h=cur(q); assert h["answer"]=="N/A" and "No test has been run" in h["basis"]
    if codes is None: codes=cur(sib.get(q,"Q-2946")).get("codes") or ["ND"]
    rec={"qid":q,"answer":ans,"basis":"~~"+h["basis"]+"~~ "+txt+NOTE%why,"evidence":ev,"facts":[],"codes":codes if ans=="No" else [],"fix":fix}
    if reopen: rec["reopen_if"]=reopen
    out.append(rec)
open("reanswer_E346.jsonl","w").write("\n".join(json.dumps(r,ensure_ascii=False) for r in out)+"\n")
print(len(out),[ (r["qid"],r["answer"],r["fix"],r["codes"]) for r in out])
