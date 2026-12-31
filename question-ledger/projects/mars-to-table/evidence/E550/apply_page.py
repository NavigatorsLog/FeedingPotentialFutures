"""E-550: puts coolers and pipes into the walkthrough's source, on top of E-549. python3 apply_page.py sp.json c1.json [nopipes]     AI safety gate not yet passed; human review required (DR-25)."""
import json, re, sys
S = "/home/claude/e502_walk/src/"; L = json.load(open("/home/claude/e550w/services_E549.json")); mm = lambda p: [[int(round(c * 1000)) for c in q] for q in p]; A, B = json.load(open(sys.argv[1])), json.load(open(sys.argv[2])); full = len(sys.argv) < 4
if full:
    for t in A["things"]:
        if t["id"].startswith("FC-SP") and t["shape"] == "box": continue
        em = t["loop"] == "E" if "loop" in t else None; part = "SV-EM" if em else "SV-CW"
        if t["shape"] == "round": L["sp"].append([t["id"], "pipe", part, "purple" if em else ("teal" if t["id"].rstrip("h").endswith("R") else "blue"), round((t["d"] / 2 + t["foam"]) * 1000, 1), mm(t["pts"])])
        else: L["sp"].append([t["id"], "stub", "HV-SP", "steel", [int(round(c * 1000)) for c in t["s"]], mm([t["c"]])]); c = t["c"]; z = c[2] - (.034 if c[2] > 0 else -.034); L["sp"].append([t["id"] + "l", "stub", "HV-SP", "yellow", [14, 90, 12], mm([[c[0], c[1] + .02, z]])])
    for k, p in B["drains"].items(): L["C1"].append([k, "pipe", "WW-C1", "orange", 25.4, mm(p)])
    for k, p in B["supply"].items(): L["C1"].append([k, "pipe", "SV-W", "steel", 6.35, mm(p)])
    L["C1"].append(["FNL-C1", "funnel", "WW-C1", "steel", 115, mm([[1.56, -.600, .965], [1.56, -.694, .965]])])
json.dump(L, open(S + "services.json", "w"), separators=(",", ":"))
s = open("/home/claude/e550w/spine_before.js").read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:60]); s = s.replace(a, b)
rep("[-1, 14.45, 17.15]", "[-1, 14.45, 16.50]"); rep("[1, 18.45, 22.9]", "[1, 18.45, 21.80], [1, 22.30, 22.9]")
co = [[t["c"][0], 1 if t["c"][2] > 0 else -1, 1 if t["loop"] == "E" else 0] for t in A["things"] if t["id"].startswith("FC-SP") and t["shape"] == "box"]
i = s.index("  for (const [x, z] of [[.78, 1]"); j = s.index("\n", i); old = s[i:j]
new = "  for (const [x, z, em] of " + json.dumps(co).replace(" ", "") + ") { " + old[old.index("b.box(.5"):].rstrip(";") + "; if (em) b.box(.62, .05, .006, \"purple\", \"FC-SP\", x, F + 2.13, z > 0 ? .867 : -.877); }   // E-550: eleven on the habitat's cooling water, five on the emergency loop (purple stripe). The one at the far end moved to 21.5, over the mains"
s = s[:i] + new + s[j:]; open(S + "spine.js", "w").write(s)
v = open("/home/claude/e550w/services_js_before.js").read(); a = '    else if (kind === "FCU-C1")'; assert v.count(a) == 1
v = v.replace(a, '    else if (kind === "funnel") { const r = r0 / 1000, [q, e] = P, h = q[1] - e[1]; f.geo(new T.CylinderGeometry(r, r * .45, h, s2 * 2, 1, true), mat, part, q[0], (q[1] + e[1]) / 2, q[2]); }   // E-550: open at the top, 25 mm below the ends of the drains\n' + a); open(S + "services.js", "w").write(v)
