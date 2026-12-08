"""Quality control page (2026-12-03): every question the work is held to, with its current answer, openly shared.
Data: site/assets/data/questions.json, written by question-ledger/tools/export_site.py on every release.
[CL] layout and wording by Claude."""
import json, os
import build as B
from build import shell, E, S

def page_quality():
    D = json.load(open(os.path.join(S, "assets/data/questions.json"), encoding="utf-8"))
    c = D["counts"]; dc = D.get("decoys", {})
    fmt = lambda n: f"{n:,}"
    stats = [(fmt(c["questions"]), "questions", "questions"), (fmt(c["no"]), "answered No: open gaps, each with a named fix", "no"),
             (fmt(c["yes"]), "answered Yes, within a stated scope", "yes"), (fmt(c["na"]), "N/A, each with a reason", "na"),
             (fmt(c["reviewed"]), "answers that passed blind review this release", "reviewed")]
    if dc.get("planted"): stats.append((f'{fmt(dc["caught"])} of {fmt(dc["planted"])}', "planted wrong answers caught by reviewers (see the correction below)", "decoys"))
    # 2026-12-03 (E-246): numbers are refreshed from questions.json on load, so nightly runs keep them current
    st = "".join(f'<div class="qcstat"><div class="stat" data-k="{k}">{v}</div><div class="mute">{E(t)}</div></div>' for v, t, k in stats)
    src = "".join(f'<li><b>{E(k)}</b> ({fmt(D["by_source"].get(k, 0))}): {E(v)}</li>' for k, v in D["sources"].items() if D["by_source"].get(k))
    codes = " · ".join(f'<b>{k}</b> {E(v)}' for k, v in D["codes"].items())
    added = [q for q in D["questions"] if q["src"] == "ADDED"]
    add_list = "".join(f'<li><a href="?id={E(q["id"])}#qc-app">{E(q["id"])}</a> {E(q["q"])} <span class="mute">(from {E(q["add"]["origin"])}, {E(q["add"]["date"])})</span></li>' for q in added)
    body = f'''<section class="band"><div class="wrap narrow"><span class="kicker">QUALITY CONTROL · THE QUESTIONS</span>
<h1 style="font-size:clamp(42px,6vw,76px)">Every question we hold the work <em>to</em>.</h1>
<p class="lede">This design is checked against {fmt(c["questions"])} questions, gathered from reviews of the work and added to whenever a new one turns up. Each question is answered Yes, No or N/A for every release, with the evidence behind the answer. Each answer is then checked by a second AI reviewer working blind, who knows that about one answer in ten was planted wrong and has to catch it. They are all here, as they stand today: what the design can answer, and what it cannot yet.</p>
<div class="qcstats">{st}</div><p class="mute" id="qc-auto" style="margin-top:14px"></p>
<div class="note" role="note" style="margin-top:22px"><b>What this is not.</b> Every answer and every review so far is by AI (Claude answering, independent AI reviewers checking). No person has reviewed them yet (DR-25). A Yes means the record shows it within the scope stated, mostly from desk work; it is not a test result. Release {E(D["release"] or "")}, ledger check: {E(D["check"] or "")}.</div>
</div></section>
<section class="band" style="padding-top:0"><div class="wrap" id="qc-app">
<h2 style="margin-bottom:10px">Search the questions</h2>
<label class="mute" for="qq">Search by word or ID (Q-0412, OI-303, E-245)</label><input class="search" id="qq" type="search" placeholder="for example: oxygen, fire, reproducible, test" autocomplete="off">
<div class="tabs" role="group" aria-label="Filter by answer"><button data-a="" aria-pressed="true">All</button><button data-a="No" aria-pressed="false">No (open gaps)</button><button data-a="Yes" aria-pressed="false">Yes</button><button data-a="N/A" aria-pressed="false">N/A</button><button data-a="ADDED" aria-pressed="false">Added during the work</button><button data-a="PENDING" aria-pressed="false">Awaiting review</button></div>
<div class="qcsel"><label>Source <select id="qsrc"><option value="">All sources</option></select></label> <label>Fix (open item) <select id="qfix"><option value="">Any fix</option></select></label> <label>Gap code <select id="qcode"><option value="">Any code</option></select></label></div>
<p class="count" aria-live="polite"></p><div class="results"></div><p><button class="btn ghost qcmore" hidden>Show more</button></p>
</div></section>
<section class="band" style="padding-top:0"><div class="wrap narrow">
<h2>Where the open work is</h2><p class="alu">Each No names the open item that would settle it. These are the open items named most often:</p><ol class="qcfix"></ol>
<h2 style="margin-top:40px">How to read an answer</h2>
<ul class="alu"><li><b>Yes</b>: present evidence shows it within a stated scope. It gives an evidence maturity, from E0 (assertion) through E2 (one desk analysis) and E3 (desk result repeated or recomputed) to E4 and above (tested hardware), and says what would turn it into a No. A plan, a model on its own or an AI review does not make a Yes.</li>
<li><b>No</b>: not shown yet, not met, contradicted or not enough information. It gives at least one gap code and the open item that would fix it. "Partly" is not an answer: a partial result is a No with the rest named.</li>
<li><b>N/A</b>: does not apply, with a reason of at least eight words that the reviewer must accept.</li></ul>
<p class="src">Gap codes: {codes}.</p>
<h2 style="margin-top:40px">How the list grows</h2>
<ol class="alu"><li>A question turns up that the list does not ask: an experiment fails a check, a reviewer catches a gap, a reader asks.</li>
<li>It is added with its origin and date. The tool refuses a question that repeats one already on the list (same words, or most of the same words).</li>
<li>From that moment the ledger check fails until the new question is answered and the answer passes blind review.</li>
<li>Every release asks every question again. When the evidence behind an answer changes, that answer goes stale and back into review.</li></ol>
<h2 style="margin-top:40px">How the checking runs</h2>
<ul class="alu"><li><b>Every change:</b> an automatic check on GitHub, with no AI in it, fails if any question lacks a current, reviewed answer. It also plants 27 broken answers of its own each run and must reject every one.</li>
<li><b>Every night (on trial, E-246):</b> one coordinator answers again anything that went out of date. It then deals out two packets of about 64 answers, with planted wrong answers mixed in. Each packet is read blind by two different Claude models working at the same time. A review counts only if both models catch every planted answer and both agree. Anything they disagree on goes back to be answered again. If any check fails, nothing is published. Packets with nothing new to review give older answers a second look, so the whole list is re-read in about 25 nights.</li>
<li><b>What the second look is not:</b> two Claude models share a maker and may share blind spots. A second look never raises an answer's evidence grade. An independent look still needs a person, or a reviewer from outside.</li>
<li><b>A correction (2026-12-03, OI-320):</b> in the reviews before E-246, each planted wrong answer sat in the same packet as the real answer to the same question. That made the planted one easier to spot, so the catch record from those rounds probably flatters the reviewers. From E-246 on, a planted answer is always to a question not otherwise in its packet.</li></ul>
<p class="alu">Added so far:</p><ul class="alu">{add_list or "<li>none yet</li>"}</ul>
<h2 style="margin-top:40px">Where the questions came from</h2><ul class="alu">{src}</ul>
<p class="src">Each question keeps the headings it sat under in its source, so it can be read in context. Repeats were merged before numbering. Long dashes in source text are shown shortened.</p>
<h2 style="margin-top:40px">Take the list with you</h2>
<p><a class="btn" href="files/question_ledger_questions_and_answers.csv" download>All questions and answers (CSV)</a> <a class="btn ghost" href="assets/data/questions.json" download>Same, as JSON</a> <a class="btn ghost" href="ledger.html">Ledger check status</a> <a class="btn ghost" href="audit.html">General audit (any project)</a> <a class="btn ghost" href="readiness.html">Readiness gate</a></p>
<p class="src">Anyone may use these questions to check their own work. If you think a question is missing, or an answer is wrong, tell Navigator's Log R&amp;D through <a href="https://navigatorslog.netlify.app">navigatorslog.netlify.app</a>.</p>
</div></section>'''
    head = '<script src="assets/quality.js" defer></script><style>.qcstats{display:grid;gap:18px;grid-template-columns:repeat(auto-fit,minmax(min(100%,170px),1fr));margin-top:28px}.qcstat .stat{font-size:clamp(30px,3.6vw,46px)}.qcsel{display:flex;flex-wrap:wrap;gap:12px;margin:4px 0 14px}.qcsel label{font-size:14px;color:var(--mute)}.qcsel select{min-height:44px;max-width:100%;margin-left:6px;background:#0b1119;color:var(--ink);border:1px solid var(--line2);border-radius:10px;padding:0 10px;font:400 14px var(--sans)}.rec .ans{font:400 12px/1 var(--mono);border-radius:999px;padding:5px 9px;margin-right:8px;border:1px solid var(--line2)}.ans.Yes{color:var(--leaf);border-color:rgba(147,208,140,.5)}.ans.No{color:var(--warm);border-color:rgba(243,201,143,.5)}.ans.NA{color:var(--alu)}.rec details{margin-top:8px}.rec summary{cursor:pointer;color:var(--alu);font-size:14px;min-height:32px}.rec dl{display:grid;grid-template-columns:max-content 1fr;gap:4px 14px;font-size:14.5px;margin:8px 0 0}.rec dt{color:var(--mute)}.rec dd{margin:0;color:#dfe5ec}.qcfix li{margin:6px 0}.qcfix a{color:var(--warm)}.note{border:1px solid var(--line2);border-radius:14px;padding:14px 18px;color:var(--alu)}@media (max-width:620px){.rec dl{grid-template-columns:1fr}.rec dt{margin-top:6px}}</style>'
    return shell("quality.html", "Quality control: the questions", f"All {c['questions']:,} questions the Mars to Table food system is held to, each with its current answer, evidence and blind review status.", body, extra_head=head)
