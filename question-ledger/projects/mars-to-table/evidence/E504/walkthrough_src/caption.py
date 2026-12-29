# caption.py IN OUT "Title" "line" [top,bottom crop share] : adds the title strip with the safety line
import sys
from PIL import Image, ImageDraw, ImageFont
import glob
i,o,t,l=sys.argv[1:5]; im=Image.open(i).convert('RGB'); w,h=im.size
if len(sys.argv)>5: a,b=map(float,sys.argv[5].split(',')); im=im.crop((0,int(h*a),w,int(h*b))); w,h=im.size
F='/usr/share/fonts/truetype/dejavu/'; ft=ImageFont.truetype(F+'DejaVuSerif.ttf',34); fs=ImageFont.truetype(F+'DejaVuSans.ttf',21); fx=ImageFont.truetype(F+'DejaVuSans.ttf',16)
W=Image.new('RGB',(w,h+122),(5,7,12)); W.paste(im,(0,0)); d=ImageDraw.Draw(W); d.text((24,h+12),t,font=ft,fill=(243,201,143)); d.text((24,h+56),l,font=fs,fill=(238,242,246)); d.text((24,h+90),'Design only, not built. AI safety gate not yet passed; human review required (DR-25). E-478.',font=fx,fill=(139,150,163)); W.save(o)
