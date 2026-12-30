"""Release kit (rebuilt 2026-12-28 after the workspace reset; replaces the lost local site builder for routine releases).

The full site builder (fpf.py and its local data folder) was lost with the workspace, so a routine release now edits the
data files in site/assets/data directly and runs this kit, which updates every place a release touches:
  release.json (release name, build time, catalog hash, latest experiment, counting rules, document list),
  baseline.json counts, the counts on answers.html, index.html and glossary.html, the build line on audit.html,
  and the file sizes on sitemap.html.
Then it checks (the gate): every page and release.json agree on the release name; the counts match the data
(tools/check_counts.py lists nothing beyond tools/count_dispositions.json, where each entry gives its reason); every listed document's hash matches; the glossary
check passes. A new ID prefix still needs a glossary row added by hand (glossary.html), because glossary_page.py was
part of the lost builder.

Usage: python3 tools/release_kit.py [--check]   (--check changes nothing and only runs the gate)
AI safety gate not yet passed; human review required (DR-25).
"""
import glob, json, os, re, sys, hashlib, datetime, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = os.path.join(ROOT, "site")
sys.path.insert(0, os.path.join(ROOT, "tools"))
import counting_rules as CR
import check_claims as CL

J = lambda p: json.load(open(os.path.join(S, p), encoding="utf-8"))
def W(p, d): open(os.path.join(S, p), "w", encoding="utf-8").write(d)
def R(p): return open(os.path.join(S, p), encoding="utf-8").read()
def sha(p): return hashlib.sha256(open(os.path.join(S, p), "rb").read()).hexdigest()

