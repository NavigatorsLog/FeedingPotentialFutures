# E-346 classification under prereg_E346.md (frozen). Reading used [CL]: a question is
# practice now if it could be answered Yes today from paperwork alone (a rule, plan or
# procedure that should exist before any run); run-conditional if it asks about a built
# article, a run, its data or its outcome. Unclear items go to the named closest sibling.
import json
RUN="run-conditional"; PRA="practice now"
C={}
for q in ["Q-29%02d"%i for i in range(6,20)]: C[q]=(RUN,"anomaly investigation of a specific event; no run, no event",None)
for q in ("Q-2978","Q-2979","Q-2980","Q-2981","Q-2983"): C[q]=(RUN,"asks about the built test article or its tested configuration",None)
for q in ("Q-2994","Q-2995","Q-2998","Q-2999","Q-3002","Q-3003","Q-3004","Q-3005","Q-3007","Q-3010"): C[q]=(RUN,"asks about an executed run, its data or its result",None)
C["Q-2990"]=(PRA,"unclear (clock synchronisation is a setup requirement a procedure would state); closest sibling Q-2989 sampling frequency, judged at procedure level","Q-2989")
C["Q-2996"]=(PRA,"asks whether a rule exists for escalating safety-related deviations",None)
C["Q-2997"]=(PRA,"asks whether aborted runs are kept: a rule that exists before any run",None)
C["Q-3001"]=(PRA,"asks whether the project allows an anomaly to invalidate earlier results: a rule",None)
C["Q-3006"]=(PRA,"the replicate rule is set before any run (common rule 4)",None)
C["Q-3011"]=(PRA,"asks whether a rule stops inconclusive results counting as passes",None)
C["Q-2877"]=(RUN,"calibration at a test date needs a test date",None)
for q in ("Q-2768","Q-2769","Q-2770"): C[q]=(RUN,"unclear (properties of validation evidence); closest sibling Q-2767 in the same block (N/A)","Q-2767")
C["Q-2771"]=(PRA,"unclear; closest sibling Q-2826 asks the same thing (predictions compared with observations) and is judged now","Q-2826")
for q in ("Q-2865","Q-2866","Q-2867","Q-2868","Q-2869","Q-2871","Q-2872","Q-2873"): C[q]=(RUN,"asks about the tested article or a test result",None)
C["Q-2870"]=(PRA,"representativeness of the test interfaces can be judged from the written procedures; sibling Q-2982 (interfaces identified) is judged now","Q-2982")
C["Q-2855"]=(RUN,"conclusions of an executed test",None)
C["Q-1111"]=(RUN,"conditions and dates of runs exist only after runs",None)
C["Q-2941"]=(RUN,"names an anomaly; none exists without a run",None)
for q in ("Q-2942","Q-2943","Q-2944","Q-2945","Q-2947","Q-2948","Q-2949"): C[q]=(PRA,"unclear ('it' after Q-2941's anomaly, inside the superseded-change block); closest sibling Q-2946, re-read in E-341 as the superseding change","Q-2946")
for q in ("Q-2898","Q-2899","Q-2900","Q-2901","Q-2902","Q-2903","Q-2904","Q-2905"): C[q]=(RUN,"asks about a deviation during a run",None)
# controls (old texts said 'no test has been run')
CTRL={"Q-1117":(PRA,"asks whether results are used to update models: the plan should say how before any run"),
      "Q-2946":(PRA,"superseded-change block; asks whether a change is checked for new dependencies (NOT independent: it is the sibling used for Q-2942 to Q-2949)"),
      "Q-2898":(RUN,"first question of the deviation block")}
EXP={"Q-1117":PRA,"Q-2946":PRA,"Q-2898":RUN}
na=[l.split(" | ")[0] for l in open("na67.txt") if l.startswith("Q-")]
assert sorted(na)==sorted(C), (set(na)^set(C))
out={"items":{k:{"class":v[0],"why":v[1],"sibling":v[2]} for k,v in sorted(C.items())},
     "controls":{k:{"class":v[0],"why":v[1],"expected":EXP[k],"pass":v[0]==EXP[k]} for k,v in CTRL.items()},
     "tally":{RUN:sum(v[0]==RUN for v in C.values()),PRA:sum(v[0]==PRA for v in C.values())}}
json.dump(out,open("classify_E346.json","w"),indent=1); print(out["tally"],{k:v["pass"] for k,v in out["controls"].items()})
