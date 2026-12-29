"""E-501 drawing check: is the soil plan (DR-202) worked into the sheets, and do the old figures leave? Reads texts and holds from a build's manifests, never the drawing program. Usage: check_drawings_E501.py BUILD_DIR"""
import json, os, sys
D = sys.argv[1]
def txt(s):
    p = os.path.join(D, f"manifest_{s}.json"); return " ".join(t["text"] for t in json.load(open(p, encoding="utf-8"))["texts"]) if os.path.exists(p) else ""
has = lambda s, *w: all(x in txt(s) for x in w); no = lambda s, *w: bool(txt(s)) and all(x not in txt(s) for x in w); r = {}
r["a sheet shows the soil on a room for both worlds"] = has("D-802", "Section A: growth room on the Moon", "Section B: growth room on Mars", "50 mm aerogel", "deck on posts")
r["deck sized on the sheet"] = has("D-802", "hoop box 40 x 40 x 2 mm", "waved sheet 0.8 mm", "55 mm outside", "8.1")
r["Moon hours by room, with and without the deck"] = has("D-802", "106.0", "111.1", "102.3", "94.2", "63.1")
r["beds 6 m wide"] = has("D-802", "bed 6.00 wide, shaped to the shell") and has("D-801", "Soil for beds 6 m wide", "102 m3")
r["both sides filled together, on two sheets"] = has("D-802", "both sides together", "0.5 m ahead") and has("D-801", "never one side more than 0.5 m ahead")
r["build days carry the extra soil"] = has("D-801", "283 at the middle guess")
r["vessel sheet quotes the holds with the soil on"] = has("D-400", "106 to 111 h under its soil", "94 to 99", "7.0 to 7.3 h") and no("D-400", "108 to 114 h")
r["Moon plan says there is a deck"] = has("D-401", "0.5 m of soil on a deck (D-802)")
r["whole-base mass with the deck"] = has("D-205", "230 to 260", "243 to 281") and no("D-205", "224 to 252")
r["what is open has a hold"] = has("D-802", "HOLD 185", "HOLD 178") and has("D-005", "Soil deck on the Moon")
print(json.dumps(r, indent=1)); print("ALL" if all(r.values()) else "NOT ALL"); print("failed on this set:", len([k for k in r if not r[k]]), "of", len(r))