EX_NAMES = {"robots.txt", "sitemap.xml", "_headers", "_redirects", "release.json"}
EX_EXT = {".css", ".js", ".woff", ".woff2", ".ttf", ".otf", ".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".ico"}

DR = os.path.join(ROOT, "question-ledger/projects/mars-to-table/evidence/drawings")

def holds():
    """count the hold register from the current sheet records D-003 and D-005 (E-476: Rev FS added two and nothing counted them)"""
    tot, res = set(), set()
    for f in ("D-003.json", "D-005.json"):
        t = [x["text"] for x in json.load(open(os.path.join(DR, f), encoding="utf-8"))["texts"]]
        for i, x in enumerate(t[:-1]):
            m = re.fullmatch(r"HOLD (\d+)", x.strip())
            if m:
                tot.add(int(m.group(1)))
                if t[i + 1].startswith("RESOLVED"): res.add(int(m.group(1)))
    return {"numbered": len(tot), "first": min(tot), "last": max(tot), "resolved": len(res), "open": len(tot) - len(res)}

def documents():
    out = []
    for root, _, fs in os.walk(S):
        for f in fs:
            p = os.path.relpath(os.path.join(root, f), S).replace(os.sep, "/")
            if f in EX_NAMES or os.path.splitext(f)[1].lower() in EX_EXT or p.startswith("assets/fonts/"): continue
            out.append(p)
    return [dict(path=p, bytes=os.path.getsize(os.path.join(S, p)), sha256=sha(p)) for p in sorted(out)]

def build():
    rel = J("release.json"); cat = J("assets/data/catalog.json"); dec = J("assets/data/decisions.json")
    exps = [r[0] for r in cat["Experiments"]["rows"]]; latest = exps[-1]; n = int(latest.split("-")[1])
    assert [int(e.split("-")[1]) for e in exps] == list(range(1, n + 1)), "experiment numbers skipped or reused"
    old = rel["release"]; day = datetime.date.today().isoformat()
    new = f"{day}-Rev{rel['drawing_revision']}-{latest}"
    if old.endswith("-" + latest): new = old            # adding only decisions keeps the same release name
    rel["holds"] = holds()
    counts = {c["count"]: c["value"] for c in CR.compute(S, rel)}
    # pages
    a = R("answers.html")
    a = re.sub(r"search the full record: \d+ experiments, \d+ claims, \d+ decisions, \d+ open items and \d+ sources",
               f"search the full record: {counts['experiments']} experiments, {counts['claims']} claims, "
               f"{counts['decisions (decision records)']} decisions, {counts['open items']} open items and {counts['sources']} sources", a)
    W("answers.html", a)
    i = R("index.html")
    i = re.sub(r'<div class="stat">\d+<small>numbered experiments', f'<div class="stat">{n}<small>numbered experiments', i)
    i = re.sub(r"E-001 to E-\d+, no number skipped", f"E-001 to {latest}, no number skipped", i)
    W("index.html", i)
    g = R("glossary.html")
    for name, v in counts.items():
        if v is None: continue
        g = re.sub(r"(<tr><td>" + re.escape(name) + r"</td><td>)\d+(</td>)", lambda m: f"{m.group(1)}{v}{m.group(2)}", g)
    W("glossary.html", g)
    au = R("audit.html"); W("audit.html", re.sub(r"Built from release [0-9A-Za-z-]+\.", f"Built from release {new}.", au))
    # quality.html: stat tiles and release line from the ledger export (questions.json), as qc_page.py did
    qd = J("assets/data/questions.json"); qc = qd["counts"]; dk = qd["decoys"]
    stat = {"questions": f"{qc['questions']:,}", "no": f"{qc['no']:,}", "yes": f"{qc['yes']:,}", "na": f"{qc['na']:,}",
            "reviewed": f"{qc['reviewed']:,}", "decoys": f"{dk['caught']:,} of {dk['planted']:,}"}
    qh = R("quality.html")
    for k, val in stat.items():
        qh = re.sub(r'(<div class="stat" data-k="' + k + r'">)[^<]*(</div>)', lambda m: m.group(1) + val + m.group(2), qh)
    qh = re.sub(r"Release [0-9A-Za-z-]+, ledger check: [A-Z]+\.", f"Release {qd['release']}, ledger check: {qd['check']}.", qh)
    W("quality.html", qh)
    # E-516 (outside review R-12): the revision and sheet count come from the installed package; claims are compared at every release
    ns = len(glob.glob(os.path.join(ROOT, "question-ledger/projects/mars-to-table/evidence/drawings/D-*.json"))); rv = rel["drawing_revision"]
    b = J("assets/data/baseline.json"); b.update(revision=rv, sheets=ns, experiments=n, decisions=len(dec), open_items=len(cat["OpenItems"]["rows"]))
    W("index.html", re.sub(r'<div class="stat">\d+<small>engineering drawing sheets', f'<div class="stat">{ns}<small>engineering drawing sheets', R("index.html")))
    W("drawings.html", re.sub(r'<p class="lede">\d+ engineering sheets', f'<p class="lede">{ns} engineering sheets', R("drawings.html")))
    if not CL.claims():
        for q in glob.glob(os.path.join(S, "*.html")):   # each main page's footer names the release (CQ-01, E-518)
            u = open(q, encoding="utf-8").read(); u2 = re.sub(r"(Drawings Rev [A-Z]+ \(\d+ sheets\), \d{4}-\d\d-\d\d\.)(?: Release \S+?\.)?(?= )", rf"\1 Release {new}.", u)
            if u2 != u: open(q, "w", encoding="utf-8").write(u2)
        W("claims.html", re.sub(r"Compared with Rev [A-Z]+", f"Compared with Rev {rv}", R("claims.html")))
        for m in ("module1", "module2"): W(f"walkthrough/data/{m}.json", re.sub(r"The current set is Rev [A-Z]+", f"The current set is Rev {rv}", R(f"walkthrough/data/{m}.json")))
    gp = R("glossary.html"); ex = new.split("-")[-1]   # the glossary's row for the current revision letters, once done by hand (E-518)
    if f"drawing revision {rv} (current" not in gp:
        gp = re.sub(r"(drawing revision [A-Z]+ \()current", r"\1superseded", gp); q = [m.end() for m in re.finditer(r'<tr data-tok="[A-Z]+" data-kind="prefix"><td><b>[A-Z]+-</b></td><td>drawing revision .*?</tr>', gp)][-1]
        W("glossary.html", gp[:q] + f'<tr data-tok="{rv}" data-kind="prefix"><td><b>{rv}-</b></td><td>drawing revision {rv} (current, E-{ex}) <span class="mute">(drawings.html)</span></td></tr>' + gp[q:])
    if new != old: b["updated"] = day
    W("assets/data/baseline.json", json.dumps(b, indent=1, ensure_ascii=False))
    sm = R("sitemap.html")
    def kb(m):
        p = m.group(1); f = os.path.join(S, p)
        return m.group(0) if not os.path.exists(f) else re.sub(r"\(\d+ KB\)", f"({max(1, round(os.path.getsize(f) / 1000))} KB)", m.group(0))
    W("sitemap.html", re.sub(r'<a href="([^"]+)">[^<]*</a> <span class="mute">\(\d+ KB\)', kb, sm))
    # release.json last, after every page is final
    rel.update(release=new, latest_experiment=latest, experiment_records=n, catalog_sha256=sha("assets/data/catalog.json"),
               experiment_counting_rule=f"one per catalog row, E-001 to {latest}; numbers skipped: none; corrected and withdrawn results stay in the count")
    if new != old: rel["built_utc"] = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    rel["documents"] = documents()
    rel["counting_rules"] = CR.compute(S, rel)
    W("release.json", json.dumps(rel, indent=1, ensure_ascii=False))
    return old, new

def gate():
    fails = []
    rel = J("release.json"); name = rel["release"]
    for p in ("audit.html", "ledger.html", "quality.html"):
        if name not in R(p): fails.append(f"{p} does not show release {name}")
    if rel["catalog_sha256"] != sha("assets/data/catalog.json"): fails.append("catalog hash differs from release.json")
    pk = [f for f in glob.glob(os.path.join(S, "files", "Mars_to_Table_Drawing_Package_*.pdf"))]   # E-519: release.json once kept the hash of a package that had been rebuilt
    if len(pk) != 1 or rel.get("package_sha256") != hashlib.sha256(open(pk[0], "rb").read()).hexdigest(): fails.append("package_sha256 in release.json is not the hash of the drawing package served")
    for d in rel["documents"]:
        if not os.path.exists(os.path.join(S, d["path"])) or sha(d["path"]) != d["sha256"]: fails.append(f"document changed or missing: {d['path']}")
    if {d["path"] for d in rel["documents"]} != {d["path"] for d in documents()}: fails.append("document list differs from the files served")
    cc = json.loads(subprocess.run([sys.executable, os.path.join(ROOT, "tools/check_counts.py"), S, "--json", "/tmp/_cc.json"], capture_output=True, text=True).stdout)
    base = json.load(open(os.path.join(ROOT, "tools/count_dispositions.json"), encoding="utf-8"))["allowed"]   # one list, each entry with its reason (E-516; was release_kit_count_baseline.json, which gave none)
    items = json.load(open("/tmp/_cc.json"))["items"]
    new_items = [x for x in items if f"{x['page']}|{x['n']}|{x['noun']}" not in base]
    if new_items: fails.append(f"stated counts that differ from the data: {[(x['page'], x['n'], x['noun']) for x in new_items][:8]}")
    rn = subprocess.run([sys.executable, os.path.join(ROOT, "tools/check_room_numbers.py")], capture_output=True, text=True); rn = json.loads(rn.stdout) if rn.stdout.strip() else dict(wrong=["the check did not run: " + rn.stderr[-200:]])   # typed room numbers against their tables (E-517)
    if rn["wrong"]: fails.append(f"room numbers: {rn['wrong'][:6]}")
    dv = subprocess.run([sys.executable, os.path.join(ROOT, "question-ledger/tools/check_drawing_rev.py"), ROOT], capture_output=True, text=True).stdout   # every sheet record at the package's revision (E-360; part of this gate since E-516)
    dv = json.loads(dv) if dv.strip() else {}
    if dv.get("verdict") != "PASS" or dv.get("package_rev") != rel["drawing_revision"]: fails.append(f"sheet records, package file and release.json do not name one revision: package {dv.get('package_rev')}, release.json {rel['drawing_revision']}, {dv.get('stale_evidence_copies')} sheets differ")
    h = holds(); dr = re.sub(r"<s>.*?</s>", " ", R("drawings.html"), flags=re.S)
    if rel["holds"] != h: fails.append(f"release.json holds {rel['holds']} differ from the sheets {h}")
    for pat, k in ((r"(\d+) holds are numbered", "numbered"), (r"(\d+) are still open \(Rev", "open"), (r"of which (\d+) are marked resolved", "resolved")):
        for x in re.findall(pat, dr):
            if int(x) != h[k]: fails.append(f"drawings.html says {x} holds {k}, the sheets have {h[k]}")
    # 2026-12-28 (blind reviews P359, P361): the sheets, the page footers and the release name must carry one date
    day = name[:10]; dd = {json.load(open(f, encoding="utf-8"))["title_block"].get("date") for f in glob.glob(os.path.join(ROOT, "question-ledger/projects/mars-to-table/evidence/drawings/D-*.json"))}
    if len(dd) != 1: fails.append(f"sheets carry more than one date: {sorted(map(str, dd))}")
    else:
        d0 = dd.pop(); ns0 = len(glob.glob(os.path.join(ROOT, "question-ledger/projects/mars-to-table/evidence/drawings/D-*.json")))
        if d0 > day: fails.append(f"sheets are dated {d0}, after the release {day}")
        for p in glob.glob(os.path.join(S, "*.html")):
            for r0, n0, x in re.findall(r"Drawings Rev ([A-Z]+) \((\d+) sheets\), (\d{4}-\d\d-\d\d)", open(p, encoding="utf-8").read()):
                if f"Release {name}." not in open(p, encoding="utf-8").read(): fails.append(f"{os.path.basename(p)} footer does not name release {name}")
                if x != d0: fails.append(f"{os.path.basename(p)} footer says {x}, the sheets say {d0}")
                # blind review P398 (2026-12-29): an old revision or sheet count in a footer used to pass unseen
                if r0 != rel["drawing_revision"] or int(n0) != ns0: fails.append(f"{os.path.basename(p)} footer says Rev {r0}, {n0} sheets; the package is Rev {rel['drawing_revision']}, {ns0}")
    for k, v in CL.claims().items(): fails.append(f"claim {k} no longer matches the drawings: {v}")
    blank = [r[0] for r in J("assets/data/catalog.json")["Experiments"]["rows"] if not str(r[6] or "").strip()]   # blind review P409: three experiments named no limits
    if blank: fails.append(f"experiments with no limits stated: {blank}")
    fails += CL.counts(rel["drawing_revision"], len(glob.glob(os.path.join(ROOT, "question-ledger/projects/mars-to-table/evidence/drawings/D-*.json"))))
    gl = json.loads(subprocess.run([sys.executable, os.path.join(ROOT, "tools/check_gloss.py"), S], capture_output=True, text=True).stdout)
    if gl["verdict"] != "PASS": fails.append(f"glossary: {gl['missing_prefixes']} {gl['missing_tokens']}")
    return name, fails

if __name__ == "__main__":
    if "--check" not in sys.argv:
        old, new = build(); print(f"release {old} -> {new}")
    name, fails = gate()
    print(json.dumps(dict(release=name, verdict="PASS" if not fails else "FAIL", failures=fails), indent=1))
    sys.exit(1 if fails else 0)
