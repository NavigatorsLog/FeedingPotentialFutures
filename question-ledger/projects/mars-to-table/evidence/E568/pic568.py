"""E-568: the picture of the report, before and now (views by shot.py). AI safety gate not yet passed; human review required (DR-25)."""
from PIL import Image,ImageDraw,ImageFont
F=lambda s,b=1: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf"%("-Bold" if b else ""),s); W,H=1100,800; im=Image.new("RGB",(2*W+60,2*H+290),"white"); d=ImageDraw.Draw(im)
d.text((20,18),"Growth rooms: a way to every place where people stand (E-568)",font=F(34),fill="#111")
for i,v in enumerate(("v1","v3")):
    for j,k in enumerate(("before","after")): im.paste(Image.open(f"shots/{v}_{k}.png").convert("RGB"),(20+j*(W+20),120+i*(H+20)))
for j,s in enumerate(("Before (Rev GY): a cable across the way to the valves","Now (Rev GZ): the cable goes over the heads")): d.text((20+j*(W+20),72),s,font=F(26),fill=("#a8322a","#1e7d4f")[j])
d.text((20,2*H+155),"Top: the way in to the valves behind the end rack. Below: the detector for carbon monoxide hangs beside the cooler now, 1.5 m up.",font=F(24,0),fill="#222")
d.text((20,2*H+192),"It hung over a space that nobody can get into. Every cable of the room has clips or a channel now; 33 of 65 had hung too freely.",font=F(24,0),fill="#222")
d.text((20,2*H+235),"AI safety gate not yet passed; human review required (DR-25). Concept, not for construction.",font=F(20,0),fill="#666"); im.save("E568_way_to_the_valves_before_after.png")
