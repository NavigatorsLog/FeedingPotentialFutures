"""Weekly logs and areas for sheet D-416: F* on both sites, and S with six units on Mars. Same rules; two example calendars from E-530 with 12 h of outside work a person a week. AI safety gate not yet passed; human review required (DR-25)."""
import sys, json
exec(open("/home/claude/e535w/run_E535.py").read().split('\nif __name__ == "__main__":')[0].replace('HERE = os.path.dirname(os.path.abspath(__file__))', 'HERE = "/home/claude/e535w"'))
J = json.load(open('/home/claude/e530w/inputs_E530.json'))["schedules"]; mk = lambda c: [dict(ps=a, pe=b, pn=n, rs=a, re=b, rn=n, ke=b) for a, b, n in J[c]]; W = dict(S.world(None, "W1", 0), eva=12.); O = dict(logs={}, area={})
for c in ("Mars A: 4, then 8, then 15", "Moon C: a landing every 43 d, up to 15"):
    r = S.run("forecast", mk(c), W, FS); O["logs"][c + " | F*"] = [list(x[:5]) for x in r["wk"]]; O.setdefault("food", {})[c + " | F*"] = r["food_share"]
    if c[:4] == "Mars": r = S.run("thumb", mk(c), W, dict(SS, intake=6 * UNIT * .85)); O["logs"][c + " | S"] = [list(x[:5]) for x in r["wk"]]; O["food"][c + " | S"] = r["food_share"]
def ar(a):
    (i, site, l, w_) = a; c, st = rough("C", i, max(max(x["pe"], x["re"]) for x in l)); o = [("F*", x[1], x[4], site) for x in S.run("forecast", l, w_, FS)["wk"] if x[1]]
    if site == "Mars": o += [("S", x[1], x[4], site) for x in S.run("thumb", l, w_, dict(SS, intake=6 * UNIT * c, istops=st))["wk"] if x[1]]
    return o
with Pool(2) as p: Z = [y for o in p.imap(ar, fresh("C")[:150] + fresh("D")[:150], chunksize=4) for y in o]
for site in ("Mars", "Moon"):
    for n in (4, 6, 8, 12, 15):
        for k in ("F*", "S"):
            q = [z[2] for z in Z if z[0] == k and z[1] == n and z[3] == site]
            if q: O["area"][f"{site} {n} {k}"] = [round(Q.median(q)), round(sorted(q)[int(.9 * len(q))]), len(q)]
json.dump(O, open("/home/claude/e535w/logs_E535.json", "w")); print(O["area"], O["food"])
