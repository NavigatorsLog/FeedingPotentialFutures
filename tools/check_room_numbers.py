"""E-517: every typed copy of a room number, on the sheets and the site, against the room tables it comes from.
Usage: python3 tools/check_room_numbers.py            check (run in every release)
       python3 tools/check_room_numbers.py --moves DIR   which sentences change if the tables in DIR replace the current ones
tools/room_numbers.json holds each sentence with its numbers written as {TABLE.path expression|format}. AI safety gate not yet passed; human review required (DR-25)."""
import glob, hashlib, html, json, os, re, sys
ROOT = os.environ.get("M2T_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__))); EV = os.path.join(ROOT, "question-ledger/projects/mars-to-table/evidence"); CFG = os.environ.get("M2T_NODES") or os.path.join(ROOT, "tools/room_numbers.json")
class N(dict):
    def __getattr__(s, k):
        try: v = s[k]
        except KeyError: raise AttributeError(k)
        return N(v) if isinstance(v, dict) else v
def tables(d): return {os.path.basename(p)[:-5]: json.load(open(p)) for p in glob.glob(os.path.join(d, "*.json"))}
def env(T):
    e = {k: N(v) if isinstance(v, dict) else v for k, v in T.items()}; G = ("G1", "G2", "G3", "G4")
    e.update(min=min, max=max, lo=lambda f: min(f(g) for g in G), hi=lambda f: max(f(g) for g in G), __builtins__={}); return e
def fill(t, e): return re.sub(r"\{([^{}|]+)\|([^{}]+)\}", lambda m: format(eval(m.group(1), e), m.group(2)), t)
def norm(x): return re.sub(r"\s+", " ", x).strip()
def text(place):
    if re.fullmatch(r"D-\d{3}", place):
        d = json.load(open(os.path.join(EV, "drawings", place + ".json"), encoding="utf-8")); return norm(" ".join(t["text"] if isinstance(t, dict) else str(t) for t in d["texts"]))
    t = open(os.path.join(ROOT, "site", place), encoding="utf-8").read(); t = re.sub(r"<(script|style).*?</\1>|<s>.*?</s>|<span class=\"sup\">.*?</span>", " ", t, flags=re.S); return norm(html.unescape(re.sub(r"<[^>]+>", " ", t)))
def digest(d): return hashlib.sha256(b"".join(open(p, "rb").read() for p in sorted(glob.glob(os.path.join(d, "*.json"))))).hexdigest()
def check(tdir=None, cfg=None):
    cfg = cfg or json.load(open(CFG, encoding="utf-8")); d = tdir or os.path.join(ROOT, cfg["tables"]); e = env(tables(d)); bad = []; T = {}
    if digest(d) != cfg["sheets_drawn_from"]: bad.append("the room tables have changed since the sheets were drawn: redraw them, then update sheets_drawn_from")
    for n in cfg["sentences"]:
        for p in n["at"]:
            w = norm(fill(n["says"], e)); T.setdefault(p, text(p)); w in T[p] or bad.append(f"{p} should say '{w}'")
    return bad
def moves(tdir):
    cfg = json.load(open(CFG, encoding="utf-8")); a, b = env(tables(os.path.join(ROOT, cfg["tables"]))), env(tables(tdir)); return [(p, fill(n["says"], a), fill(n["says"], b)) for n in cfg["sentences"] for p in n["at"] if fill(n["says"], a) != fill(n["says"], b)]
if __name__ == "__main__":
    if "--moves" in sys.argv: r = moves(sys.argv[sys.argv.index("--moves") + 1]); [print(f"{p}: {x}  ->  {y}") for p, x, y in r]; print(len(r), "sentences move"); sys.exit(0)
    b = check(); print(json.dumps(dict(sentences=len(json.load(open(CFG))["sentences"]), wrong=b), indent=1)); sys.exit(1 if b else 0)
