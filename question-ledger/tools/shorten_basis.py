"""Shorten an answer's basis: keep what holds now, what was struck in this release, and this release's own note.
Everything older stays word for word in the answer's history (each earlier release keeps its full basis). [CL]"""
import re
NOTE=re.compile(r"^\[(Re-|Corrected|Changed|Fix changed|Follow-up|Basis|Polarity|Updated|Checked|The basis|Re-answered|Evidence|Also|Answer|Wording|Figures|Numbers|Added|Reworded|Fixed|Fix |Link|Note)")
def groups(s):
    out=[];d=0;st=None
    for i,c in enumerate(s):
        if c=='[':
            if d==0: st=i
            d+=1
        elif c==']' and d:
            d-=1
            if d==0: out.append((st,i+1))
    return out
def shorten(b,old,R):
    # b: basis now; old: basis of the release before
    notes=[(i,j) for i,j in groups(b) if NOTE.match(b[i:j])]
    keep=[];txt=b
    for i,j in reversed(notes):
        n=b[i:j]
        if R in n: keep.insert(0,n)
        txt=txt[:i]+txt[j:]
    strikes=set(re.findall(r'~~.*?~~',old,flags=re.S))
    n0=len(re.findall(r'~~.*?~~',txt,flags=re.S))
    txt=re.sub(r'~~.*?~~',lambda m:'' if m.group(0) in strikes else m.group(0),txt,flags=re.S)
    txt=re.sub(r'[ \t]{2,}',' ',txt).strip(); txt=re.sub(r' +([,.;)])',r'\1',txt)
    cut=len(notes)-len(keep)+n0-len(re.findall(r'~~.*?~~',txt,flags=re.S))
    return txt,keep,cut
