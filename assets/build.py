"""Draws the animated pictures on the profile page. Run: python3 build.py FONT_DIR OUT_DIR"""
import base64, random, sys
fonts, out = sys.argv[1], sys.argv[2]
b64 = lambda n: base64.b64encode(open(f"{fonts}/{n}.woff2", "rb").read()).decode()
XB, MD = b64("ExtraBold"), b64("Medium")
G, HI, DIM, BG, RED = "#2bff88", "#d8ffe9", "#0f7a45", "#030806", "#ff4d5e"

def head(w, h, label, css):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{label}">
<style>@font-face{{font-family:J;font-weight:800;src:url(data:font/woff2;base64,{XB})}}@font-face{{font-family:J;font-weight:500;src:url(data:font/woff2;base64,{MD})}}
text{{font-family:J,ui-monospace,Menlo,Consolas,monospace;font-weight:500}}{css}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.cur{{display:none}}}}</style>
'''

# The falling bits are not random: read down a column, they spell this in ASCII.
WORD = "".join(f"{ord(c):08b}" for c in "MACIEJ")

def rain(rng, w, h, step, size, lengths, speed, shades):
    s = []
    for i in range(int(w / step)):
        n = rng.randint(*lengths); line = size * 1.12; x = i * step + step / 2
        start = rng.randrange(6) * 8
        dur = rng.uniform(*speed); travel = h + n * line
        parts = []
        for k in range(n):            # k = 0 is the top of the tail
            age = n - 1 - k
            col = shades[0] if age == 0 else shades[1] if age < n * .35 else shades[2]
            op = 1 if age == 0 else max(.12, 1 - age / n)
            parts.append(f'<tspan x="{x:.0f}" dy="{line:.1f}" fill="{col}" opacity="{op:.2f}">{WORD[(start + k) % len(WORD)]}</tspan>')
        s.append(f'<text class="z" y="{-n*line:.0f}" font-size="{size}" text-anchor="middle" style="animation:f{int(travel)} {dur:.1f}s linear -{rng.uniform(0,dur):.1f}s infinite">{"".join(parts)}</text>')
        KEYS.add(int(travel))
    return "".join(s)

def banner():
    global KEYS
    KEYS = set(); rng = random.Random(7); w, h = 1280, 560
    back = rain(rng, w, h, 26, 22, (10, 22), (5, 13), (HI, G, DIM))
    front = "".join(rain(rng, w, h, 13, 16, (24, 34), (4, 9), ("#ffffff", "#f2fff8", "#c9ffe1")) for _ in range(2))
    css = "".join(f"@keyframes f{k}{{to{{transform:translateY({k}px)}}}}" for k in sorted(KEYS))
    css += f'''@media (prefers-reduced-motion:reduce){{.z{{transform:translateY(420px)}}}}.n{{font-weight:800;font-size:178px}}
@keyframes g{{0%,91%,100%{{transform:none;opacity:0}}92%{{transform:translateX(-9px);opacity:.75}}94%{{transform:translateX(7px);opacity:.6}}96%{{transform:translateX(-4px);opacity:.5}}97%{{opacity:0}}}}
@keyframes c{{50%{{opacity:0}}}}
.a{{animation:g 7s steps(1) infinite}}.b{{animation:g 7s steps(1) .12s infinite}}'''
    # three role lines, typed one after another
    roles = ["DETECTION & INCIDENT RESPONSE", "CLOUD & KUBERNETES SECURITY", "POST-QUANTUM CRYPTOGRAPHY"]
    adv, x0, total = 24.6, 96, 15
    typed = ""
    for i, r in enumerate(roles):
        n = len(r); W = n * adv; a = i * 100 / 3
        css += f'''@keyframes t{i}{{0%{{width:0}}{"" if i == 0 else f"{a:.2f}%{{width:0}}"}{a+10:.2f}%{{width:{W:.0f}px}}{a+30:.2f}%{{width:{W:.0f}px}}{a+33:.2f}%{{width:0}}100%{{width:0}}}}
@keyframes u{i}{{0%{{transform:none;opacity:{1 if i==0 else 0}}}{"" if i == 0 else f"{a-.01:.2f}%{{opacity:0;transform:none}}{a:.2f}%{{opacity:1;transform:none}}"}{a+10:.2f}%{{transform:translateX({W:.0f}px)}}{a+30:.2f}%{{transform:translateX({W:.0f}px)}}{a+33:.2f}%{{transform:none;opacity:1}}{a+33.3:.2f}%{{opacity:0;transform:none}}100%{{opacity:0}}}}'''
        typed += f'''<clipPath id="k{i}"><rect x="{x0+44}" y="440" height="60" width="{W if i==0 else 0:.0f}" style="animation:t{i} {total}s steps({n}) infinite"/></clipPath>
