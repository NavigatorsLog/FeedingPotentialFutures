import json,sys
Q=[json.loads(l) for l in open("ledger/questions.jsonl",encoding="utf-8")]
a,b=int(sys.argv[1]),int(sys.argv[2]); last=None
for q in Q[a:b]:
    h=" > ".join(q["headings"][-2:])[:90]
    if h!=last: print("##",h); last=h
    print(q["id"],q["q"])
