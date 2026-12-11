"""E-388: re-record answers whose cited records changed in Rev FE (D-001 revision table; D-201 Moon survival load row now 35 to 43 kW from E-386; D-210 rating note now at most 48 kW on Mars, about 300 A)."""
import json
P = "projects/mars-to-table"; REL = "2026-12-11-RevFE-E-388"
KEEP = ("qid", "answer", "basis", "evidence", "facts", "maturity", "codes", "stage", "fix", "reopen_if")
cur = lambda q: {k: v for k, v in json.load(open(f"{P}/answers/{q}.json"))["history"][-1].items() if k in KEEP and v is not None}
D001 = "D-001's revision table now lists Rev FE"
D201 = "D-201's survival load row now prints the itemized Moon range, 35 to 43 kW (E-386), in place of 32 to 43 kW (C-253); the Earth twin sheet D-202 reads 'not itemized' (OI-523)"
WHY = {"Q-0023": D001, "Q-1855": D001, "Q-0056": D001 + "; the answer names no revision letter",
       "Q-2103": D201 + "; E-386 redid the nominal battery hours, but reduced storage (a failed string, cold or aged cells) is still not worked",
       "Q-2468": D201, "Q-2469": D201, "Q-2571": D201, "Q-2581": D201,
       "Q-3187": "D-210's rating note now gives the itemized survival load, at most 48 kW on Mars (E-386), about 300 A; both buses are still fed from MDP-01 and BKP-HAB, so a fault taking out both sources is still not ruled out"}
out = []
for q, why in WHY.items():
    a = cur(q); a["qid"] = q; a["basis"] += f" [Re-recorded for release {REL}: {why}; this answer does not rest on the change, so it is unchanged; checked against the record; chosen by Claude [CL].]"; out.append(a)
open("/home/claude/m2t_research/E388/rerecord_FE.jsonl", "w").write("\n".join(json.dumps(x, ensure_ascii=False) for x in out) + "\n"); print(len(out))
