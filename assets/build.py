"""Draws the animated pictures on the profile page. Run: python3 build.py FONT_DIR OUT_DIR"""
import base64, math, random, sys

fonts, out = sys.argv[1], sys.argv[2]
BG, EDGE, WIRE, TEXT, SOFT = "#0e151d", "#253341", "#3a4d5f", "#e8eef4", "#9db0c1"
BLUE, RED, AMBER = "#63b3d9", "#e2685f", "#dba656"
LINE = "#6f8ea6"        # drawn on the page itself, so it has to work on white and on black


def font(family, weight, name, extra=""):
    data = base64.b64encode(open(f"{fonts}/{name}.woff2", "rb").read()).decode()
    return f"@font-face{{font-family:{family};font-weight:{weight};src:url(data:font/woff2;base64,{data});{extra}}}"


INTER = font("I", 400, "Inter-400") + font("I", 600, "Inter-600") + font("I", 600, "Inter-600-ext", "unicode-range:U+144")
MONO = font("M", 500, "Medium")


class Picture:
    """An SVG with its animations. What is drawn stays visible when animation is switched off."""

    def __init__(self, w, h, label, faces=INTER):
        self.w, self.h, self.label, self.css, self.body, self.n = w, h, label, faces, [], 0

    def add(self, *parts):
        self.body += parts

    def animate(self, frames, seconds, delay=0, timing="linear"):
        """frames: list of (percent, css). Returns a style attribute."""
        self.n += 1
        steps = "".join(f"{p:.4g}%{{{c}}}" for p, c in frames)
        self.css += f"@keyframes a{self.n}{{{steps}}}"
        return f'style="animation:a{self.n} {seconds}s {timing} {delay:.4g}s infinite both"'

    def show(self, seconds, on, off, fade=3):
        """Visible from `on` to `off` percent."""
        return self.animate([(0, "opacity:0"), (on, "opacity:0"), (on + fade, "opacity:1"),
                             (off, "opacity:1"), (min(off + fade, 100), "opacity:0"), (100, "opacity:0")], seconds)

    def packet(self, points, seconds, delay=0, start=0, end=100, color=BLUE, r=6):
        """A dot that travels along the points between `start` and `end` percent."""
        length = [0]
        for a, b in zip(points, points[1:]):
            length.append(length[-1] + math.dist(a, b))
        at = lambda i: start + (end - start) * length[i] / length[-1]
        pos = lambda p: f"transform:translate({p[0]:.0f}px,{p[1]:.0f}px)"
        frames = [(0, pos(points[0]) + ";opacity:0")]
        if start:
            frames.append((start, pos(points[0]) + ";opacity:0"))
        frames.append((start + .8, "opacity:1"))
        frames += [(at(i), pos(p)) for i, p in enumerate(points) if i]
        frames += [(end - .8, "opacity:1"), (end, "opacity:0")]
        if end < 100:
            frames.append((100, pos(points[-1]) + ";opacity:0"))
        self.add(f'<circle r="{r}" fill="{color}" opacity="0" {self.animate(sorted(frames, key=lambda f: f[0]), seconds, delay)}/>')

    def wire(self, points, color=WIRE, width=3, extra=""):
        self.add(f'<path d="M{"L".join(f"{x:.0f} {y:.0f}" for x, y in points)}" fill="none" stroke="{color}" stroke-width="{width}" {extra}/>')

    def text(self, x, y, s, size=32, color=SOFT, anchor="start", weight=400, extra=""):
        self.add(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}" font-weight="{weight}" {extra}>{s}</text>')

    def panel(self):
        self.add(f'<rect x="1" y="1" width="{self.w-2}" height="{self.h-2}" rx="14" fill="{BG}" stroke="{EDGE}" stroke-width="2"/>')

    def save(self, name):
        open(f"{out}/{name}.svg", "w").write(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" role="img" aria-label="{self.label}">\n'
            f"<style>{self.css}text{{font-family:I,system-ui,sans-serif}}.m{{font-family:M,ui-monospace,monospace;font-weight:500}}"
            f"@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>\n" + "\n".join(self.body) + "\n</svg>\n")


