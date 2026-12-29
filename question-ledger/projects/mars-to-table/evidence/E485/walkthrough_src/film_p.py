import re, textwrap
from PIL import Image, ImageDraw, ImageFont
src=open('src/build.js').read(); i=src.index('export const STAGES = ['); j=src.index(']];',i); ST=re.findall(r'\[(\d+), "([^"]+)", "([^"]+)"\]',src[i:j+2]); assert len(ST)==8
F='/usr/share/fonts/truetype/dejavu/'; ft=ImageFont.truetype(F+'DejaVuSerif.ttf',50); fs=ImageFont.truetype(F+'DejaVuSans.ttf',35); fx=ImageFont.truetype(F+'DejaVuSans.ttf',23); fd=ImageFont.truetype(F+'DejaVuSans.ttf',34)
def wrap(d,t,f,w):
    out=[]; cur=''
    for a in t.split():
        if d.textlength((cur+' '+a).strip(),font=f)>w: out.append(cur); cur=a
        else: cur=(cur+' '+a).strip()
    return out+[cur]
for n,(day,t,x) in enumerate(ST):
    im=Image.open(f'shots/v{n}.png').convert('RGB').crop((0,60,1080,920)); W=Image.new('RGB',(1080,1350),(5,7,12)); W.paste(im,(0,0)); d=ImageDraw.Draw(W); x=re.sub(r' \((HOLD|The Look)[^)]*\)','',x)
    d.text((44,880),f'Day {day}',font=fd,fill=(243,201,143)); y=926
    for l in wrap(d,t,ft,990): d.text((44,y),l,font=ft,fill=(255,255,255)); y+=62
    y+=10
    for l in wrap(d,x,fs,990): d.text((44,y),l,font=fs,fill=(220,227,234)); y+=46
    assert y<1240,(n,y)
    for k,l in enumerate(('Design only, not built. Days are planning guesses.','AI safety gate not yet passed; human review required (DR-25). E-484.')): d.text((44,1268+k*32),l,font=fx,fill=(139,150,163))
    for k in range(8): d.ellipse((800+k*31,894,816+k*31,910),fill=(243,201,143) if k<=n else (60,66,74))
    W.save(f'shots/g{n}.png')
