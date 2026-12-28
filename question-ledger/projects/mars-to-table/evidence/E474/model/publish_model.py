"""Turn the process-potential mockup into the public page. Usage: python3 publish_model.py <out.html>. AI safety gate not yet passed; human review required (DR-25)."""
import json, sys
s = open("seed_cassette.html").read(); r1 = json.load(open("../results_E474.json")); r2 = json.load(open("../results_E474_v1.json"))
def rep(a, b):
    global s; assert a in s, a; s = s.replace(a, b)
rep("built on screen from what you already have.", "drawn on screen at real size. Nothing has been built yet.")
rep('list("From your pile"', 'list("Goes in"'); rep('list("Still to find or buy"', 'list("Parts"')
rep("a guess from the photo", "a guess"); rep("Not in your pile. Still to find or buy: ", "Part: ")
rep("3D mockups of a few ideas for one thing, built from parts the maker already has.", "An automatic seed cassette for a Moon or Mars crop system: a 3D model at real size.")
pc = lambda r, k: (lambda v: "over 99 in 100" if v > .99 else "under 1 in 100" if v < .01 else f"{100 * v:.0f} in 100")(r["jobs"][k][0]); q = lambda r, k: r["ranges_2.5_50_97.5"][k]
rows = [("Hold 4 C for the chill", pc(r1, "J1_chill"), pc(r2, "J1_chill"), "bigger outside fins, better inside fins"),
        ("Dry the seed", pc(r1, "J3_dry_sealed"), pc(r2, "J4_dry_vented"), f"two thin vent tubes. A sealed box holds {q(r1, 'sealed_air_holds_g')[1]:.2f} g of water; {q(r1, 'water_to_remove_g')[0]:.0f} to {q(r1, 'water_to_remove_g')[2]:.0f} g must leave"),
        ("Stay under 45 C if the heater sticks on", pc(r1, "J5_stuck_50W"), pc(r2, "J5_stuck_10W"), "a 10 watt pad in place of 50"),
        ("Enough height for 8-day shoots", pc(r1, "J7_headroom"), pc(r2, "J7_headroom"), "still open: nobody has measured the shoots")]
t = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in rows)
css = "<style>.fpf{max-width:1130px;margin:0 auto;padding:14px 36px;font-size:15px;line-height:1.5}.fpf table{border-collapse:collapse;width:100%}.fpf td,.fpf th{border-bottom:1px solid #ccd2d4;padding:8px 10px 8px 0;text-align:left;vertical-align:top}.fpf .sc{overflow-x:auto}@media(max-width:700px){.fpf{padding:12px 16px}.fpf table{min-width:560px}}</style>"
top = f'{css}<div class="fpf"><a href="../drawings.html">Back to the drawings and 3D models</a></div>'
end = f"""<section class="fpf"><h2>What the sums changed</h2><p>The first parts list was priced before anyone worked out whether those parts make a working box. This model did that. The numbers say how often each job works when every uncertain part is varied across its likely range.</p><div class="sc"><table><tr><th>Job</th><th>First parts list</th><th>This version</th><th>What changed</th></tr>{t}</table></div><p><b>Drawing it also caught a mistake:</b> the tray, fan and fins did not fit in the first box, so it grew from 140 to 160 mm.</p><p><b>What this does not show:</b> how fast wheat heads really dry, whether the seed sprouts, or anything in low gravity. Most ranges are Claude's estimates [CL]. The bench test (TP-37) is still needed, and no money is approved for it.</p><p><b>Try this at home:</b> grow ten wheat seeds on wet paper in a tall glass for eight days and measure the shoots. That one number settles how tall the clear top must be.</p><p>Experiment E-474. AI safety gate not yet passed; human review required (DR-25). Made with the process-potential method.</p></section>"""
i = s.index("<body"); i = s.index(">", i) + 1; s = s[:i] + top + s[i:]; j = s.rindex("</body>"); s = s[:j] + end + s[j:]
open(sys.argv[1], "w").write(s); print(len(s))