def banner():
    p = Picture(1280, 400, "Maciej Waszyński, cybersecurity. A network where one compromised machine is found and cut off.")
    p.panel()
    N = [(700, 90), (690, 215), (725, 325), (830, 150), (850, 275), (960, 75), (975, 205), (965, 335), (1090, 130), (1105, 265), (1200, 70), (1205, 200), (1195, 330)]
    E = [(0, 3), (1, 3), (1, 4), (2, 4), (3, 5), (3, 6), (4, 6), (4, 7), (5, 8), (6, 8), (6, 9), (7, 9), (8, 10), (8, 11), (9, 11), (9, 12)]
    bad, T = 9, 16
    for a, b in E:
        if bad in (a, b):       # these links are cut once the machine is found
            style = p.animate([(0, "opacity:1"), (46, "opacity:1"), (50, "opacity:.12"), (90, "opacity:.12"), (94, "opacity:1"), (100, "opacity:1")], T)
        else:
            style = ""
        p.wire([N[a], N[b]], extra=style)
    routes = [(0, 3, 5, 8, 10), (1, 4, 6, 8, 11), (2, 4, 7), (10, 8, 6, 3, 1), (11, 8, 5, 3, 0), (7, 4, 6, 3, 5)]
    for i, r in enumerate(routes):
        p.packet([N[k] for k in r], 8, -i * 1.37, 0, 70, r=5)
    p.packet([N[9], N[6], N[4]], T, 0, 26, 38, RED, 6)
    p.packet([N[9], N[11]], T, 0, 34, 41, RED, 6)
    for i, (x, y) in enumerate(N):
        p.add(f'<circle cx="{x}" cy="{y}" r="13" fill="{BG}" stroke="{BLUE}" stroke-width="3"/>')
    x, y = N[bad]
    p.add(f'<circle cx="{x}" cy="{y}" r="13" fill="{RED}" stroke="{RED}" stroke-width="3" {p.show(T, 24, 90)}/>',
          f'<circle cx="{x}" cy="{y}" r="32" fill="none" stroke="{AMBER}" stroke-width="3" stroke-dasharray="9 7" {p.show(T, 44, 90)}/>')
    p.text(64, 178, "Maciej Waszyński", 65, TEXT, weight=600)
    p.text(66, 246, "Incident response, cloud security", 34)
    p.text(66, 292, "and post-quantum cryptography", 34)
    p.save("banner")


def noc_triage():
    p = Picture(1200, 230, "Two systems show the same spike. One is a fault, the other is an attack.")
    p.panel()
    rng, T = random.Random(3), 9
    trace = [(56 + i * 11.6, -(56 if 38 <= i <= 54 else 0) - rng.uniform(0, 11)) for i in range(75)]
    for base, name, color, cy in ((102, "Fault", AMBER, 70), (196, "Attack", RED, 164)):
        p.wire([(56, base + 6), (914, base + 6)], EDGE, 2)
        p.wire([(x, base + dy) for x, dy in trace], BLUE, 3, 'pathLength="100" stroke-dasharray="100" ' + p.animate(
            [(0, "stroke-dashoffset:100"), (50, "stroke-dashoffset:0"), (100, "stroke-dashoffset:0")], T))
        p.add(f"<g {p.show(T, 54, 96)}>", f'<circle cx="966" cy="{cy}" r="9" fill="{color}"/>')
        p.text(992, cy + 12, name, 34, TEXT)
        p.add("</g>")
    p.save("noc-triage")


def decoys():
    p = Picture(1200, 230, "Ordinary visitors reach the real service. A suspicious one is moved to a decoy.")
    p.panel()
    gate, T = (560, 115), 8
    p.wire([(250, 115), gate, (700, 66), (880, 66)])
    p.wire([gate, (700, 164), (880, 164)], extra='stroke-dasharray="8 8"')
    for i in range(3):
        p.packet([(250, 115), gate, (700, 66), (880, 66)], T, i * 1.5 - 8, 0, 40)
    p.packet([(250, 115), gate, (700, 66), (790, 66)], T, 4.6 - 8, 0, 33, RED, 8)
    p.packet([(790, 66), (700, 66), gate, (700, 164), (880, 164)], T, 4.6 - 8, 33, 72, RED, 8)
    p.add(f'<rect x="546" y="101" width="28" height="28" rx="4" fill="{BG}" stroke="{BLUE}" stroke-width="3" transform="rotate(45 560 115)"/>')
    p.text(226, 127, "Visitors", 34, TEXT, "end")
    p.text(906, 78, "Real service", 34, TEXT)
    p.text(906, 176, "Decoy", 34, RED)
    p.save("decoys")


