import json,numpy as np
L=json.load(open('/tmp/dl_s7/G4.json')); T=np.load('/tmp/dl_s7/G4.npy',mmap_mode='r'); i=0; F=[]
for m in L['meshes']:
    t=np.asarray(T[i:i+m['n']],float); i+=m['n']
    if m['part']=='LED-Gn' and m['mat']=='white':
        k=m['n']//m['inst']
        for j in range(m['inst']): q=t[j*k:(j+1)*k].reshape(-1,3); F.append([q.min(0).round(3).tolist(),q.max(0).round(3).tolist()])
F.sort(key=lambda f:(round(f[0][1],1),f[0][2],f[0][0]))
for f in F: print(f)
