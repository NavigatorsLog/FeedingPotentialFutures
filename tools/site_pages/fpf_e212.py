"""E-212: Claims and evidence page. Each headline design claim on the site, traced to its evidence (R-03 C10, R-04 section 11)."""
import json, os
from build import shell, chips, E, S

TP_DOC = "https://docs.google.com/document/d/1qBRP9TGWExA3PX_4JI315_i9DfCcv7M8CXilSL0GFho/edit"  # v7 (v6, v5 superseded)
LEVEL = {1: "1 Asserted", 2: "2 Sourced", 3: "3 Recomputed", 4: "4 Independently re-derived", 5: "5 Stress-tested"}
PAGE = {"moon.html": "The Moon", "mars.html": "Mars", "earth.html": "Earth", "index.html": "Home", "why.html": "Why grow food"}


import json as _json, os as _os
def _revnote(checked, sheets):
    # 2026-12-03 (outside review): say whether a claim checked against an older drawing revision still holds on the current one,
    # from the sheets that changed between them (data/sheet_changes.json, E-248). Never relabel a claim as re-checked.
    try:
        import build as _B; cur = _B.BASE["revision"]
        if checked == cur or not sheets: return ""
        ch = _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "data", "sheet_changes.json"))).get(f"{checked}->{cur}")
        if ch is None: return f'<br><span class="src">Checked against Rev {checked}; the current set is Rev {cur}, not yet compared for this claim.</span>'
        hit = sorted(set(sheets) & set(ch))
        if hit: return f'<br><span class="src">Checked against Rev {checked}; changed in Rev {cur}: {", ".join(hit)}. Recheck needed.</span>'
        return f'<br><span class="src">Checked against Rev {checked}. None of these sheets changed in Rev {cur} (E-248), so the references hold.</span>'
    except Exception as ex:
        return f'<br><span class="src">Revision comparison unavailable ({ex}).</span>'

def _load():
    d = json.load(open(os.path.join(S, "assets", "data", "claims_dashboard.json")))
    return d["claims"], d["summary"]


def _claim_html(c, e):
    pairs = ([e["correction"]] if e.get("correction") else []) + e.get("corrections", [])
    if pairs:
        t = E(c["text"])
        for p in pairs:
            o, n = p["old"], p["new"]
            assert E(o) in t, (c["id"], o)
            t = t.replace(E(o), f"<s>{E(o)}</s> {E(n)}", 1)
        for q in e.get("qualifications", []):
            assert E(q["after"]) in t, (c["id"], q["after"])
            t = t.replace(E(q["after"]), E(q["after"]) + f'<b>{E(q["add"])}</b>', 1)
        return t + ' <span class="chip alert">corrected</span>'
    if e.get("qualifications"):
        t = E(c["text"])
        for q in e["qualifications"]:
            assert E(q["after"]) in t, (c["id"], q["after"])
            t = t.replace(E(q["after"]), E(q["after"]) + f'<b>{E(q["add"])}</b>', 1)
        return t + ' <span class="chip alert">qualified</span>'
    return E(c["text"])


def _tests(e):
    t = "".join(f'<a class="chip" href="{TP_DOC}">{E(x)}</a>' for x in e["tests"])
    gap = f'<p class="src" style="margin-top:6px">Gap: {E(e["test_gap"])}</p>' if e.get("test_gap") else ""
    return (t or '<span class="chip alert">no physical test written</span>') + gap


def _holds(e):
    h = "".join(f'<a class="chip" href="drawings.html#D-003">HOLD {n}</a>' for n in e.get("holds_open", []))
    return h or '<span class="src">none open</span>'


