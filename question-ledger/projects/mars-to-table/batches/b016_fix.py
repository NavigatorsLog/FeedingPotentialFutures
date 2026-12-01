"""Corrections to b011_fix and b015: a recount of TP v7 found that 31 of the 35 procedures state what a pass and a fail
mean for the design (bold Pass: and Fail: lines; TP-03, TP-06, TP-24, TP-25 do not), and 31 describe the article,
materials or method. b011_fix had said one and 21. Also two answers that tripped rule L8 on wording."""
from helpers import *
TPMD = EVD + "Earth_twin_test_procedures_v7.md"
OPEN = "Read as: can the project answer this for the items it applies to? [CL]"
N("Q-0666","No test result exists yet to update a model; 31 of the 35 procedures say what a pass and a fail mean for the design, but not which model value changes.",["NT"],"OI-268",[TPMD],None,["FACT-01"])
N("Q-1108","31 of the 35 procedures describe the test article, materials or method; four (TP-03, TP-06, TP-24, TP-25) do so only partly, and none gives the drawing revision of the article.",["MI"],"OI-268",[TPMD])
N("Q-1110","Test limitations are stated for a few procedures (for example TP-01 limited to its test atmosphere), not generally.",["ND"],"OI-268",[TPMD])
N("Q-1676",OPEN+" 31 of the 35 procedures say what a fail means for the design; TP-03, TP-06, TP-24 and TP-25 do not.",["MI"],"OI-268",[TPMD])
N("Q-1348","No written process updates models from test data; 31 of the 35 procedures say what a pass and a fail mean for the design, not for the model.",["ND"],"OI-268",[TPMD])
Y("Q-1819","The 0.15 m is worked against the Starship cargo envelope from its users guide, on the floor and on an adapter (E-198).",["E-198"],"E2","If the vehicle envelope changes or the guide is found misread.")
Y("Q-1838","Untested designs are described as proposed or desk results; the language checker flags wording that implies test results (E-221, E-222).",["E-222",SAFETY],"E2","If an untested design is found described as demonstrated.",["FACT-01"])
Y("Q-1786","TP-01 runs at 56.5 kPa and 37% oxygen, above case A's 34%, so NASA's elevated-oxygen data can be reused.",["TP-01"],"E1","If a credible oxygen fraction above 37% is found.")
emit("b016_fix.jsonl")
