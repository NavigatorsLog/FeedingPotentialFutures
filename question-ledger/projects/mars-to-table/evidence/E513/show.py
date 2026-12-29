import json,collections,sys
o=json.load(open(sys.argv[1]))
for w in o:
    f=o[w]['floating']; c=collections.OrderedDict()
    for e in f: c.setdefault((tuple(e['parts']),tuple(e['mats'])),[0,e['centre'],e['size']])[0]+=1
    print('==',w,'floating',len(f)); [print('  ',v[0],k[0],k[1],v[1],v[2]) for k,v in list(c.items())[:40]]
    print('  planes',len(o[w]['planes'])); [print('    ',e['a'],e['b'],e['faces'],e['moving'],e['cm2'],e['at']) for e in o[w]['planes'][:24]]
    print('  robot',len(o[w].get('robot',[]))); [print('    ',e) for e in o[w].get('robot',[])[:40]]
