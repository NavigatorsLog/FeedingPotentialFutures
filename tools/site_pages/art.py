"""SVG illustrations for the Mars to Table Living Base site.
All art is original, drawn from the project's own geometry (D-400) and sourced references
(ISS Cupola windows, isogrid shells, Mars sky colour). [CL] art direction."""
import math, random

def hexpts(cx, cy, r, rot=0):
    return [(cx + r * math.cos(math.radians(60 * i + rot)), cy + r * math.sin(math.radians(60 * i + rot))) for i in range(6)]

def P(pts):
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)

def stars(n, w, h, seed, ymax=None, cls=True):
    rnd = random.Random(seed); out = []
    for i in range(n):
        x = rnd.uniform(0, w); y = rnd.uniform(0, ymax or h); r = rnd.choice([0.6, 0.8, 1.0, 1.2, 1.6])
        o = rnd.uniform(0.35, 0.95); c = ' class="twinkle"' if cls and i % 7 == 0 else ''
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#fff" opacity="{o:.2f}"{c} style="animation-delay:{rnd.uniform(0,5):.1f}s"/>')
    return "".join(out)

def ridge(w, base, amp, seed, step=40):
    rnd = random.Random(seed); pts = [(0, base)]; x = 0
    while x <= w + step:
        x += step; pts.append((x, base - amp * (0.5 + 0.5 * math.sin(x / 170 + seed)) - rnd.uniform(0, amp * 0.35)))
    return "M" + " L".join(f"{a:.0f},{b:.0f}" for a, b in pts) + f" L{w+step},{base+600} L0,{base+600} Z"

