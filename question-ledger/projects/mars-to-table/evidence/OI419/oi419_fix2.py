"""OI-419 after blind review P217 (both reviewers): Q-1274 and Q-1342 said Yes 'for every experiment', which the record does not support. Changed to No; chosen by Claude [CL]."""
import json, copy
exec(open("/home/claude/m2t_research/OI419/oi419_fix.py").read().split("NOTE =")[0])
NEW = {
 "Q-1274": "Not all: inputs and outputs are kept with hashes for most experiments, in the repository from E-220 on (89 experiments) and on Drive and D: before that, but E-309 found 97 hash-listed files absent from the archive, some experiments hash no script (E-047, E-049, E-050), and the BioSim program is not archived.",
 "Q-1342": "Not all: model scripts and outputs are archived with hashes for most experiments, in the repository from E-220 on (89 experiments) and on Drive and D: before that, but the BioSim program, the main life-support model, is not archived (E-309), and 97 hash-listed files are absent.",
}
OUT = []
for q, new in NEW.items():
    a = cur(q); b = a["basis"]
    i = b.index("~~", 2) + 2; j = b.find(" [", i)
    core = b[i:j].strip()
    a["basis"] = b[:i] + f" ~~{core}~~ {new}" + b[j:] + " [Answer changed from Yes to No after ledger blind review P217 (both reviewers: 'every experiment' overclaims; E-309 found 97 hash-listed files absent and the BioSim program not archived); chosen by Claude [CL].]"
    a["answer"] = "No"; a["codes"] = ["ME"]; a["fix"] = "OI-282"
    a.pop("maturity", None); a.pop("reopen_if", None)
    OUT.append(a)
with open("/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/batches/b_OI419_2.jsonl", "w") as f:
    for x in OUT: f.write(json.dumps(x, ensure_ascii=False) + "\n")
print([(x["qid"], x["answer"]) for x in OUT])