def breach():
    p = Picture(1200, 230, "A stolen key spreads through an account until one permission is removed.")
    p.panel()
    N = [(110, 115), (330, 62), (330, 168), (560, 62), (560, 168), (800, 40), (800, 104), (800, 180), (1040, 62), (1040, 160)]
    E = [(0, 1, 0), (0, 2, 0), (1, 3, 1), (2, 4, None), (3, 5, 2), (3, 6, 2), (4, 7, None), (5, 8, 3), (6, 8, 3), (7, 9, None)]
    T, on, reach = 11, (10, 22, 34, 46), {1: 0, 2: 0, 3: 1, 5: 2, 6: 2, 8: 3}
    off = lambda level: 95 if level == 0 else 64
    for a, b, level in E:
        p.wire([N[a], N[b]])
        if level is not None:
            p.wire([N[a], N[b]], RED, 4, ('opacity="0" ' if level else "") + p.show(T, on[level], off(level)))
    for i, (x, y) in enumerate(N):
        p.add(f'<circle cx="{x}" cy="{y}" r="17" fill="{BG}" stroke="{RED if i == 0 else BLUE}" stroke-width="3"/>')
        if i == 0:
            p.add(f'<circle cx="{x}" cy="{y}" r="17" fill="{RED}"/>')
        elif i in reach:
            p.add(f'<circle cx="{x}" cy="{y}" r="18" fill="{RED}" {"opacity=" + chr(34) + "0" + chr(34) if reach[i] else ""} {p.show(T, on[reach[i]] + 3, off(reach[i]))}/>')
    p.add(f'<g {p.show(T, 60, 95)}><rect x="424" y="36" width="42" height="52" fill="{BG}"/>'
          f'<path d="M430 46l30 32m0-32l-30 32" stroke="{AMBER}" stroke-width="5" stroke-linecap="round"/></g>')
    p.save("breach")


def post_quantum():
    p = Picture(1200, 230, "Decryption takes slightly longer when a secret bit is one, so timing gives the bit away.")
    p.panel()
    curve = lambda c: [(x, 180 - 120 * math.exp(-((x - c) / 78) ** 2)) for x in range(c - 230, c + 231, 10)]
    T = 9
    for c, color, move in ((470, BLUE, ""), (690, AMBER, p.animate(
            [(0, "transform:translateX(-220px)"), (18, "transform:translateX(-220px)"), (52, "transform:none"), (90, "transform:none"), (100, "transform:translateX(-220px)")], T, timing="ease-in-out"))):
        d = "L".join(f"{x} {y:.0f}" for x, y in curve(c))
        p.add(f'<path d="M{d}" fill="{color}" fill-opacity=".16" stroke="{color}" stroke-width="3" {move}/>')
    p.wire([(56, 182), (1144, 182)])
    p.text(56, 70, "Secret bit 0", 34, BLUE)
    p.text(1144, 70, "Secret bit 1", 34, AMBER, "end")
    p.text(1144, 216, "time", 26, SOFT, "end")
    p.save("post-quantum")


# Thin strips between the sections. No background: they sit directly on the page.
def strip_inspect():
    p = Picture(1200, 60, "Traffic passes a checkpoint and one packet is stopped", "")
    p.wire([(0, 30), (1200, 30)], LINE, 1.5, 'opacity=".55"')
    for i in range(7):
        p.packet([(0, 30), (1200, 30)], 14, -i * 2, r=4, color=LINE)
    p.packet([(0, 30), (586, 30)], 14, -1, 0, 49, RED, 5)
    p.add(f'<rect x="588" y="12" width="24" height="36" rx="5" fill="none" stroke="{LINE}" stroke-width="2.5"/>',
          f'<rect x="588" y="12" width="24" height="36" rx="5" fill="{RED}" fill-opacity=".35" stroke="{RED}" stroke-width="2.5" opacity="0" '
          + p.animate([(0, "opacity:0"), (48, "opacity:0"), (50, "opacity:1"), (58, "opacity:0"), (100, "opacity:0")], 14, -1) + "/>")
    p.save("strip-inspect")


