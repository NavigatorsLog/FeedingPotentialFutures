"""Readiness gate page (E-257, 2026-12-03). Christopher: "Readiness gate works. Proceed." Every line is read from
site/assets/data/readiness.json (the E-257 item list); nothing is typed here."""
import os, json, collections
import build as B
E = B.E
def page_readiness():
    d = json.load(open(os.path.join(B.S, "assets", "data", "readiness.json"), encoding="utf-8"))
    items = d["items"]; c = collections.Counter(i[3] for i in items)
    order = ["FAIL", "MISSING", "PARTIAL", "IN PROJECT", "READY"]
    groups = collections.OrderedDict()
    for i in items: groups.setdefault(i[1].split(" (")[0].split(":")[0], []).append(i)
    rows = "".join(f'<tr><td>{E(i[0])}</td><td>{E(i[1])}</td><td>{E(i[2])}</td><td><b>{E(i[3])}</b></td><td>{E(i[4]).replace('&lt;s&gt;', '<s>').replace('&lt;/s&gt;', '</s>')}</td><td>{E(i[5])}</td></tr>' for i in sorted(items, key=lambda i: (order.index(i[3]), i[0])))
    tally = ", ".join(f"{c[s]} {s.lower()}" for s in order if c[s])
    body = f'''<section class="band"><div class="wrap narrow"><span class="kicker">READINESS GATE · E-257</span>
<h1 style="font-size:clamp(38px,5vw,64px)">Is it ready to send?</h1>
<p class="lede">Every requirement in NASA's Mars to Table rules, with an honest status. {len(items)} items: {tally}. Status: <b>not ready</b>.</p>
<div class="note" role="note"><b>How to read this.</b> AI safety gate not yet passed; human review required (DR-25). Statuses were set by Claude [CL] and nobody else has checked them; this page gives no points, because scoring our own project would be grading ourselves. The rules are transcribed in <a href="https://github.com/NavigatorsLog/FeedingPotentialFutures/blob/main/docs/Mars_to_Table_rules_extract_2026.md">the rules extract</a>. Reports: <a href="reports/E-257.html">E-257</a> (this gate), <a href="reports/E-258.html">E-258</a> (the one fail).</div>
<p><b>Ready to send when:</b> {E(d["gate_rule"].split("when ")[1].split(" Fixed")[0])}</p>
<div style="overflow-x:auto"><table class="t"><thead><tr><th>ID</th><th>Kind</th><th>Requirement</th><th>Status</th><th>Evidence now</th><th>Next step</th></tr></thead><tbody>{rows}</tbody></table></div>
</div></section>'''
    return B.shell("readiness.html", "Readiness gate", "Every requirement in the Mars to Table rules, with its current status: what is ready, what is partial, what is missing.", body)
