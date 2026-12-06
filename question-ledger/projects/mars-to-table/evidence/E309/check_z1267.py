"""E-309 mechanical checks for Z1, Z2, Z6, Z7 as worded in prereg_E309.md (written after the prereg, before these checks were run)."""
import json, re, os, sys, subprocess
repo, release = sys.argv[1], sys.argv[2]; res = {}
Z = json.load(open(os.path.join(repo, ".zenodo.json")))
ri = " ".join(x["identifier"] for x in Z.get("related_identifiers", []))
EM = re.compile(r"[\w.+-]+@[\w-]+\.[A-Za-z]{2,}")
res["Z1 Zenodo metadata"] = all(Z.get(k) for k in ("title", "upload_type", "description")) and all(c.get("name") and c.get("orcid") for c in Z["creators"]) and Z.get("license") == "cc-by-4.0" and len(Z.get("keywords", [])) >= 5 and "github.com/NavigatorsLog/FeedingPotentialFutures" in ri and "feeding-potential-futures.netlify.app" in ri and Z.get("version") == release and not EM.search(json.dumps(Z))
r = subprocess.run(["cffconvert", "--validate", "-i", os.path.join(repo, "CITATION.cff")], capture_output=True, text=True)
res["Z2 CITATION.cff valid"] = "valid" in (r.stdout + r.stderr) and r.returncode == 0
files = [".zenodo.json", "CITATION.cff", "docs/archive/README_ARCHIVE.md", "docs/archive/REPRODUCIBILITY_INVENTORY.md"]
tracked = subprocess.run(["git", "-C", repo, "ls-files"], capture_output=True, text=True).stdout.split("\n")
keys = [f for f in tracked if re.search(r"packet_keys", f)]
pk = subprocess.run(["git", "-C", repo, "grep", "-l", "BEGIN [A-Z ]*PRIVATE KEY"], capture_output=True, text=True).stdout.split()
res["Z6 no email in archive files (%s), no unreleased key files (%d), no private-key blocks (%s)" % ([f for f in files if EM.search(open(os.path.join(repo, f)).read())], len(keys), pk[:3])] = not any(EM.search(open(os.path.join(repo, f)).read()) for f in files) and not keys and not pk
g = open(os.path.join(repo, "docs/archive/README_ARCHIVE.md")).read()
secs = ["What this is", "Status and limits", "How the record is organised", "Identifiers", "Integrity methods", "How to verify", "How to reproduce", "What is not in the archive", "Licence and citation", "Versions", "AI involvement", "Contact"]
miss = [s for s in secs if not re.search(r"^## \d+\. " + re.escape(s), g, re.M | re.I)]
res["Z7 archive guide sections (missing: %s) and gate line" % miss] = not miss and "AI safety gate not yet passed; human review required" in g
for k, v in res.items(): print(("PASS " if v else "FAIL ") + k)