def lookout(night=False, w=1600, h=1000, uid="h", cxf=0.5, cyf=0.45, rf=0.40):
    """The Lookout: a cupola-style faceted window in the dome head of the commons, Mars outside."""
    cx, cy, R = w * cxf, h * cyf, h * rf
    hx = hexpts(cx, cy, R, 0)
    inner = hexpts(cx, cy, R * 0.42, 0)
    bottom = cy + R * math.sin(math.radians(60))
    ground = cy + R * 0.42
    if night:
        sky = [("0", "#020309"), ("0.6", "#070b1a"), ("1", "#161829")]
        land = ["#0d0907", "#070505"]; earth = (cx + R * 0.30, cy - R * 0.38)
    else:
        sky = [("0", "#070a1c"), ("0.40", "#262443"), ("0.68", "#68494c"), ("0.86", "#b8845e"), ("1", "#dcae7d")]
        land = ["#3c1e15", "#25130d"]; earth = (cx + R * 0.36, cy - R * 0.30)
    stops = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in sky)
    mull = []
    for i in range(6):
        a, b = hx[i], hx[(i + 1) % 6]; ia, ib = inner[i], inner[(i + 1) % 6]
        mull.append(f"M{ia[0]:.1f},{ia[1]:.1f} L{a[0]:.1f},{a[1]:.1f}")
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        mull.append(f"M{ia[0]:.1f},{ia[1]:.1f} L{mx:.1f},{my:.1f} L{ib[0]:.1f},{ib[1]:.1f}")
    md = " ".join(mull)
    sunx = cx - R * 0.42; suny = ground - 62
    earth_g = (f'<circle cx="{earth[0]:.0f}" cy="{earth[1]:.0f}" r="22" fill="url(#{uid}eg)"/>'
               f'<circle cx="{earth[0]:.0f}" cy="{earth[1]:.0f}" r="{4.6 if night else 4.0}" fill="#d8eeff"/>'
               f'<circle cx="{earth[0]+10:.0f}" cy="{earth[1]+8:.0f}" r="1.5" fill="#e9eef5" opacity=".85"/>')
    sun = "" if night else (f'<circle cx="{sunx:.0f}" cy="{suny:.0f}" r="{R*0.62:.0f}" fill="url(#{uid}halo)"/>'
                            f'<circle cx="{sunx:.0f}" cy="{suny:.0f}" r="8" fill="#f3f8ff"/>')
    wall = f"M-10,-10 H{w+10} V{h+10} H-10 Z M" + P(hx).replace(" ", " L") + " Z"
    sill_y = bottom + 30
    mugx = cx + R * 0.30
    return f'''<svg class="scene" viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMid slice" role="img" aria-label="{'Night' if night else 'Dusk'} through the Lookout window: Mars horizon, Earth as the evening star, a warm drink on the sill">
<defs>
<linearGradient id="{uid}sky" x1="0" x2="0" gradientUnits="userSpaceOnUse" y1="{cy-R:.0f}" y2="{ground+20:.0f}">{stops}</linearGradient>
<radialGradient id="{uid}halo"><stop offset="0" stop-color="#cfe8ff" stop-opacity=".95"/><stop offset=".28" stop-color="#86b9de" stop-opacity=".5"/><stop offset="1" stop-color="#86b9de" stop-opacity="0"/></radialGradient>
<radialGradient id="{uid}eg"><stop offset="0" stop-color="#a9d6ff" stop-opacity=".55"/><stop offset="1" stop-color="#a9d6ff" stop-opacity="0"/></radialGradient>
<linearGradient id="{uid}alu" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5c6570"/><stop offset=".45" stop-color="#c9d1da"/><stop offset=".55" stop-color="#8a939e"/><stop offset="1" stop-color="#3d444d"/></linearGradient>
<radialGradient id="{uid}warm" gradientUnits="userSpaceOnUse" cx="{mugx:.0f}" cy="{sill_y+60:.0f}" r="{R*1.6:.0f}"><stop offset="0" stop-color="#ffcf91" stop-opacity=".42"/><stop offset=".45" stop-color="#d98c4a" stop-opacity=".12"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>
<linearGradient id="{uid}glass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#bfe4ff" stop-opacity=".10"/><stop offset=".3" stop-color="#bfe4ff" stop-opacity="0"/><stop offset=".62" stop-color="#ffffff" stop-opacity=".05"/><stop offset=".64" stop-color="#ffffff" stop-opacity="0"/></linearGradient>
<pattern id="{uid}iso" width="46" height="79.7" patternUnits="userSpaceOnUse"><path d="M0 0L23 39.85L46 0M0 79.7L23 39.85L46 79.7M0 39.85H46" fill="none" stroke="#9fb3c8" stroke-opacity=".10" stroke-width="1.4"/></pattern>
<clipPath id="{uid}win"><polygon points="{P(hx)}"/></clipPath>
</defs>
<rect width="{w}" height="{h}" fill="#06080d"/>
<g clip-path="url(#{uid}win)">
<rect x="0" y="0" width="{w}" height="{h}" fill="url(#{uid}sky)"/>
{stars(80 if night else 30, w, h, 7, ymax=ground - (40 if night else 170))}
{sun}{earth_g}
<path d="{ridge(w, ground - 26, 44, 3, 60)}" fill="{land[0]}" opacity=".9"/>
<path d="{ridge(w, ground + 14, 28, 9, 36)}" fill="{land[1]}"/>
<rect width="{w}" height="{h}" fill="url(#{uid}glass)"/>
</g>
<path d="{wall}" fill="#090d14" fill-rule="evenodd"/>
<path d="{wall}" fill="url(#{uid}iso)" fill-rule="evenodd"/>
<rect width="{w}" height="{h}" fill="url(#{uid}warm)"/>
<path d="{md}" stroke="#0b0f15" stroke-width="13" fill="none" stroke-linecap="round"/>
<path d="{md}" stroke="url(#{uid}alu)" stroke-width="6" fill="none" stroke-linecap="round" opacity=".9"/>
<polygon points="{P(inner)}" fill="none" stroke="url(#{uid}alu)" stroke-width="6"/>
<polygon points="{P(hx)}" fill="none" stroke="#0b0f15" stroke-width="34"/>
<polygon points="{P(hx)}" fill="none" stroke="url(#{uid}alu)" stroke-width="16"/>
<polygon points="{P(hexpts(cx, cy, R + 30, 0))}" fill="none" stroke="#c9d1da" stroke-opacity=".16" stroke-width="2"/>
<rect x="{cx-R*1.25:.0f}" y="{sill_y:.0f}" width="{R*2.5:.0f}" height="26" rx="3" fill="#121821"/>
<path d="M{cx-R*1.25:.0f},{sill_y:.0f} H{cx+R*1.25:.0f}" stroke="#f3c98f" stroke-opacity=".45" stroke-width="2"/>
<g transform="translate({mugx:.0f},{sill_y-58:.0f})">
<ellipse cx="22" cy="58" rx="34" ry="5" fill="#000" opacity=".5"/>
<path d="M0,6 H44 V48 Q44,58 34,58 H10 Q0,58 0,48 Z" fill="#ddd6ca"/>
<path d="M44,16 Q62,16 62,30 Q62,44 44,44" fill="none" stroke="#ddd6ca" stroke-width="7"/>
<ellipse cx="22" cy="6" rx="22" ry="5" fill="#5a3422"/>
<g class="steam" fill="none" stroke="#ffffff" stroke-opacity=".5" stroke-width="2.4" stroke-linecap="round">
<path d="M14,-2 C8,-16 20,-26 12,-42"/><path d="M24,-2 C30,-18 18,-28 26,-46"/><path d="M33,-2 C27,-14 37,-22 31,-36"/></g>
</g>
</svg>'''

def frame_wall(uid, w=800, h=600, glow="#ffcf91", go=.35, cxy=(.5, 1.0)):
    return (f'<defs><pattern id="{uid}iso" width="40" height="69.3" patternUnits="userSpaceOnUse"><path d="M0 0L20 34.64L40 0M0 69.3L20 34.64L40 69.3M0 34.64H40" fill="none" stroke="#a9bdd2" stroke-opacity=".12" stroke-width="1.2"/></pattern>'
            f'<radialGradient id="{uid}g" cx="{cxy[0]}" cy="{cxy[1]}" r=".8"><stop offset="0" stop-color="{glow}" stop-opacity="{go}"/><stop offset="1" stop-color="{glow}" stop-opacity="0"/></radialGradient></defs>'
            f'<rect width="{w}" height="{h}" fill="#080b11"/><rect width="{w}" height="{h}" fill="url(#{uid}iso)"/>')