def strip_encrypt():
    p = Picture(1200, 60, "Ones and zeros pass a lock and come out encrypted", MONO)
    rng, step, n = random.Random(5), 24, 25
    bits = "".join(rng.choice("01") for _ in range(n))
    code = "".join(rng.choice("0123456789abcdef") for _ in range(n))
    row = lambda s: "".join(f'<tspan x="{i * step + 12}">{c}</tspan>' for i, c in enumerate(s * 2))
    slide = p.animate([(0, f"transform:translateX(-{n * step}px)"), (100, "transform:none")], 40)
    for side, s, x in (("l", bits, 0), ("r", code, 630)):
        p.add(f'<clipPath id="{side}"><rect x="{x}" width="570" height="60"/></clipPath>',
              f'<g clip-path="url(#{side})"><text class="m" y="37" font-size="19" text-anchor="middle" fill="{LINE}" opacity="{.75 if side == "l" else 1}" {slide}>{row(s)}</text>'
              .replace("<text", f'<g transform="translate({x})"><text') + "</g></g>")
    p.add(f'<rect x="586" y="27" width="28" height="22" rx="4" fill="{LINE}"/><path d="M592 27v-6a8 8 0 0 1 16 0v6" fill="none" stroke="{LINE}" stroke-width="3"/>')
    p.save("strip-encrypt")


def strip_monitor():
    p = Picture(1200, 60, "A steady signal with one anomaly, which gets marked", "")
    rng = random.Random(9)
    pts = [(x, 40 - rng.uniform(0, 5) - (26 if 760 <= x <= 784 else 0)) for x in range(0, 1201, 12)]
    p.wire(pts, LINE, 2, 'opacity=".3"')
    p.wire(pts, LINE, 2.5, 'pathLength="100" stroke-dasharray="100" ' + p.animate(
        [(0, "stroke-dashoffset:100"), (75, "stroke-dashoffset:0"), (94, "stroke-dashoffset:0;opacity:1"), (100, "stroke-dashoffset:0;opacity:0")], 12))
    p.add(f'<circle cx="772" cy="13" r="10" fill="none" stroke="{RED}" stroke-width="2.5" {p.show(12, 49, 92)}/>')
    p.save("strip-monitor")


def strip_handshake():
    p = Picture(1200, 60, "Two machines exchange keys and open a secure channel", "")
    T = 10
    p.wire([(40, 30), (1160, 30)], LINE, 1.5, 'opacity=".55" stroke-dasharray="6 8"')
    p.wire([(40, 30), (1160, 30)], BLUE, 3, p.show(T, 58, 92))
    p.packet([(40, 30), (1160, 30)], T, 0, 4, 28, r=5)
    p.packet([(1160, 30), (40, 30)], T, 0, 32, 56, r=5)
    for x in (24, 1176):
        p.add(f'<circle cx="{x}" cy="30" r="13" fill="none" stroke="{LINE}" stroke-width="2.5"/><circle cx="{x}" cy="30" r="6" fill="{BLUE}" {p.show(T, 58, 92)}/>')
    p.save("strip-handshake")


def button(name, label, width):
    p = Picture(width, 72, label)
    p.add(f'<rect x="1.5" y="1.5" width="{width-3}" height="69" rx="12" fill="{BG}" stroke="{EDGE}" stroke-width="3"/>')
    p.text(width / 2, 47, label, 31, TEXT, "middle", 600)
    p.save(name)


for draw in (banner, noc_triage, decoys, breach, post_quantum, strip_inspect, strip_encrypt, strip_monitor, strip_handshake):
    draw()
button("linkedin", "LinkedIn", 200)
button("email", "Email", 150)
