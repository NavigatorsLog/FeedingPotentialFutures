"""E-567: the picture of the report, before and now (views by shot.py). AI safety gate not yet passed; human review required (DR-25)."""
from PIL import Image,ImageDraw,ImageFont
F=lambda s,b=1: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf"%("-Bold" if b else ""),s); W,H=1100,800; im=Image.new("RGB",(2*W+60,2*H+290),"white"); d=ImageDraw.Draw(im)
d.text((20,18),"Cables, lamps and sensors of the commons: before and now (E-567)",font=F(34),fill="#111")
for i,v in enumerate(("v1","v2")):
    for j,k in enumerate(("before","after")): im.paste(Image.open(f"shots/{v}_{k}.png").convert("RGB"),(20+j*(W+20),120+i*(H+20)))
for j,s in enumerate(("Before (Rev GX): no cable to any machine; the orange kit in the way","Now (Rev GY): all 97 parts wired; the way to the breathing sets is free")): d.text((20+j*(W+20),72),s,font=F(26),fill=("#a8322a","#1e7d4f")[j])
d.text((20,2*H+155),"57 power cables and 62 signal cables on trays under the ceiling. The kitchen worktops get 325 lux on average, before 53.",font=F(24,0),fill="#222")
d.text((20,2*H+192),"The kit that cleans the air of a shut room stood in the only way to the four breathing sets. It stands under them now.",font=F(24,0),fill="#222")
d.text((20,2*H+235),"AI safety gate not yet passed; human review required (DR-25). Concept, not for construction.",font=F(20,0),fill="#666"); im.save("E567_cables_before_after.png")