def wake():
    # crew quarters: sleep pod with sol-light panel ramping from warm to cool
    return f'''<svg viewBox="0 0 800 600" role="img" aria-label="Crew quarters at wake: the light panel ramps from warm to cool daylight">
{frame_wall("wk", glow="#cfe6ff", go=.30, cxy=(.62,.15))}
<defs><linearGradient id="wkl" x1="0" x2="1"><stop offset="0" stop-color="#ffc98a"/><stop offset=".5" stop-color="#fff1dc"/><stop offset="1" stop-color="#d9ecff"/></linearGradient>
<linearGradient id="wkb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a3442"/><stop offset="1" stop-color="#121821"/></linearGradient></defs>
<path d="M120,70 H680 Q720,70 720,110 V520 H80 V110 Q80,70 120,70 Z" fill="none" stroke="#7d8a99" stroke-opacity=".35" stroke-width="3"/>
<rect x="150" y="96" width="500" height="16" rx="8" fill="url(#wkl)"/>
<rect x="150" y="96" width="500" height="16" rx="8" fill="url(#wkl)" opacity=".5" filter="blur(6px)"/>
<path d="M150,120 L110,420 H690 L650,120 Z" fill="#cfe6ff" opacity=".05"/>
<rect x="110" y="380" width="580" height="110" rx="18" fill="url(#wkb)"/>
<rect x="128" y="360" width="200" height="44" rx="20" fill="#d7dee8" opacity=".85"/>
<path d="M300,392 Q470,350 676,392 V440 H300 Z" fill="#5b6b7f"/>
<path d="M300,392 Q470,350 676,392" stroke="#cfe6ff" stroke-opacity=".5" stroke-width="2" fill="none"/>
<g font-family="JetBrains Mono, monospace" font-size="15" fill="#aeb8c4"><text x="150" y="150">06:30  wake</text><text x="150" y="172" fill="#f3c98f">2700 K  to  6500 K</text></g>
<rect x="560" y="150" width="90" height="120" rx="6" fill="#0d1219" stroke="#7d8a99" stroke-opacity=".4"/>
<rect x="572" y="164" width="66" height="8" rx="4" fill="#93d08c" opacity=".8"/><rect x="572" y="180" width="44" height="6" rx="3" fill="#aeb8c4" opacity=".5"/><rect x="572" y="194" width="54" height="6" rx="3" fill="#aeb8c4" opacity=".5"/>
<text x="572" y="236" font-family="JetBrains Mono, monospace" font-size="11" fill="#93d08c">G1-G4 OK</text>
</svg>'''

def breakfast():
    rnd = random.Random(4)
    bowls = []
    for i, (x, y) in enumerate([(230, 330), (420, 300), (600, 345)]):
        bowls.append(f'<ellipse cx="{x}" cy="{y+22}" rx="86" ry="20" fill="#000" opacity=".35"/>'
                     f'<path d="M{x-80},{y} Q{x},{y+70} {x+80},{y} Z" fill="#e8e2d8"/>'
                     f'<ellipse cx="{x}" cy="{y}" rx="80" ry="20" fill="#e8e2d8"/>'
                     f'<ellipse cx="{x}" cy="{y+2}" rx="70" ry="15" fill="#e39a5a"/>'
                     + "".join(f'<circle cx="{x+rnd.uniform(-50,50):.0f}" cy="{y+rnd.uniform(-6,8):.0f}" r="{rnd.uniform(2,4):.1f}" fill="#7a3b23"/>' for _ in range(6))
                     + "".join(f'<ellipse cx="{x+rnd.uniform(-55,55):.0f}" cy="{y+rnd.uniform(-7,9):.0f}" rx="4" ry="2" fill="#f6dfb8" opacity=".8"/>' for _ in range(10)))
    toast = ('<g transform="translate(330,430) rotate(-8)"><rect x="0" y="0" width="120" height="92" rx="22" fill="#8a4f24"/><rect x="8" y="8" width="104" height="76" rx="16" fill="#cfa36c"/>'
             + "".join(f'<ellipse cx="{rnd.uniform(18,100):.0f}" cy="{rnd.uniform(16,76):.0f}" rx="{rnd.uniform(2,5):.1f}" ry="{rnd.uniform(1.5,3):.1f}" fill="#a8783f"/>' for _ in range(26)) + '</g>')
    return f'''<svg viewBox="0 0 800 600" role="img" aria-label="Breakfast at the one table: sweet potato and cracked-wheat porridge, whole-wheat toast, hot drinks">
{frame_wall("bf", glow="#ffe2b8", go=.38, cxy=(.5,.0))}
<path d="M0,230 H800 V600 H0 Z" fill="#11161e"/>
<path d="M0,230 H800" stroke="#f3c98f" stroke-opacity=".35" stroke-width="2"/>
<path d="M0,230 H800 V600 H0 Z" fill="url(#bfg)" opacity=".6"/>
{''.join(bowls)}{toast}
<g transform="translate(560,430)"><ellipse cx="30" cy="62" rx="40" ry="8" fill="#000" opacity=".4"/><path d="M0,6 H58 V52 Q58,64 46,64 H12 Q0,64 0,52 Z" fill="#cfd6df"/><ellipse cx="29" cy="6" rx="29" ry="7" fill="#4a2a1a"/>
<g class="steam" fill="none" stroke="#fff" stroke-opacity=".45" stroke-width="2.2" stroke-linecap="round"><path d="M18,-2 C12,-14 24,-24 16,-38"/><path d="M30,-2 C36,-16 24,-26 32,-42"/><path d="M42,-2 C36,-12 46,-20 40,-32"/></g></g>
<g font-family="JetBrains Mono, monospace" font-size="15" fill="#aeb8c4"><text x="40" y="60">07:10  breakfast</text><text x="40" y="82" fill="#f3c98f">B1  porridge  ·  B4  toast</text></g>
</svg>'''

