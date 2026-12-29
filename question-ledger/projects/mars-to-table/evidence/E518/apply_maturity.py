"""Lower headline claims that stood above the experiments they cite (found by a blind reader of packet P409, 2026-12-29). Run once from the repository root.
AI safety gate not yet passed; human review required (DR-25)."""
import html, json, re
D = "site/assets/data/claims_dashboard.json"; H = "site/claims.html"
cd = json.load(open(D, encoding="utf-8")); t = open(H, encoding="utf-8").read()
LV = {1: "1 Asserted", 2: "2 Sourced", 3: "3 Recomputed"}; SUP = '<span class="sup"> (superseded)</span>'
NEW = {"PC-03": (1, "its only experiment, E-088, is maturity 1"), "PC-05": (1, "E-137 is maturity 1"), "PC-08": (1, "E-048, E-185 and E-187 are maturity 1 and the 98% is a planning value"),
 "PC-09": (1, "E-068 and E-069 are maturity 1"), "PC-10": (1, "the times come from E-049 and E-516, both maturity 1"), "PC-11": (1, "E-107, E-109 and E-118 are maturity 1"),
 "PC-12": (1, "E-094, E-138 and E-516 are maturity 1"), "PC-13": (1, "it cites a drawing and a decision, no experiment above maturity 1"), "PC-15": (1, "E-096 is maturity 1"),
 "PC-17": (2, "E-046 is maturity 2"), "PC-18": (1, "E-048, E-185 and E-340 are maturity 1"), "PC-19": (1, "its number comes from E-340, maturity 1, and E-517 found BioSim's wheat makes 72% more oxygen than our planning rate (OI-610)"),
 "PC-20": (1, "E-190 and E-193 are maturity 1")}
SRC = {"PC-04": ["SRC-79", "SRC-80"], "PC-06": ["SRC-95", "SRC-218"]}; EXP = {"PC-10": ["E-049", "E-516"]}
def one(s, a, b): assert s.count(a) == 1, (a[:80], s.count(a)); return s.replace(a, b)
parts = re.split(r'(?=<details class="facet" id="PC-\d\d")', t); assert len(parts) == 21
for a, b in cd["claims"]:
    i = b["id"]; k = [n for n, p in enumerate(parts) if p.startswith(f'<details class="facet" id="{i}"')][0]; p = parts[k]
    if i in NEW:
        lv, why = NEW[i]; old = b["maturity"]; assert lv < old
        p = one(p, f"maturity {old}</summary>", f"maturity {lv}</summary>"); p = one(p, f"<tr><th>3 Maturity</th><td>{LV[old]}. ", f"<tr><th>3 Maturity</th><td>{LV[lv]}. <s>Maturity {old}</s>{SUP} Maturity {lv} since 2026-12-29: {html.escape(why)}. ")
        b["maturity"] = lv; b["maturity_basis"] = f"~~Maturity {old}~~ Maturity {lv} since 2026-12-29: {why}. {b['maturity_basis']}"
        row = re.search(rf'<tr><td style="white-space:nowrap"><a href="#{i}">.*?</tr>', parts[0], re.S).group(0); new = re.sub(rf'(</a></td><td>[^<]*</td><td>[^<]*</td><td class="num">){old}<', rf'\g<1>{lv}<', row); assert new != row, i; parts[0] = one(parts[0], row, new)
    if i in SRC:
        b["sources"] = SRC[i]; add = f" Outside sources: {' and '.join(SRC[i])}."; b["maturity_basis"] += add; m = re.search(r"<tr><th>3 Maturity</th><td>.*?</td></tr>", p, re.S).group(0); p = one(p, m, m[:-10] + add + "</td></tr>")
    if i in EXP:
        assert b["experiments"] == []; b["experiments"] = EXP[i]; c = "".join(re.search(rf'<tr><th>1 Source experiment or decision</th><td>(<a class="chip"[^>]*>E-091</a>)', "".join(parts)).group(1).replace("E-091", e) for e in EXP[i]); p = one(p, "<tr><th>1 Source experiment or decision</th><td></td></tr>", f"<tr><th>1 Source experiment or decision</th><td>{c}</td></tr>")
    if i == "PC-01": p = one(p, "~~Maturity 3~~", f"<s>Maturity 3</s>{SUP}")
    if i == "PC-12": b["plain"] += " The figure was from the earlier crop plan. Corrected."
    if i == "PC-13": b["failure_case"] = one(b["failure_case"], "(32 to 43 kW)", "(~~32 to 43 kW~~ 36 to 63 kW, D-202, E-389)")
    parts[k] = p
t = "".join(parts); n = {k: sum(b["maturity"] == k for a, b in cd["claims"]) for k in (1, 2, 3)}; print(n)
L = f"{n[1]} at level 1, {n[2]} at level 2, {n[3]} at level 3"
t = one(t, "Here: 2 at level 1, 6 at level 2, 12 at level 3 (E-223; was 1 at level 1, 6 at level 2, 13 at level 3).", f"Here: <s>2 at level 1, 6 at level 2, 12 at level 3 (E-223).</s>{SUP} {L}. On 2026-12-29 a blind review found claims shown above the experiments they cite; {len(NEW)} were lowered.")
t = one(t, "A claim takes the level of its weakest number, and a checker (E-212) refuses any level the cited evidence does not support.", "A claim takes the level of its weakest number and may stand no higher than the best experiment it cites; it may be called Sourced when it names an outside source. Every release now checks that limit.")
cd["summary"]["levels"] = f"{L} (2026-12-29: {len(NEW)} claims lowered to what their experiments support; was 2, 6 and 12 since E-223)"
open(H, "w", encoding="utf-8").write(t); json.dump(cd, open(D, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
