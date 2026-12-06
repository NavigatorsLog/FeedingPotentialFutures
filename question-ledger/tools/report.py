"""Write a one-page public status of the ledger: site/ledger.html. Usage: python3 tools/report.py projects/mars-to-table"""
import json, sys, glob, collections, html
P = sys.argv[1]; S = json.load(open(f"{P}/ledger_status.json"))
logs = [json.load(open(f)) for f in sorted(glob.glob(f"{P}/reviews/log/*.json"))]
# E-246: two-model logs list each reviewer; each reviewer's reading of a decoy is one trial. Disagreements are split or both-disagree items.
dec_n = sum(sum(r.get("decoys", 0) for r in l["reviewers"]) if "reviewers" in l else l["decoys"] for l in logs)
dec_c = sum(sum(r.get("caught", 0) for r in l["reviewers"]) if "reviewers" in l else l["decoys_caught"] for l in logs)
dis = sum(len(l.get("split", [])) + len(l.get("disagree_both", [])) if "reviewers" in l else len(l["disagree"]) for l in logs)
agr = sum(l.get("agree_both", 0) if "reviewers" in l else l["agree"] for l in logs)
rows = "".join(f"<tr><td>{html.escape(k)}</td><td>{v['n']}</td></tr>" for k, v in S["failing"].items())
facts = json.load(open(f"{P}/facts.json"))["facts"]
frows = "".join(f"<tr><td>{f['id']}</td><td>{html.escape(f['statement'])}</td><td>{'holds' if S['facts'].get(f['id']) else 'NO LONGER HOLDS'}</td></tr>" for f in facts)
page = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><title>Question ledger status</title><style>body{{font-family:sans-serif;max-width:1000px;margin:2em auto;line-height:1.5}}table{{border-collapse:collapse}}td,th{{border:1px solid #999;padding:4px 8px;vertical-align:top}}</style></head><body>
<h1>Question ledger: every question, every release</h1>
<p>Release {S['release']}. AI safety gate not yet passed; human review required (DR-25).</p>
<p><b>{S['answered']} of {S['questions']}</b> questions answered for this release ({S['by_answer'].get('Yes',0)} Yes, {S['by_answer'].get('No',0)} No, {S['by_answer'].get('N/A',0)} not applicable). <b>{S['passing']}</b> pass every rule including an independent review. Verdict: <b>{S['verdict']}</b>. The check fails until every question is answered and reviewed; that is intended.</p>
<p>Independent review so far (AI reviewer, blind): {agr} agreed, {dis} disagreed and were re-answered; planted wrong answers caught {dec_c} of {dec_n}. The checker's own planted decoys caught: {S['decoys']['caught']} of {S['decoys']['n']}.</p>
<h2>What still fails</h2><table><tr><th>Rule</th><th>Answers</th></tr>{rows}</table>
<h2>Standing facts many answers rest on</h2><table><tr><th>ID</th><th>Statement</th><th>Now</th></tr>{frows}</table>
<p>Rules, tools and every answer: question-ledger/ in the repository. A Yes needs present evidence; a plan, a model alone or an AI review is not a Yes.</p></body></html>"""
open("../site/ledger.html", "w").write(page); print("site/ledger.html written")