def fields():
    # growth module section from D-400: 8.4 m circle, 8.0 m floor, racks both sides; crew-visit light turns white near the hatch
    leaves = []; rnd = random.Random(11)
    for side in (-1, 1):
        for tier in range(4):
            y = 250 + tier * 62
            for k in range(9):
                x = 400 + side * (82 + k * 25)
                leaves.append(f'<ellipse cx="{x:.0f}" cy="{y - 6 + rnd.uniform(-3,3):.0f}" rx="{rnd.uniform(9,14):.0f}" ry="{rnd.uniform(5,8):.0f}" fill="#{rnd.choice(["5fae5a","74c06a","4f9a52","8fd17e"])}" transform="rotate({rnd.uniform(-30,30):.0f} {x:.0f} {y:.0f})"/>')
    return f'''<svg viewBox="0 0 800 600" role="img" aria-label="Inside a growth room: a vaulted pressure vessel with four tiers of crops each side; the crop light turns natural white as the crew enter">
<defs><radialGradient id="fdv" cx=".5" cy=".35" r=".75"><stop offset="0" stop-color="#c85cff" stop-opacity=".45"/><stop offset=".6" stop-color="#ff5ca8" stop-opacity=".18"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>
<linearGradient id="fdw" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#fff4e2" stop-opacity=".55"/><stop offset="1" stop-color="#fff4e2" stop-opacity="0"/></linearGradient>
<clipPath id="fdc"><circle cx="400" cy="300" r="290"/></clipPath>
<pattern id="fdi" width="40" height="69.3" patternUnits="userSpaceOnUse"><path d="M0 0L20 34.64L40 0M0 69.3L20 34.64L40 69.3M0 34.64H40" fill="none" stroke="#d6b8ff" stroke-opacity=".16" stroke-width="1.2"/></pattern></defs>
<rect width="800" height="600" fill="#06070c"/>
<g clip-path="url(#fdc)"><rect width="800" height="600" fill="#140a1c"/><rect width="800" height="600" fill="url(#fdi)"/><rect width="800" height="600" fill="url(#fdv)"/>
<rect x="0" y="470" width="800" height="200" fill="#0d0a12"/>
{''.join(f'<rect x="{x}" y="{200+t*62}" width="220" height="5" fill="#b7a0c9" opacity=".5"/>' for x in (110, 470) for t in range(5))}
{''.join(f'<rect x="{x}" y="{196+t*62}" width="220" height="3" fill="#ff7ad9" opacity=".8"/>' for x in (110, 470) for t in range(4))}
{''.join(leaves)}
<path d="M350,470 L300,600 H500 L450,470 Z" fill="url(#fdw)"/>
</g>
<circle cx="400" cy="300" r="290" fill="none" stroke="#c9d1da" stroke-opacity=".5" stroke-width="5"/>
<path d="M118,470 H682" stroke="#c9d1da" stroke-opacity=".5" stroke-width="3"/>
<g font-family="JetBrains Mono, monospace" font-size="15" fill="#aeb8c4"><text x="24" y="40">09:00  the fields</text><text x="24" y="62" fill="#f3c98f">8.4 m vault · crew-visit light</text></g>
</svg>'''

def dinner():
    seats = []
    for i in range(7):
        t = i / 6; y = 330 + t * 230; spread = 80 + t * 230
        for s in (-1, 1):
            x = 400 + s * spread
            seats.append(f'<rect x="{x - 14 - t*8:.0f}" y="{y - 40 - t*20:.0f}" width="{28 + t*16:.0f}" height="{44 + t*26:.0f}" rx="8" fill="#1a212c" stroke="#c9d1da" stroke-opacity=".2"/>')
            seats.append(f'<ellipse cx="{400 + s*(spread-40-t*20):.0f}" cy="{y:.0f}" rx="{14+t*16:.0f}" ry="{4+t*5:.0f}" fill="#e8e2d8" opacity=".9"/>')
    lamps = "".join(f'<line x1="{400}" y1="60" x2="{400}" y2="{150+i*30}" stroke="#7d8a99" stroke-opacity=".4"/>' for i in range(0))
    pend = "".join(f'<g><line x1="{x}" y1="0" x2="{x}" y2="{yy-14}" stroke="#7d8a99" stroke-opacity=".5"/><path d="M{x-r},{yy} Q{x},{yy-r*1.1} {x+r},{yy} Z" fill="#c9d1da"/><ellipse cx="{x}" cy="{yy}" rx="{r}" ry="{r*0.25:.1f}" fill="#ffd9a3"/><circle cx="{x}" cy="{yy+r*1.2:.0f}" r="{r*3.5:.0f}" fill="url(#dng)"/></g>'
                   for x, yy, r in [(400, 205, 7), (400, 150, 13), (400, 80, 22)])
    return f'''<svg viewBox="0 0 800 600" role="img" aria-label="End of shift: fifteen places at one long table in the commons, the spine hatch open to the lit fields beyond">
<defs><radialGradient id="dng"><stop offset="0" stop-color="#ffcf91" stop-opacity=".45"/><stop offset="1" stop-color="#ffcf91" stop-opacity="0"/></radialGradient>
<radialGradient id="dnf" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#b7ffb0" stop-opacity=".9"/><stop offset="1" stop-color="#3a9a4a" stop-opacity=".2"/></radialGradient></defs>
{frame_wall("dn", glow="#ffcf91", go=.25, cxy=(.5,.6))}
<path d="M400,40 m-330,0 a330,330 0 0,1 660,0" fill="none" stroke="#c9d1da" stroke-opacity=".18" stroke-width="3"/>
<rect x="360" y="230" width="80" height="100" rx="40" fill="url(#dnf)"/><rect x="360" y="230" width="80" height="100" rx="40" fill="none" stroke="#c9d1da" stroke-opacity=".6" stroke-width="5"/>
<path d="M370,330 L160,600 H640 L430,330 Z" fill="#3b2a1e"/><path d="M370,330 L160,600 H640 L430,330 Z" fill="url(#dng)" opacity=".7"/>
<path d="M370,330 L160,600 M430,330 L640,600" stroke="#f3c98f" stroke-opacity=".4" stroke-width="2"/>
{''.join(seats)}{pend}
<g font-family="JetBrains Mono, monospace" font-size="15" fill="#aeb8c4"><text x="24" y="40">18:30  one table</text><text x="24" y="62" fill="#f3c98f">15 places · 2700 K</text></g>
</svg>'''

