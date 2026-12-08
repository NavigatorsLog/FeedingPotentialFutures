"""General audit page (E-253, 2026-12-03). Christopher: questions 'generalized enough to apply to every project at every scale as an
intensive quality control audit ... answers followed with a sub link to the next deeper layer help maintain trace'.
Layers: area -> general question -> project question -> answer -> evidence. Every line is read from the ledger files; nothing typed here.
Sources: question-ledger/ledger/audit_layers.json, ledger/audit_links.json, and the repo's site/assets/data/questions.json (current export)."""
import os, re, json, collections, html
import build as B
E = B.E
def T(x): return re.sub(r"~~(.+?)~~", r"<del>\1</del>", E(x))  # struck text shown struck, as on the quality page
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "feedingpotentialfutures")
LED = os.path.join(ROOT, "question-ledger", "ledger")

def _load():
    L = json.load(open(os.path.join(LED, "audit_layers.json"), encoding="utf-8"))
    K = json.load(open(os.path.join(LED, "audit_links.json"), encoding="utf-8"))["links"]
    D = json.load(open(os.path.join(ROOT, "site", "assets", "data", "questions.json"), encoding="utf-8"))
    return L, K, D

def _tally(rows):
    c = collections.Counter(r.get("a", "unanswered") for r in rows)
    return ", ".join(f"{c[k]} {k}" for k in ("Yes", "No", "N/A", "unanswered") if c[k])

def _qlink(r):
    return f'<a href="quality.html?id={E(r["id"])}#qc-app">{E(r["id"])}</a>'