def page_claims():
    C, Sm = _load()
    rows, cards = [], []
    for c, e in C:
        lvl = e["maturity"]
        rows.append(f'<tr><td style="white-space:nowrap"><a href="#{c["id"]}">{c["id"]}</a></td><td>{E(c["topic"])}</td><td>{PAGE[c["page"]]}</td><td class="num">{lvl}</td>'
                    f'<td>{("partly" if e.get("test_gap") else "yes") if e["tests"] else "<b>none</b>"}</td><td class="num">{len(e.get("holds_open", []))}</td><td>{"corrected" if (e.get("correction") or e.get("corrections")) else ("qualified" if e.get("qualifications") else "")}</td></tr>')
        src = chips(e["experiments"] + e["decisions"] + [x for x in e.get("other", []) if not x.startswith("ConOps")])
        sheets = chips(e["sheets"]) or f'<span class="src">{E(e.get("no_sheet", ""))}</span>'
        cards.append(f'''<details class="facet" id="{c["id"]}" style="margin-top:12px"><summary><b>{c["id"]}</b> · {E(c["topic"])} ({PAGE[c["page"]]}) · maturity {lvl}</summary>
<p class="alu" style="margin-top:10px">{_claim_html(c, e)}</p>
<p class="src"><b>In short:</b> {E(e["plain"])}</p>
<div class="tbl"><table><tbody>
<tr><th>1 Source experiment or decision</th><td>{src}</td></tr>
<tr><th>2 Drawing, Rev {Sm["rev"]}</th><td>{sheets}{_revnote(Sm["rev"], e["sheets"])}</td></tr>
<tr><th>3 Maturity</th><td>{LEVEL[lvl]}. {E(e["maturity_basis"])}</td></tr>
<tr><th>4 Open holds</th><td>{_holds(e)}</td></tr>
<tr><th>5 Hazard groups</th><td>{"".join(f'<span class="chip">{E(g)}</span>' for g in e["hazards"]) or '<span class="src">none recorded</span>'}</td></tr>
<tr><th>6 Failure cases</th><td>{E(e["failure_case"])}</td></tr>
<tr><th>7 Physical test that closes it</th><td>{_tests(e)}</td></tr>
<tr><th>8 Who must review it</th><td>{E(e["discipline"])}. Reviewer: {E(e["reviewer"])}.</td></tr>
</tbody></table></div></details>''')
    body = f'''
<section class="band"><div class="wrap">
<span class="kicker">CLAIMS AND EVIDENCE · E-212 · {Sm["date"]}</span><h1 style="font-size:clamp(40px,6vw,72px)">What each claim <em>rests on</em>.</h1>
<p class="lede">The site makes {Sm["n"]} headline claims about the design. Each one is traced here to the experiment or decision behind it, the drawing, how mature it is, what is still open, what could go wrong, the test that would prove it, and who must review it.</p>
<div class="grid g3" style="margin-top:24px">
<div class="facet"><div class="stat">{Sm["corrected"]}<small>claims were wrong, overstated, or changed by a later decision, and are corrected under strike-through</small></div></div>
<div class="facet"><div class="stat"><s>{Sm["no_test_e212"]}</s> {Sm["no_test"]}<small>claims have no physical test written. E-212 found {Sm["no_test_e212"]}, including the headline one (how much food the rooms grow); test procedures v6 wrote TP-20 to TP-28 for them. The {Sm["no_test"]} left are a crew dose, a maker's choice and a study. None of the tests has been run.</small></div></div>
<div class="facet"><div class="stat">0<small>claims reviewed by a person. Every one waits on the human review (DR-25)</small></div></div>
</div>
<p class="alu" style="margin-top:18px">Maturity runs 1 Asserted, 2 Sourced, 3 Recomputed, 4 Independently re-derived, 5 Stress-tested. Here: {Sm["levels"]}. Nothing has been tested on hardware. A claim takes the level of its weakest number, and a checker (E-212) refuses any level the cited evidence does not support.</p>
<p class="src">How the claims were chosen [CL]: every design fact on the Moon, Mars and Earth pages, the home page's growing-area and menu figures, and the three numbers on the Why page. Counts of sheets and experiments are checked by the release gate instead. Every ID below was checked to exist, every number was found in its cited source, and every open hold was checked against D-003 and D-005. That proves the claims are traceable, not that they are right.</p>
</div></section>
<section class="band" style="padding-top:0"><div class="wrap"><h2>All {Sm["n"]} claims</h2>
<div class="tbl"><table><thead><tr><th>ID</th><th>Claim</th><th>Page</th><th>Maturity</th><th>Test written</th><th>Open holds</th><th></th></tr></thead><tbody>{"".join(rows)}</tbody></table></div>
{"".join(cards)}
<p style="margin-top:20px">{chips("E-212, E-210, E-199, E-201, D-003, D-005")} <a class="chip" href="{TP_DOC}">Earth-twin test procedures v7</a> <a class="chip" href="assets/data/claims_dashboard.json">Data (JSON)</a> <a class="chip" href="reports/E-219.html">E-219 language fixes</a> <a class="chip" href="reports/R-05.html">R-05 review register</a> <a class="chip" href="reports/R-05-loop.html">Review loop and question bank</a> <a class="chip" href="assets/data/R05_external_question_bank_v1.json">Question bank (JSON)</a> <a class="chip" href="ledger.html">Question ledger status</a></p>
</div></section>'''
    return shell("claims.html", "Claims and evidence", "Each headline design claim traced to its experiment, drawing, maturity, holds, hazards, failure cases, test and reviewer.", body)
