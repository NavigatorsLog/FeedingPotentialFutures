"""E-508 drawing check: are the floor openings (DR-204) and the corrected hold times on the sheets, and do the old times leave? Reads texts and holds from a build's manifests and the results files, never the drawing program. Usage: check_drawings_E508.py BUILD_DIR post_E507.json E508.json
AI safety gate not yet passed; human review required (DR-25)."""
import json, os, sys
D = sys.argv[1]; P = json.load(open(sys.argv[2]))["picked floor"]; E = json.load(open(sys.argv[3]))["options"]; G = ("G1", "G2", "G3", "G4")
def T(s):
    p = os.path.join(D, f"manifest_{s}.json"); return [t["text"].strip() for t in json.load(open(p, encoding="utf-8"))["texts"]] if os.path.exists(p) else []
txt = lambda s: " ".join(T(s)); has = lambda s, *w: all(x in txt(s) for x in w); no = lambda s, *w: bool(txt(s)) and all(x not in txt(s) for x in w); cells = lambda s, *w: all(x in T(s) for x in w); f0, f1 = (lambda v: f"{v:.0f}"), (lambda v: f"{v:.1f}"); r = {}
mo, ma = [P["moon"][g] for g in G], [P["mars"][g] for g in G]; R = lambda q, k: f"{min(v[k] for v in q):.0f} to {max(v[k] for v in q):.0f}"
r["openings and skirts on the floor sheet"] = has("D-803", "slot 0.15 wide along each wall (4.1 m2 in all)", "grating 0.6 x 6.7", "skirt", "half of every opening blocked") and cells("D-803", "grating", "slot")
r["the finish is asked for"] = has("D-803", "gives off 85% or more")
r["Moon table"] = all(cells("D-802", *[f0(v[k]) for v in mo]) for k in ("settled", "day14", "tenth_gone", "before_soil"))
r["Moon without its deck"] = cells("D-802", *[f0(E["A bags on the blanket, posts under the room"]["rooms"][g]["day14"]) for g in G], *[f0(E["A0 bags on the blanket"]["rooms"][g]["day14"]) for g in G]) and has("D-802", "so the deck stays")
r["Mars table"] = all(cells("D-802", *[f1(v[k]) for v in ma]) for k in ("before_soil", "settled", "middle")) and has("D-802", "needed 6.1", "needed 11.5")
r["vessel sheet quotes both worlds"] = has("D-400", R(mo, "settled") + " h under its soil", "Mars " + R(ma, "settled") + " h", R(mo, "before_soil") + " and " + R(ma, "before_soil") + " h")
r["old hold times gone"] = no("D-400", "106 to 111", "about 12 h") and no("D-802", "7.0 to 7.3", "12.1", "106.0")
r["the insulation choice is left to Christopher"] = has("D-802", "Christopher decides")
r["hold listed"] = has("D-803", "HOLD 187") and has("D-005", "Floor openings and finish")
print(json.dumps(r, indent=1)); print("ALL" if all(r.values()) else "NOT ALL"); print("failed on this set:", len([k for k in r if not r[k]]), "of", len(r))