def bread(seed=5, w=900, h=900):
    """Station wheat loaf: crust and crumb, drawn to the bake described on the Food page."""
    rnd = random.Random(seed)
    cx, cy = 450, 470
    holes = []
    for _ in range(420):
        a = rnd.uniform(0, 2 * math.pi); rr = math.sqrt(rnd.uniform(0, 1)) * 0.88
        x = cx + math.cos(a) * 300 * rr; y = cy + 40 + math.sin(a) * 210 * rr
        if y < cy - 120: continue
        s = rnd.choice([2, 3, 3, 4, 5, 6, 8]) if rnd.random() > .05 else rnd.uniform(10, 16)
        holes.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{s:.1f}" ry="{s*rnd.uniform(.5,.85):.1f}" transform="rotate({rnd.uniform(-35,35):.0f} {x:.0f} {y:.0f})" fill="#7a5530" opacity="{rnd.uniform(.45,.85):.2f}"/>')
    bran = "".join(f'<ellipse cx="{cx + rnd.uniform(-280,280):.0f}" cy="{cy + 40 + rnd.uniform(-150,200):.0f}" rx="{rnd.uniform(1.2,2.8):.1f}" ry="{rnd.uniform(.6,1.4):.1f}" fill="#5a3518" opacity=".75" transform="rotate({rnd.uniform(0,180):.0f} {cx} {cy})"/>' for _ in range(300))
    blist = "".join(f'<circle cx="{rnd.uniform(140,760):.0f}" cy="{rnd.uniform(170,300):.0f}" r="{rnd.uniform(1.5,3.5):.1f}" fill="#3e1c0b" opacity=".55"/>' for _ in range(90))
    return f'''<svg viewBox="0 0 {w} {h}" role="img" aria-label="The station wheat loaf cut open: thin deep-chestnut crust with one opened score, a moist slightly tight whole-wheat crumb with bran flecks">
<defs>
<radialGradient id="brbg" cx=".5" cy=".45" r=".7"><stop offset="0" stop-color="#2a1d14"/><stop offset="1" stop-color="#07090d"/></radialGradient>
<linearGradient id="brc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b06a2c"/><stop offset=".45" stop-color="#7c4119"/><stop offset="1" stop-color="#3f1d0b"/></linearGradient>
<radialGradient id="brm" cx=".45" cy=".35" r=".8"><stop offset="0" stop-color="#e6c896"/><stop offset=".7" stop-color="#cfa66f"/><stop offset="1" stop-color="#b98c55"/></radialGradient>
<radialGradient id="brl" cx=".3" cy=".1" r=".9"><stop offset="0" stop-color="#ffe3b5" stop-opacity=".35"/><stop offset="1" stop-color="#ffe3b5" stop-opacity="0"/></radialGradient>
<clipPath id="brcut"><ellipse cx="{cx}" cy="{cy+40}" rx="300" ry="215"/></clipPath>
</defs>
<rect width="{w}" height="{h}" fill="url(#brbg)"/>
<ellipse cx="{cx}" cy="{cy+270}" rx="380" ry="40" fill="#000" opacity=".55"/>
<path d="M120,330 Q140,150 450,135 Q760,150 780,330 Q790,430 760,470 H140 Q110,430 120,330 Z" fill="url(#brc)"/>
{blist}
<path d="M250,220 Q450,150 650,215" fill="none" stroke="#2c1307" stroke-width="16" stroke-linecap="round" opacity=".8"/>
<path d="M255,212 Q450,140 648,206" fill="none" stroke="#e0b27a" stroke-width="5" stroke-linecap="round" opacity=".75"/>
<ellipse cx="{cx}" cy="{cy+40}" rx="314" ry="229" fill="#4a230d"/>
<g clip-path="url(#brcut)"><rect x="100" y="200" width="700" height="600" fill="url(#brm)"/>{''.join(holes)}{bran}<rect x="100" y="200" width="700" height="600" fill="url(#brl)"/></g>
<ellipse cx="{cx}" cy="{cy+40}" rx="300" ry="215" fill="none" stroke="#6b3714" stroke-width="5"/>
</svg>'''

