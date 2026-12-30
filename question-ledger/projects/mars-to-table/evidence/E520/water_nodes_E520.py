"""E-520 fix: the typed water numbers on sheets and pages tied to their tables (tools/room_numbers.json), then tested with planted digits.
Run from the repository root after the site text is corrected. AI safety gate not yet passed; human review required (DR-25)."""
import json, re, sys
sys.path.insert(0, "tools"); import check_room_numbers as K
P = "tools/room_numbers.json"; c = json.load(open(P, encoding="utf-8")); n0 = len(c["sentences"])
U = "E185.reserve_tank_m3 * 798.4"; M = "E185.C1.makeup"; TR = "E049.rules.R2.totals.transp_kg_d"; L = f"({M} - E185_in.food_water_total_kg_d)"
NEW = [
 dict(at=["D-300"], says=f"before any nutrient return {{{M} + 16.3|.0f}} to {{{M} + 66|.0f}}"),
 dict(at=["D-301"], says=f"{{{U} / {L}|.1f}} d with harvest paused; {{{U} / ({M} + 66)|.1f}} to {{{U} / ({M} + 16.3)|.0f}} d if not"),
 dict(at=["D-301"], says="would add {E185.C1.cond|,.0f} kg/d"),
 dict(at=["D-301"], says=f"{{{U} / {L}|.1f}} d at 98% recovery, {{{U} / (.1 * {TR})|.1f}} d at 90%"),
 dict(at=["D-801"], says="reserve tank {E185.reserve_tank_m3 * 800|.0f} to 595 L"),
 dict(at=["mars.html", "drawings.html"], says=f"{{{TR}|,.0f}} kg of water a day transpired by the crops"),
 dict(at=["mars.html", "claims.html"], says=f"about {{{TR}|,.0f}} kg of water a day (bigger crop plan, D-300; E-516)"),
 dict(at=["mars.html", "drawings.html"], says=f"{{E185.C1.cond|,.0f}} of {{{TR}|,.0f}} kg a day of crop water recovered on the bigger crop plan"),
 dict(at=["drawings.html"], says=f"about {{{M} + 16.3|.0f}} to {{{M} + 66|.0f}} kg a day of make-up for the crops"),
 dict(at=["drawings.html"], says=f"instead of the whole {{{TR}|,.0f}} kg loop (DR-71, E-487, E-488)"),
 dict(at=["drawings.html"], says=f"{{{U} / {L}|.1f}} days with harvest paused, or {{{U} / ({M} + 66)|.1f}} to {{{U} / ({M} + 16.3)|.0f}} days if harvest went on"),
 dict(at=["drawings.html"], says=f"about {{{U} / (.1 * {TR})|.1f}} days if recovery is only 90%"),
 dict(at=["claims.html", "safety.html"], says=f"reserve {{{U} / {L}|.1f}} d with harvest paused, {{{U} / (.1 * {TR})|.1f}} d at the bound"),
]
for x in NEW: assert not any(y["says"] == x["says"] for y in c["sentences"]), x
c["sentences"] += NEW; bad = K.check(cfg=c); print("wrong now:", bad)
if bad: sys.exit(1)
# planted digits: each number of each new sentence changed in each place; the check must notice
e = K.env(K.tables(K.os.path.join(K.ROOT, c["tables"]))); orig = K.text; planted = caught = 0
for x in NEW:
    s = K.norm(K.fill(x["says"], e))
    for place in x["at"]:
        for m in re.finditer(r"\d[\d,.]*\d|\d", s):
            d = m.group(0); wrong = s[:m.start()] + d[:-1] + str((int(d[-1]) + 1) % 10) + s[m.end():]; planted += 1
            K.text = lambda p, place=place, wrong=wrong: orig(p).replace(s, wrong) if p == place else orig(p)
            caught += any(place in b for b in K.check(cfg=dict(c, sentences=[x])))
K.text = orig; mv = 0
json.dump(c, open(P, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
r = dict(sentences_before=n0, sentences_now=len(c["sentences"]), planted=planted, caught=caught, wrong_now=len(bad)); json.dump(r, open("/home/claude/e520w/water_nodes_E520.json", "w"), indent=1); print(r)
