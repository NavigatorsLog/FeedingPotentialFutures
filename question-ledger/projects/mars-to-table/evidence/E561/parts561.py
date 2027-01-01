"""E-561 rule 1: every part of a growth room that the sheets give power or a signal. python3 parts561.py OUT.json   AI safety gate not yet passed; human review required (DR-25)."""
import json, re, sys
P = "/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/evidence/drawings/"; SH = ["D-200", "D-210", "D-300", "D-310", "D-311", "D-320", "D-340", "D-412", "D-620", "D-622", "D-612", "D-621"]
POWER = ("FN", "P", "HTR", "HTT", "UV", "LED", "GHR", "TEL", "TSD", "PCK", "WSH", "RSD", "CTL", "SR", "IGN", "EOT"); INSTR = ("AT", "TT", "PT", "MT", "VT", "FT", "LT", "FS", "TS", "LS", "TSH", "TSL", "PDT", "TE", "HS", "ZS", "ZSG", "ZSE", "ES", "LC", "WT", "VC", "DPT", "QE", "PI", "FL", "WDT", "ANN"); VALVE = ("XV", "TCV", "FCV", "LCV", "PCV", "SOL", "DMP", "PDCV", "MVV", "EV")
NOT = {"P-CW-Gn", "P-NS-Gn", "WDT-Gn"}
def tags():
    out = {}
    for s in SH:
        t = [x["text"] for x in json.load(open(P + s + ".json"))["texts"] if x.get("role") != "titleblock"]; got = set()
        for x in t:
            for m in re.findall(r"\b([A-Z]{1,4}\d?)-([A-Z]+-)?(?:Gn|HV-Gn)((?:-[A-Z0-9]+)*)", x):
                a = re.search(r"\b" + m[0] + "-" + m[1] + r"(?:Gn|HV-Gn)" + re.escape(m[2]), x); got.add(a[0]) if a else None
        for a, b in zip(t, t[1:]):
            if a in INSTR and re.fullmatch(r"\d{3}", b): got.add(f"{a}-Gn-{b}")
        for k in got:
            h = k.split("-")[0]
            if h in POWER + INSTR + VALVE and k not in NOT: out.setdefault(k, []).append(s)
    return out
if __name__ == "__main__":
    o = tags(); json.dump(o, open(sys.argv[1], "w"), indent=1); print(len(o)); print({k: ",".join(v) for k, v in sorted(o.items())})