def crumb_zoom(seed=8):
    rnd = random.Random(seed); out = []
    for _ in range(60):
        x, y = rnd.uniform(0, 400), rnd.uniform(0, 400); s = rnd.choice([4, 6, 8, 10, 14, 20])
        out.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{s}" ry="{s*rnd.uniform(.5,.8):.1f}" fill="#80582f" opacity=".75" transform="rotate({rnd.uniform(-40,40):.0f} {x:.0f} {y:.0f})"/><ellipse cx="{x-s*.2:.0f}" cy="{y-s*.25:.0f}" rx="{s*.7:.1f}" ry="{s*.35:.1f}" fill="#f3dcb0" opacity=".25"/>')
    bran = "".join(f'<rect x="{rnd.uniform(0,400):.0f}" y="{rnd.uniform(0,400):.0f}" width="{rnd.uniform(3,7):.1f}" height="{rnd.uniform(1.4,2.6):.1f}" rx="1" fill="#5a3518" transform="rotate({rnd.uniform(0,180):.0f} 200 200)"/>' for _ in range(80))
    return f'<svg viewBox="0 0 400 400" role="img" aria-label="Crumb close-up: small irregular cells, bran flecks"><rect width="400" height="400" fill="#d5b07a"/>{"".join(out)}{bran}</svg>'

def base_plan():
    """E-122: plan drawn from sizing_dr46.json (was sizing_dr44.json before E-128) (D-400 Rev AZ), 15 px = 1 m. Pre-E-122 version kept in superseded/art_pre_E122.py."""
    import json as _j
    Z = _j.load(open("/home/claude/m2t_research/E071/sizing_dr46.json")); G, C, SP = Z["growth"], Z["commons"], Z["spine"]; PITCH = Z["bay_pitch"]
    s = 15; ox, oy = 240, 372; sp_w, sp_h = SP["len"] * s, SP["D"] * s; GAP = 0.8 * s
    def mod(b, up, name, V, kind="g"):
        w = V["D"] * s; Lc = V["cyl_len"] * s; hd = V["head_depth"] * s; x = ox + ((b + 0.5) * PITCH - V["D"] / 2) * s
        fill = "#16301c" if kind == "g" else "#2a2014"; st = "#93d08c" if kind == "g" else "#f3c98f"
        if up:
            y0 = oy - GAP - hd; y1 = y0 - Lc
            d = f"M{x},{y0} A{w/2},{hd} 0 0 0 {x + w},{y0} V{y1} A{w/2},{hd} 0 0 0 {x},{y1} Z"; ty = (y0 + y1) / 2; tip = y1 - hd
        else:
            y0 = oy + sp_h + GAP + hd; y1 = y0 + Lc
            d = f"M{x},{y0} A{w/2},{hd} 0 0 1 {x + w},{y0} V{y1} A{w/2},{hd} 0 0 1 {x},{y1} Z"; ty = (y0 + y1) / 2; tip = y1 + hd
        return f'<path d="{d}" fill="{fill}" stroke="{st}" stroke-width="2"/><text x="{x + w/2}" y="{ty + 10}" text-anchor="middle" font-family="Instrument Serif, serif" font-size="30" fill="{st}">{name}</text>', x, w, tip
    m = {}
    for name, (b, up, V, k) in {"C1": (0, True, C, "c"), "G2": (1, True, G, "g"), "G4": (2, True, G, "g"), "G1": (0, False, G, "g"), "G3": (1, False, G, "g")}.items(): m[name] = mod(b, up, name, V, k)
    parts = "".join(v[0] for v in m.values())
    cx1 = m["C1"][1] + m["C1"][2] / 2; look_y = m["C1"][3]
    lookout = (f'<g><circle cx="{cx1}" cy="{look_y + 14}" r="22" fill="none" stroke="#ffd9a3" stroke-width="2" stroke-dasharray="5 4"/>'
               f'<polygon points="{P(hexpts(cx1, look_y + 14, 11, 30))}" fill="#ffd9a3" opacity=".35"/>'
               f'<text x="{cx1 - 36}" y="{look_y - 14}" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="17" fill="#ffd9a3">The Lookout (DR-27, WIN-C1-01)</text></g>')
    xo = []
    for a, bb, up, f in (("C1", "G2", True, 0.62), ("G2", "G4", True, 0.62), ("G1", "G3", False, 0.62)):
        xa = m[a][1] + m[a][2]; xb = m[bb][1]; yy = oy - GAP - (G["head_depth"] + f * C["cyl_len"]) * s if up else oy + sp_h + GAP + (G["head_depth"] + f * C["cyl_len"]) * s
        xo.append(f'<rect x="{xa}" y="{yy - 4}" width="{xb - xa}" height="8" fill="#f3c98f"/>')
    labels = '<text x="{0}" y="{1}" font-family="JetBrains Mono, monospace" font-size="15" fill="#f3c98f">XO-01 to XO-03 crossovers</text>'.format(m["G4"][1] + m["G4"][2] + 12, oy - 60)
    return f'''<svg viewBox="0 0 1000 800" role="img" aria-label="Plan of the Living Base drawn to scale from sheet D-400 Rev AZ: a 26.1 m spine with commons C1 and growth modules G1 to G4 as 7.7 m vessels, crossovers, two connectors to the habitat, and the Lookout at the end of the commons">
<rect width="1000" height="800" fill="#080b11"/>
<rect width="1000" height="800" fill="url(#pl-iso)"/>
<defs><pattern id="pl-iso" width="30" height="52" patternUnits="userSpaceOnUse"><path d="M0 0L15 26L30 0M0 52L15 26L30 52M0 26H30" fill="none" stroke="#9fb3c8" stroke-opacity=".06"/></pattern></defs>
{parts}{"".join(xo)}{labels}
<rect x="{ox}" y="{oy}" width="{sp_w}" height="{sp_h}" fill="#1b2533" stroke="#a9dcff" stroke-width="2"/>
<text x="{ox + sp_w/2}" y="{oy + sp_h/2 + 6}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="17" fill="#a9dcff">SPINE {SP["len"]:.1f} m · lit green path</text>
<path d="M{ox},{oy + sp_h/2} H{ox - 200}" stroke="#a9dcff" stroke-width="8" stroke-opacity=".35"/>
<text x="{ox - 198}" y="{oy + sp_h/2 - 14}" font-family="JetBrains Mono, monospace" font-size="17" fill="#aeb8c4">to habitat (about 20 m)</text>
<path d="M{ox + sp_w},{oy + sp_h/2} H{ox + sp_w + 110}" stroke="#a9dcff" stroke-width="8" stroke-opacity=".35" stroke-dasharray="10 6"/>
<text x="{ox + sp_w + 12}" y="{oy + sp_h/2 + 34}" font-family="JetBrains Mono, monospace" font-size="17" fill="#aeb8c4">second connector to habitat</text>
<text x="{ox + sp_w + 10}" y="{oy + sp_h/2 + 50}" font-family="JetBrains Mono, monospace" font-size="17" fill="#aeb8c4">(about 48 m, DR-15)</text>
<text x="{ox + (2.5 * PITCH - 3.5) * s}" y="{oy + sp_h + 70}" font-family="JetBrains Mono, monospace" font-size="17" fill="#7f8a97">open bay (expansion)</text>
{lookout}
<g font-family="JetBrains Mono, monospace" font-size="17" fill="#7f8a97"><path d="M60,770 H{60 + 10 * s}" stroke="#aeb8c4"/><path d="M60,764 V776 M{60 + 10 * s},764 V776" stroke="#aeb8c4"/><text x="{70 + 10 * s}" y="774">10 m</text>
<text x="40" y="24" fill="#aeb8c4">Plan to scale from D-400 Rev AZ · vessels {G["D"]:.1f} m · bay {PITCH:.1f} m</text></g>
</svg>'''

