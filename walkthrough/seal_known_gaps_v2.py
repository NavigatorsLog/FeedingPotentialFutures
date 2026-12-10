"""WW-K v2: draw a sealed list from a pool chosen by a blind screener (PROTOCOL_v2 C2). Writes the list without printing it; prints only counts and hash."""
import json, random, hashlib, sys
phase, seed, n, poolfile = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
scr = json.load(open(poolfile))
pool = sorted({x["oi"] for x in scr if x.get("meets") is True})
random.seed(seed); pick = sorted(random.sample(pool, min(n, len(pool))), key=lambda s: int(s[3:]))
c = json.load(open("/home/claude/m2t_site2/site/assets/data/catalog.json")); txt = {r[0]: r[1] for r in c["OpenItems"]["rows"]}
out = {"phase": phase, "version": 2, "seed": seed, "pool_size": len(pool), "items": [{"id": f"WW-K-{i+1:03d}", "oi": o, "text": txt[o]} for i, o in enumerate(pick)]}
s = json.dumps(out, indent=1); open(f"{phase}/known_gaps_SEALED_v2.json", "w").write(s)
print("pool", len(pool), "drawn", len(pick), "sha256", hashlib.sha256(s.encode()).hexdigest())