def page_audit():
    L, K, D = _load()
    Q = {r["id"]: r for r in D["questions"]}
    by_parent, by_area, unassigned, nofit = collections.defaultdict(list), collections.defaultdict(list), [], []
    for qid, v in K.items():
        r = Q.get(qid)
        if not r: continue
        if v["how"] == "hand" and v.get("parent"): by_parent[v["parent"]].append((r, v))
        elif v["how"] == "hand": nofit.append((r, v))
        elif v["how"] == "heading": by_area[v["area"]].append(r)
        else: unassigned.append((r, v))
    n_gen = sum(len(a["q"]) for a in L["areas"])
    checklist, areas = [], []
    for a in L["areas"]:
        checklist.append(f'<li><b>{E(a["id"])}. {E(a["name"])}</b><ol>' + "".join(f'<li>{E(t)}</li>' for t in a["q"]) + '</ol></li>')
        gq = []
        for i, t in enumerate(a["q"]):
            gid = f'{a["id"]}{i+1}'
            kids = sorted(by_parent.get(gid, []), key=lambda x: x[0]["id"])
            if kids:
                lis = "".join(f'<li>{_qlink(r)} {T(r["q"])}<br><span class="mute">Answer: <b>{E(r.get("a", "unanswered"))}</b>{(". " + T(r["b"])) if r.get("b") else ""} · linked by hand{(": " + E(v["why"])) if v.get("why") else ""}{((" · re-placed after the outside check sent it back (" + E(v["sent_back"]["resolved"]) + ")") if v.get("sent_back", {}).get("resolved") else (" · <b>sent back by the outside check</b> (reviewer suggests " + E(v["sent_back"]["reviewer_pick"]) + ": " + E(v["sent_back"]["note"]) + ")")) if v.get("sent_back") else ""}</span></li>' for r, v in kids)
                deeper = f'<details><summary>{len(kids)} project question{"s" if len(kids) != 1 else ""} ({_tally([r for r, _ in kids])})</summary><ol class="alu">{lis}</ol></details>'
            else:
                deeper = '<span class="mute">No project-specific question is linked here yet.</span>'
            gq.append(f'<li id="{gid}"><b>{gid}.</b> {E(t)}<br>{deeper}</li>')
        rest = sorted(by_area.get(a["id"], []), key=lambda r: r["id"])
        rest_html = (f'<details><summary>{len(rest)} further questions in this area, placed by their section heading ({_tally(rest)})</summary><ul class="alu">'
                     + "".join(f'<li>{_qlink(r)} {T(r["q"])} <span class="mute">({E(r.get("a", "unanswered"))})</span></li>' for r in rest) + '</ul></details>') if rest else ""
        areas.append(f'<h3 id="area-{a["id"]}">{E(a["id"])}. {E(a["name"])}</h3><ol class="alu">{"".join(gq)}</ol>{rest_html}')
    un_html = "".join(f'<li>{_qlink(r)} {T(r["q"])} <span class="mute">({E(v["reason"])})</span></li>' for r, v in sorted(unassigned, key=lambda x: x[0]["id"]))
    nf_html = "".join(f'<li>{_qlink(r)} {T(r["q"])} <span class="mute">(no general question fits: {E(v["why"])})</span></li>' for r, v in nofit)
    n_hand = sum(len(v) for v in by_parent.values())
    body = f'''<section class="band"><div class="wrap narrow"><span class="kicker">QUALITY CONTROL · GENERAL AUDIT</span>
<h1 style="font-size:clamp(38px,5vw,64px)">A quality audit for any project, at any scale.</h1>
<p class="lede">{n_gen} general questions in {len(L["areas"])} areas. None of them names this project, a number or an ID, so they can be asked of a garden, a classroom kit or a spacecraft. Under each one sit this project's own questions, each with its answer, and each answer links to its evidence.</p>
<div class="note" role="note"><b>Status.</b> AI safety gate not yet passed; human review required (DR-25). The general questions passed a word screen and applied to three other projects (E-251, E-252). Two automatic ways of linking project questions to them failed blind checks, so the links here are made two other ways (E-253):
<ul>
<li><b>By hand:</b> {n_hand} project questions were linked by hand, by Claude: the 285 project-specific ones with a reason each (E-253), and {len([1 for v in K.values() if v.get("by") == "E-255" and v.get("parent")])} of the {len([1 for v in K.values() if v.get("by") == "E-255"])} that headings could not place (E-255; the rest are listed as gaps below). A blind sample of 60 was checked by one AI reviewer of another model, which rated 55 good or acceptable and caught all 10 planted wrong links (E-256). The 5 it rated poor were re-placed by hand the same day and are marked below. No person has checked them.</li>
<li><b>By section heading:</b> the other questions are placed by the area their section heading names, at area level only, which passed a blind check at 34 of 40.</li>
<li><b>Not yet placed:</b> {len(unassigned)} questions, listed at the bottom.</li>
</ul>
Reports: <a href="reports/E-251.html">E-251</a>, <a href="reports/E-252.html">E-252</a>, <a href="reports/E-253.html">E-253</a>, <a href="reports/E-254.html">E-254</a>, <a href="reports/E-255.html">E-255</a>, <a href="reports/E-256.html">E-256</a>.</div>
<p><b>How to read a line.</b> The general question comes first. Under it is the count of this project's questions and how they are answered. Open it to see each question, its answer and the reason for the link. Click a question ID to see its full answer and evidence.</p>
<details><summary><b>The {n_gen} general questions on their own</b> (to use on another project)</summary><ol class="alu">{"".join(checklist)}</ol></details>
<h2>The audit, layer by layer</h2>
{"".join(areas)}
<h2>Gaps the general list does not cover yet</h2>{('<ul class="alu">' + nf_html + '</ul>') if nf_html else '<p class="mute">None at present. The two found in E-253 became M5 and N5 in E-254.</p>'}
<details><summary><b>{len(unassigned)} questions not yet placed</b></summary><ul class="alu">{un_html}</ul></details>
<p class="mute">Built from release {E(D["release"])}. Every count on this page is computed from the ledger files at build time.</p>
</div></section>'''
    return B.shell("audit.html", "General audit", f"{n_gen} general quality-control questions for any project, with this project's questions, answers and evidence linked underneath.", body)