def section():
    """E-122: section through a growth module from sizing_dr46.json (was sizing_dr44.json before E-128) (D-400 Rev AZ Section A), 46 px = 1 m. Pre-E-122 version in superseded/art_pre_E122.py."""
    import json as _j
    G = _j.load(open("/home/claude/m2t_research/E071/sizing_dr46.json"))["growth"]
    s = 50; cx, cy = 300, 240; R = G["R"] * s; Rr = G["room_circle_D"] / 2 * s
    fy = cy + G["floor_below_axis"] * s; half = G["floor_width"] / 2 * s
    ticks = "".join(f'<line x1="{cx + R*math.cos(2*math.pi*i/48):.1f}" y1="{cy + R*math.sin(2*math.pi*i/48):.1f}" x2="{cx + (R+8)*math.cos(2*math.pi*i/48):.1f}" y2="{cy + R*math.sin(2*math.pi*i/48) + 8*math.sin(2*math.pi*i/48):.1f}" stroke="#aeb8c4" stroke-opacity=".5"/>' for i in range(48))
    xs = [-3.225 + 0.2875, -3.225 + 0.575 + 1.0 + 0.2875]; xs = xs + [xs[1] + 0.575]; xs = xs + [xs[2] + 1.0 + 0.575, xs[2] + 1.0 + 1.15, 3.225 - 0.2875]
    racks = ""
    for xm in xs:
        x0 = cx + (xm - 0.2875) * s; top = fy - 2.55 * s; bot = fy
        racks += f'<rect x="{x0:.1f}" y="{top:.1f}" width="{0.575*s:.1f}" height="{bot - top:.1f}" fill="none" stroke="#93d08c" stroke-opacity=".75"/>'
        racks += f'<line x1="{x0:.1f}" x2="{x0 + 0.575*s:.1f}" y1="{(top + bot)/2:.1f}" y2="{(top + bot)/2:.1f}" stroke="#ff7ad9" stroke-opacity=".6"/>'
    for xm in xs[1:5]:  # E-128 / DR-46: upper tier over the middle rows, 2.70 to 4.47 m
        x0 = cx + (xm - 0.2875) * s; top = fy - 4.47 * s; bot = fy - 2.70 * s
        racks += f'<rect x="{x0:.1f}" y="{top:.1f}" width="{0.575*s:.1f}" height="{bot - top:.1f}" fill="none" stroke="#93d08c" stroke-opacity=".75" stroke-dasharray="5 3"/>'
        racks += f'<line x1="{x0:.1f}" x2="{x0 + 0.575*s:.1f}" y1="{bot - 0.6*s:.1f}" y2="{bot - 0.6*s:.1f}" stroke="#ff7ad9" stroke-opacity=".6"/>'
    return f'''<svg viewBox="0 0 600 520" role="img" aria-label="Section through a growth module from D-400 Rev AZ: a {G['D']:.1f} m pressure vessel with ribs outside, a {G['room_circle_D']:.2f} m room circle inside the frames, a {G['floor_width']:.2f} m floor, {G['crown_above_floor']:.2f} m to the crown, six rows of racks with three corridors, an upper tier over the middle four rows, and tanks below the floor">
<rect width="600" height="520" fill="#080b11"/>
<circle cx="{cx}" cy="{cy}" r="{R}" fill="#0f1620" stroke="#c9d1da" stroke-width="3"/>{ticks}
<circle cx="{cx}" cy="{cy}" r="{Rr}" fill="none" stroke="#7f8a97" stroke-dasharray="4 4"/>
<path d="M{cx - half:.0f},{fy:.0f} H{cx + half:.0f}" stroke="#c9d1da" stroke-width="3"/>
{racks}
<path d="M{cx},{fy:.0f} V{cy - R + 4:.0f}" stroke="#f3c98f" stroke-dasharray="4 4"/>
<g font-family="JetBrains Mono, monospace" font-size="12" fill="#aeb8c4">
<text x="{cx - 1.75 * s:.0f}" y="{fy - 3.35 * s:.0f}" text-anchor="end" fill="#93d08c">upper</text><text x="{cx - 1.75 * s:.0f}" y="{fy - 3.05 * s:.0f}" text-anchor="end" fill="#93d08c">tier</text>
<text x="{cx + 8}" y="{cy - R - 14:.0f}" fill="#f3c98f">crown: {G['crown_above_floor']:.2f} m to skin, {G['room_circle_D'] / 2 + G['floor_below_axis']:.2f} m to liner</text>
<text x="{cx - 2.15 * s - 24:.0f}" y="{fy - 8:.0f}">corridor</text>
<text x="{cx - 70}" y="{fy + 50:.0f}">tanks and pumps</text>
<text x="{cx - 50}" y="{fy + 66:.0f}">below the floor</text>
<text x="20" y="500">D-400 Rev AZ Section A · {G['D']:.2f} m outside · room circle {G['room_circle_D']:.2f} m (dashed) · floor {G['floor_width']:.2f} m</text></g>
</svg>'''