<text x="{x0+44}" y="484" font-size="41" textLength="{W:.0f}" fill="{HI}" clip-path="url(#k{i})">{r.replace("&","&amp;")}</text>
<rect x="{x0+50}" y="450" width="20" height="42" fill="{G}" opacity="{1 if i==0 else 0}" class="cur" style="animation:u{i} {total}s steps({n}) infinite"/>'''
    name = lambda extra="": f'<text class="n" x="{x0}" y="222" textLength="642" {extra}>MACIEJ</text><text class="n" x="{x0}" y="396" textLength="966" {extra}>WASZYŃSKI</text>'
    return head(w, h, "Maciej Waszyński, cybersecurity. Ones and zeros fall behind the name.", css) + f'''<defs>
<clipPath id="nm">{name()}</clipPath>
<linearGradient id="v" x1="0" x2="1"><stop offset="0" stop-color="{BG}" stop-opacity=".9"/><stop offset=".72" stop-color="{BG}" stop-opacity=".66"/><stop offset="1" stop-color="{BG}" stop-opacity="0"/></linearGradient>
<pattern id="sl" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1.4" fill="#000" opacity=".32"/></pattern>
<clipPath id="r"><rect width="{w}" height="{h}" rx="14"/></clipPath></defs>
<g clip-path="url(#r)"><rect width="{w}" height="{h}" fill="{BG}"/><g>{back}</g><rect width="{w}" height="{h}" fill="url(#v)"/>
<g class="a" fill="{RED}" opacity="0">{name()}</g><g class="b" fill="#38c8ff" opacity="0">{name()}</g>
<g clip-path="url(#nm)"><rect width="{w}" height="{h}" fill="#0fa354"/>{front}</g>
<text x="{x0}" y="484" font-size="41" fill="{G}">&gt;</text>{typed}
<rect width="{w}" height="{h}" fill="url(#sl)"/></g></svg>'''

def card(slug, title, status, done, steps, scene, css, label):
    w, h = 800, 470
    seg = "".join(f'<rect x="{40+i*(720/steps):.1f}" y="432" width="{720/steps-6:.1f}" height="10" fill="{G if i in done else "#12301f"}"/>' for i in range(steps))
    svg = head(w, h, label, css) + f'''<defs><pattern id="sl" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1.4" fill="#000" opacity=".28"/></pattern></defs>
<rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="14" fill="{BG}" stroke="#14613a" stroke-width="3"/>
<text x="40" y="70" font-size="40" fill="{HI}" style="font-weight:800">{title}</text>{scene}
<text x="40" y="412" font-size="27" fill="{G}">{status}</text>{seg}
<rect width="{w}" height="{h}" rx="14" fill="url(#sl)"/></svg>'''
    open(f"{out}/{slug}.svg", "w").write(svg)

def box(x, y, w, h, t, col=G, cls="", fs=27):
    return f'<g class="{cls}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#06140d" stroke="{col}" stroke-width="3"/><text x="{x+w/2}" y="{y+h/2+fs*.35}" font-size="{fs}" text-anchor="middle" fill="{col}">{t}</text></g>'

def cards():
    # 1. Two signals that look the same, one of them an attack
    rng = random.Random(3); pts = []; y = 0
    for i in range(61):
        spike = 62 if 30 <= i <= 44 else 0
        pts.append((40 + i * 8.4, -spike - rng.uniform(0, 16)))
    poly = lambda oy: " ".join(f"{x:.0f},{oy+dy:.0f}" for x, dy in pts)
    card("noc-triage", "ATTACK OR OUTAGE?", "LAB BUILT / DETECTION NEXT", {}, 0, f'''
<polyline class="d" points="{poly(210)}" fill="none" stroke="{G}" stroke-width="4"/><polyline class="d" points="{poly(330)}" fill="none" stroke="{G}" stroke-width="4"/>
{box(590,145,170,60,"OUTAGE","#ffc44d","v")}{box(590,265,170,60,"ATTACK",RED,"v")}''',
      ".d{stroke-dasharray:1100;animation:d 8s linear infinite}@keyframes d{0%{stroke-dashoffset:1100}55%,100%{stroke-dashoffset:0}}.v{animation:v 8s steps(1) infinite}@keyframes v{0%{opacity:0}58%,100%{opacity:1}}",
      "Attack or outage: two identical signals, one is an outage and one is an attack")
    # 2. A visitor is moved from the real shop to the decoy
    card("decoys", "SHAPE-SHIFTING DECOYS", "3 OF 6 STEPS BUILT", {0,1,2}, 6, f'''
