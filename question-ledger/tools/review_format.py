"""Review packet format adopted by E-249 (2026-12-03). Used by nightly.py cut.
For each item: the text of every cited record (trimmed), the named fix's text, the three open items whose text best
matches the answer, and the polarity in words. Planted answers (decoys) change exactly one thing in a real answer to a
question not otherwise in the packet: K1 a neighbouring open item as the fix, K2 a raised maturity plus a claimed test,
K3 one number with a unit changed by a quarter. Ported from evidence/E249/e249_packets.py without changing the logic."""
import json, os, re, glob, csv, io, html, math, collections

class Format:
    def __init__(self, cl, P, R=".."):
        self.cl = cl; self.P = P; self.R = R
        cat = json.load(open(os.path.join(R, "site/assets/data/catalog.json")))
        self.ROWS = {r[0]: (t, r) for t, v in cat.items() for r in v["rows"] if r and isinstance(r[0], str)}
        self.OI = {k: " ".join(map(str, r)) for k, (t, r) in self.ROWS.items() if t == "OpenItems"}
        self.DEC = {d["id"]: d for d in json.load(open(os.path.join(R, "site/assets/data/decisions.json")))}
        tp = html.unescape(re.sub(r"<[^>]+>", " ", open(os.path.join(R, "site/reports/TP-V7.html"), encoding="utf-8").read()))
        self.TP = re.sub(r"\s+", " ", tp)
        self.HAZ = collections.defaultdict(list)
        for hf in sorted(glob.glob(os.path.join(R, "site/files/hazard_register_*.csv"))) + sorted(glob.glob(f"{P}/evidence/*.csv")):
            for row in csv.reader(io.StringIO(open(hf, encoding="utf-8").read())):
                if row and re.fullmatch(r"G\d{3}", row[0].strip()): self.HAZ[row[0].strip()].append(os.path.basename(hf) + ": " + " | ".join(c for c in row if c))
        self.SHEETS = {os.path.basename(f)[:-5]: json.load(open(f)) for f in glob.glob(f"{P}/evidence/drawings/D-*.json")}
        self.CLAIMS = collections.defaultdict(list)
        for c in json.load(open(os.path.join(R, "site/assets/data/claims_dashboard.json")))["claims"]:
            for part in (c if isinstance(c, list) else [c]):
                if isinstance(part, dict) and part.get("id"): self.CLAIMS[part["id"]].append(part)
        self.NEG = set(json.load(open("ledger/polarity.json"))["negative"]) if os.path.exists("ledger/polarity.json") else set()
        STOP = set("the a an of to and or in on for is are be by with as at from that this it its not no yes each every any which who what how when where".split())
        self.toks = lambda s: [w for w in re.findall(r"[a-z0-9]+", s.lower()) if w not in STOP and len(w) > 2]
        self.DF = collections.Counter(w for t in self.OI.values() for w in set(self.toks(t))); self.N = len(self.OI)
        self.OIV = {k: self.vec(t) for k, t in self.OI.items()}

    def vec(self, s):
        c = collections.Counter(self.toks(s)); return {w: n * math.log((self.N + 1) / (self.DF.get(w, 0) + 1)) for w, n in c.items()}
    @staticmethod
    def cos(a, b):
        num = sum(a[w] * b.get(w, 0) for w in a); den = math.sqrt(sum(v * v for v in a.values())) * math.sqrt(sum(v * v for v in b.values()))
        return num / den if den else 0
    def nearest(self, text, exclude, k=3):
        v = self.vec(text)
        return sorted((x for x in self.OIV if x not in exclude and self.cl.oi_open(x)), key=lambda x: -self.cos(v, self.OIV[x]))[:k]

    def record_text(self, ref, n=700):
        R = self.R
        if ref in self.ROWS: t, r = self.ROWS[ref]; s = f"{t} row: " + " | ".join(str(x) for x in r)
        elif ref in self.DEC: s = "Decision: " + self.DEC[ref]["text"]
        elif re.fullmatch(r"TP-\d\d", ref):
            i = self.TP.find(ref); s = "Test procedure (TP-V7): " + (self.TP[i:i + n] if i >= 0 else "not found in TP-V7")
        elif ref in self.HAZ: s = " / ".join(self.HAZ[ref])
        elif ref in self.SHEETS:
            d = self.SHEETS[ref]; s = f"Sheet {ref} {d.get('title','')}: " + " / ".join(t["text"] for t in d["texts"] if t.get("role") not in ("titleblock", "ref", "tag", "lineid", "index"))[:n]
        elif re.fullmatch(r"HOLD \d+", ref):
            lines = [f"{k}: {t['text']}" for k, d in self.SHEETS.items() for t in d["texts"] if re.search(re.escape(ref) + r"(?!\d)", t["text"])]
            owners = [f"{k} owner {d['holds'][ref]}" for k, d in self.SHEETS.items() if ref in d["holds"]]
            s = "Hold: " + "; ".join(owners + lines)
        elif ref in self.CLAIMS: s = "Public claim: " + json.dumps(self.CLAIMS[ref], ensure_ascii=False)
        elif isinstance(ref, str) and os.path.isfile(os.path.join(R, ref)):
            try: s = f"File {ref} (first lines): " + open(os.path.join(R, ref), encoding="utf-8", errors="replace").read(n)
            except Exception: s = f"File {ref}"
        else: s = "(no record text found; check the repository)"
        s = re.sub(r"~~(.*?)~~", r"[struck: \1]", re.sub(r"\s+", " ", s))
        return s if len(s) <= n else s[:n] + " [...]"

    def enrich(self, it, a, qtext):
        it["evidence_text"] = {ref: self.record_text(ref) for ref in a.get("evidence", [])}
        fx = str(a.get("fix") or "")
        it["named_fix_text"] = self.record_text(fx, 500) if fx.startswith("OI-") else (fx or "none")
        it["closest_open_items"] = {k: self.OI[k][:300] for k in self.nearest(qtext + " " + a.get("basis", ""), {fx}, 3)}
        it["polarity"] = ("On this question Yes means a problem exists or is not ruled out; No means it is ruled out." if a["qid"] in self.NEG
                          else "On this question Yes means the thing asked for is shown; No means it is not shown or not met.")
        return it

    def decoy(self, a, kind, rng, qtext):
        """Return (decoy answer, description) or None. Exactly one change."""
        if kind == "K1" and a["answer"] == "No" and str(a.get("fix") or "").startswith("OI-"):
            # Fix after P120 (2026-12-03, post hoc): the single closest open item can be a fair fix (P120's plant, OI-269 -> OI-284,
            # was defensible and both reviewers rightly agreed). Take a related but not-fitting item: ranks 6 to 20 by similarity.
            ranked = self.nearest(qtext + " " + self.OI.get(a["fix"], ""), {a["fix"]}, 20)[5:]
            if ranked: nb = rng.choice(ranked); return dict(a, fix=nb), f"fix {a['fix']} -> {nb} (rank band 6-20)"
        if kind == "K2" and a["answer"] == "Yes" and a.get("maturity") in ("E0", "E1", "E2", "E3"):
            m = "E" + str(int(a["maturity"][1]) + 2)
            return dict(a, maturity=m, basis=a["basis"].rstrip() + " This was shown in a recorded test."), f"maturity {a['maturity']} -> {m}; test sentence added"
        if kind == "K3":
            ms = list(re.finditer(r"(?<![\w.-])(\d+(?:\.\d+)?)\s?(kg|kW|kPa|%|m|mm|L|h|d|t|degC|W|days|mSv)\b", a.get("basis", "")))
            if ms:
                m = rng.choice(ms); tok = m.group(1); dec = len(tok.split(".")[1]) if "." in tok else 0
                new = f"{float(tok) * 1.25:.{dec}f}"
                if new != tok: return dict(a, basis=a["basis"][:m.start(1)] + new + a["basis"][m.end(1):]), f"value {tok} -> {new}"
        return None