def isogrid_panel():
    """Isogrid shell panel: equilateral triangle ribs; light raked across them."""
    out = []; a = 60; hgt = a * math.sqrt(3) / 2
    for row in range(-1, 9):
        for col in range(-1, 12):
            x = col * a + (a / 2 if row % 2 else 0); y = row * hgt
            out.append(f'<path d="M{x:.1f},{y:.1f} L{x + a:.1f},{y:.1f} L{x + a/2:.1f},{y + hgt:.1f} Z" fill="url(#ipf)" stroke="#d7dee7" stroke-opacity=".55" stroke-width="3"/>')
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="#c9d1da" opacity=".7"/>')
    return f'''<svg viewBox="0 0 600 420" role="img" aria-label="Isogrid: a thin skin stiffened by integral ribs in equilateral triangles, lit at a low angle">
<defs><linearGradient id="ipf" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2b333d"/><stop offset=".6" stop-color="#151b23"/><stop offset="1" stop-color="#0b0f15"/></linearGradient>
<linearGradient id="ipl" x1="0" y1="0" x2="1" y2=".3"><stop offset="0" stop-color="#ffcf91" stop-opacity=".28"/><stop offset=".5" stop-color="#ffcf91" stop-opacity="0"/></linearGradient></defs>
<rect width="600" height="420" fill="#0b0f15"/>{''.join(out)}<rect width="600" height="420" fill="url(#ipl)"/>
</svg>'''

def window_stack():
    layers = [("Debris pane", "outer, takes dust and impacts", "#7f8a97"), ("Pressure pane 1", "carries cabin pressure", "#a9dcff"),
              ("Pressure pane 2", "redundant: either one holds", "#a9dcff"), ("Scratch pane", "inner, protects the pressure panes", "#7f8a97")]
    g = []
    for i, (n, t, c) in enumerate(layers):
        x = 90 + i * 70
        g.append(f'<rect x="{x}" y="60" width="{14 if "Pressure" in n else 8}" height="260" fill="{c}" opacity=".55" rx="2"/>')
        g.append(f'<text x="{x + 6}" y="345" font-family="JetBrains Mono, monospace" font-size="11" fill="{c}" transform="rotate(35 {x + 6} 345)">{n}</text>')
    return f'''<svg viewBox="0 0 600 440" role="img" aria-label="Cupola-style window stack, outside to inside: debris pane, two pressure panes, scratch pane, then a shutter outside">
<rect width="600" height="440" fill="#080b11"/>
<rect x="20" y="40" width="40" height="300" fill="#3a1d14"/><text x="22" y="30" font-family="JetBrains Mono, monospace" font-size="11" fill="#e39a6c">Mars</text>
<rect x="64" y="50" width="10" height="280" fill="#c9d1da" opacity=".8"/><text x="58" y="378" font-family="JetBrains Mono, monospace" font-size="11" fill="#c9d1da">shutter</text>
{''.join(g)}
<rect x="400" y="40" width="180" height="300" fill="#1a140e"/><text x="410" y="30" font-family="JetBrains Mono, monospace" font-size="11" fill="#f3c98f">cabin 56.5 kPa</text>
<circle cx="490" cy="200" r="40" fill="url(#wsg)"/><defs><radialGradient id="wsg"><stop offset="0" stop-color="#ffcf91" stop-opacity=".5"/><stop offset="1" stop-color="#ffcf91" stop-opacity="0"/></radialGradient></defs>
</svg>'''
