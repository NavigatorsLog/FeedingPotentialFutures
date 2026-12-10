"""WW-K: draw a sealed list of known open gaps a person in a phase would meet. Writes the list without printing it; prints only its hash."""
import json, re, random, hashlib, sys
phase, seed, n, pattern = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
c = json.load(open("/home/claude/m2t_site2/site/assets/data/catalog.json"))
pool = [r for r in c["OpenItems"]["rows"] if re.match(r"Open", r[3]) and re.search(pattern, r[1], re.I)]
random.seed(seed); pick = sorted(random.sample(pool, min(n, len(pool))), key=lambda r: r[0])
out = {"phase": phase, "seed": seed, "pattern": pattern, "pool_size": len(pool), "items": [{"id": f"WW-K-{i+1:03d}", "oi": r[0], "text": r[1]} for i, r in enumerate(pick)]}
s = json.dumps(out, indent=1); open(f"{phase}/known_gaps_SEALED.json", "w").write(s)
print("pool", len(pool), "drawn", len(pick), "sha256", hashlib.sha256(s.encode()).hexdigest())