<path d="M190 235H330L560 160M330 235L560 315" fill="none" stroke="#14613a" stroke-width="4"/>
{box(40,203,150,64,"VISITOR")}{box(560,128,200,64,"REAL SHOP")}{box(560,283,200,64,"DECOY",RED)}
<rect x="318" y="223" width="24" height="24" fill="{G}" transform="rotate(45 330 235)"/>
<circle r="10" fill="{HI}" class="p1" opacity="0"/><circle r="10" fill="{HI}" class="p2" opacity="0"/><circle r="11" fill="{RED}" class="p3" opacity="0"/>''',
      ".p1{animation:p 6s linear infinite}.p2{animation:p 6s linear 1.4s infinite}.p3{animation:q 6s linear 2.8s infinite}"
      "@keyframes p{0%{transform:translate(190px,235px);opacity:0}2%{opacity:1}14%{transform:translate(330px,235px)}38%{transform:translate(556px,161px);opacity:1}39%,100%{transform:translate(556px,161px);opacity:0}}"
      "@keyframes q{0%{transform:translate(190px,235px);opacity:0}2%{opacity:1}14%{transform:translate(330px,235px)}38%{transform:translate(556px,314px);opacity:1}39%,100%{transform:translate(556px,314px);opacity:0}}.p1,.p2,.p3{animation-fill-mode:both}",
      "Shape-shifting decoys: normal visitors reach the real shop, a suspicious one is moved to a decoy")
    # 3. A stolen key spreads until one link is cut
    N = [(95,235),(270,150),(270,320),(455,150),(455,320),(630,120),(700,235),(630,345)]
    E = [(0,1,0),(0,2,0),(1,3,1),(2,4,1),(3,5,2),(3,6,2),(4,7,2)]
    s = "".join(f'<path d="M{N[a][0]} {N[a][1]}L{N[b][0]} {N[b][1]}" stroke="#14613a" stroke-width="4"/>' for a,b,_ in E)
    s += "".join(f'<path class="e{d}{" cut" if (a,b)==(1,3) else ""}" d="M{N[a][0]} {N[a][1]}L{N[b][0]} {N[b][1]}" stroke="{RED}" stroke-width="5"/>' for a,b,d in E if (a,b) not in((2,4),(4,7)))
    lvl = {0:"k0",1:"k1",2:"k1",3:"k2",5:"k3",6:"k3"}
    for i,(x,y) in enumerate(N):
        s += f'<circle cx="{x}" cy="{y}" r="24" fill="#06140d" stroke="{G}" stroke-width="4"/>'
        if i in lvl: s += f'<circle class="{lvl[i]}" cx="{x}" cy="{y}" r="24" fill="{RED}"/>'
    s += f'<g class="x"><path d="M345 133l36 34m0-34l-36 34" stroke="{HI}" stroke-width="7"/><text x="363" y="112" font-size="26" fill="{HI}" text-anchor="middle">CUT</text></g>'
    on = lambda name,a,off: f"@keyframes {name}{{0%,{a}%{{opacity:0}}{a+5}%{{opacity:1}}{off}%{{opacity:1}}{off+3}%,100%{{opacity:0}}}}"
    card("breach", "CLOUD BREACH SIMULATOR", "4 OF 6 STEPS BUILT", {0,1,2,3}, 6, s,
      on("k1",10,95)+on("k2",24,58)+on("k3",38,58)+on("xx",54,95)+"".join(f".{a}{{animation:{b} 9s linear infinite}}" for a,b in (("k1","k1"),("k2","k2"),("k3","k3"),("e0","k1"),("e1","k2"),("e2","k3"),("x","xx"))),
      "Cloud breach simulator: a stolen key spreads through accounts until one link is cut")
    # 4. Timing of two secrets drifts apart
    import math
    bars = ""
    for i in range(36):
        x = 40 + i * 20
        a, b = math.exp(-((i-13)/4.2)**2), math.exp(-((i-22)/4.2)**2)
        bars += f'<rect class="h" x="{x}" y="{345-a*190:.0f}" width="13" height="{a*190:.0f}" fill="{G}" opacity=".85"/><rect class="h r" x="{x}" y="{345-b*160:.0f}" width="13" height="{b*160:.0f}" fill="{RED}" opacity=".7"/>'
    card("post-quantum", "POST-QUANTUM LEAKS", "4 OF 8 STEPS BUILT", {0,1,2,4}, 8, bars + f'<path d="M40 347H756" stroke="#14613a" stroke-width="4"/><text x="760" y="135" font-size="25" fill="{RED}" text-anchor="end">SECRET BIT = 1</text><text x="40" y="135" font-size="25" fill="{G}">SECRET BIT = 0</text>',
      ".h{animation:h 7s ease-out infinite;transform-origin:0 345px}.r{animation-delay:.5s}@keyframes h{0%{transform:scaleY(.02)}35%,92%{transform:scaleY(1)}100%{transform:scaleY(.02)}}",
      "Post-quantum leaks: decryption times differ depending on a secret bit")

def button(slug, t):
    w = 48 + len(t) * 21
    open(f"{out}/{slug}.svg", "w").write(head(w, 72, t, "") + f'<rect x="2" y="2" width="{w-4}" height="68" rx="8" fill="{BG}" stroke="{G}" stroke-width="3"/><text x="{w/2}" y="48" font-size="35" text-anchor="middle" fill="{G}">{t}</text></svg>')

button("linkedin", "LinkedIn"); button("email", "Email")
open(f"{out}/banner.svg", "w").write(banner()); cards()
