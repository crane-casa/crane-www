"""Draws the site's technical figures and writes them into the pages.

    python3 tools/drawings.py

Each figure is written between <!--<name>:start--> and <!--<name>:end--> markers,
so the pages stay plain HTML with no build step. Projection: 2:1 dimetric, the
same as the mark - a point (u, v, z) lands at x = ox + (u - v), y = oy + (u + v)/2 - z.
"""
import math
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent


def f(n):
    return f"{n:.1f}".rstrip("0").rstrip(".")


def pts(points):
    return " ".join(f"{f(x)} {f(y)}" for x, y in points)


def poly(points, closed=True):
    d = "M" + " L".join(f"{f(x)} {f(y)}" for x, y in points)
    return d + (" Z" if closed else "")


# ---------------------------------------------------------------- Fig. 1

CX, W, H, T, GAP, Y0 = 266, 205, 102, 18, 84, 24
VIEW_W = 830
PARTS = [
    ("Pixels", "paint · not in 0.2", True, "", "pixels"),
    ("CDP and MCP", ":9222 · :9223/mcp", False, "g-proto", "ports"),
    ("Accessibility tree", "ARIA · HTML-AAM · accname", False, "g-run", "a11y"),
    ("Event loop", "tasks · microtasks · timers", False, "g-run", "loop"),
    ("Networking", "Fetch · HTTP/2 · WebSockets", False, "g-net", "net"),
    ("Workers and storage", "service workers · IndexedDB", False, "g-net", "store"),
    ("CSS", "cascade · computed style · layout", False, "g-doc", "css"),
    ("DOM and HTML", "nodes · events · parser", False, "g-doc", "dom"),
    ("V8 16.0", "JavaScript · ICU · Temporal", False, "g-eng", "chip"),
]
N = len(PARTS)


def on_plate(y):
    """Local plate coordinates (u, v in 0..1) to the drawing."""
    return lambda u, v: (CX + W * (u - v), y + H * (u + v))


def ellipse(P, cu, cv, r, start=0.0, end=2 * math.pi, steps=28):
    return [P(cu + r * math.cos(a), cv + r * math.sin(a))
            for a in [start + (end - start) * i / steps for i in range(steps + 1)]]


def glyph(kind, P):
    """Exact line geometry for each part, drawn flat on the visible front of its plate."""
    d = []
    if kind == "pixels":
        for i in range(3):
            for j in range(3):
                u0, v0 = 0.745 + i * 0.078, 0.745 + j * 0.078
                d.append(poly([P(u0, v0), P(u0 + 0.06, v0), P(u0 + 0.06, v0 + 0.06), P(u0, v0 + 0.06)]))
    elif kind == "ports":
        for k in range(4):
            u0 = 0.47 + k * 0.125
            d.append(poly([P(u0, 0.9), P(u0 + 0.085, 0.9), P(u0 + 0.085, 0.975), P(u0, 0.975)]))
            d.append(poly([P(u0 + 0.0425, 0.92), P(u0 + 0.0425, 0.955)], False))
        for k in range(3):
            v0 = 0.52 + k * 0.125
            d.append(poly([P(0.9, v0), P(0.975, v0), P(0.975, v0 + 0.085), P(0.9, v0 + 0.085)]))
    elif kind in ("a11y", "dom"):
        nodes = {"r": (0.765, 0.765), "a": (0.875, 0.79), "b": (0.79, 0.88),
                 "c": (0.955, 0.83), "d": (0.92, 0.93), "e": (0.83, 0.96)}
        edges = [("r", "a"), ("r", "b"), ("a", "c"), ("a", "d"), ("b", "e")]
        if kind == "a11y":
            nodes.pop("d")
            edges = [("r", "a"), ("r", "b"), ("a", "c"), ("b", "e")]
        for a, b in edges:
            d.append(poly([P(*nodes[a]), P(*nodes[b])], False))
        for u, v in nodes.values():
            if kind == "dom":
                s = 0.022
                d.append(poly([P(u - s, v - s), P(u + s, v - s), P(u + s, v + s), P(u - s, v + s)]))
            else:
                d.append(poly(ellipse(P, u, v, 0.02, steps=14)))
    elif kind == "loop":
        d.append(poly(ellipse(P, 0.86, 0.86, 0.095, 0.35, 2 * math.pi - 0.1, 30), False))
        tip = (0.86 + 0.095 * math.cos(0.35), 0.86 + 0.095 * math.sin(0.35))
        d.append(poly([P(tip[0] - 0.035, tip[1] + 0.005), P(*tip), P(tip[0] + 0.004, tip[1] + 0.04)], False))
        for a in (1.6, 2.9, 4.3):
            d.append(poly(ellipse(P, 0.86 + 0.095 * math.cos(a), 0.86 + 0.095 * math.sin(a), 0.014, steps=10)))
    elif kind == "net":
        for v, (a, b) in ((0.915, (0.45, 0.93)), (0.965, (0.93, 0.45))):
            d.append(poly([P(a, v), P(b, v)], False))
            s = 1 if b > a else -1
            d.append(poly([P(b - s * 0.04, v - 0.022), P(b, v), P(b - s * 0.04, v + 0.022)], False))
        for u, (a, b) in ((0.915, (0.45, 0.93)), (0.965, (0.93, 0.45))):
            d.append(poly([P(u, a), P(u, b)], False))
            s = 1 if b > a else -1
            d.append(poly([P(u - 0.022, b - s * 0.04), P(u, b), P(u + 0.022, b - s * 0.04)], False))
    elif kind == "store":
        for k in range(3):
            v0 = 0.75 + k * 0.08
            d.append(poly([P(0.745, v0), P(0.975, v0), P(0.975, v0 + 0.06), P(0.745, v0 + 0.06)]))
            d.append(poly([P(0.82, v0), P(0.82, v0 + 0.06)], False))
    elif kind == "css":
        for k in range(3):
            o = 0.745 + k * 0.05
            d.append(poly([P(o, o), P(o + 0.13, o), P(o + 0.13, o + 0.13), P(o, o + 0.13)]))
    elif kind == "chip":
        for i in range(3):
            for j in range(3):
                u0, v0 = 0.76 + i * 0.07, 0.76 + j * 0.07
                d.append(poly([P(u0, v0), P(u0 + 0.05, v0), P(u0 + 0.05, v0 + 0.05), P(u0, v0 + 0.05)]))
        for k in range(9):
            t = 0.5 + k * 0.055
            d.append(poly([P(t, 0.94), P(t, 0.99)], False))
            d.append(poly([P(0.94, t), P(0.99, t)], False))
    return " ".join(d)


def plate(i, name, sub, absent, group, kind):
    y = Y0 + i * GAP
    P = on_plate(y)
    top = poly([P(0, 0), P(1, 0), P(1, 1), P(0, 1)])
    left = f"M{CX-W} {y+H} L{CX} {y+2*H} L{CX} {y+2*H+T} L{CX-W} {y+H+T} Z"
    right = f"M{CX} {y+2*H} L{CX+W} {y+H} L{CX+W} {y+H+T} L{CX} {y+2*H+T} Z"
    # The hit area stays put while the body lifts, so a hovered plate never slides out from under the pointer.
    hit = f"M{CX} {y} L{CX+W} {y+H} L{CX+W} {y+H+T} L{CX} {y+2*H+T} L{CX-W} {y+H+T} L{CX-W} {y+H} Z"
    n = i + 1
    bx, by = CX + W + 46, y + H
    cls = "plate absent" if absent else f"plate {group}"
    return f'''  <g class="{cls}" data-part="{n}">
    <g class="body"><path class="left" d="{left}"/><path class="left-h" d="{left}"/><path class="right" d="{right}"/><path class="top" d="{top}"/>
    <path class="glyph" d="{glyph(kind, P)}"/>
    <path class="lead" d="M{CX+W} {y+H} H{bx-19}"/><circle class="dot" cx="{CX+W}" cy="{y+H}" r="2.6"/>
    <circle class="bal" cx="{bx}" cy="{by}" r="18"/><text class="bal-n" x="{bx}" y="{by+0.5}">{n}</text></g>
    <path class="hit" d="{hit}"/><circle class="hit" cx="{bx}" cy="{by}" r="22"/>
  </g>'''


def fig1():
    height = Y0 + (N - 1) * GAP + 2 * H + T + 12
    names = ", ".join(f"{i + 1} {name}" for i, (name, *_rest) in enumerate(PARTS))
    out = [f'<svg class="exploded" viewBox="10 0 {CX + W + 46 + 26 - 10} {height}" preserveAspectRatio="xMidYMid meet" role="img" aria-labelledby="fig1-title">',
           f'  <title id="fig1-title">Crane\'s parts pulled apart as nine stacked plates, numbered as in the list beside it ({names}); Pixels, at the top, is drawn as an empty dashed outline because Crane paints nothing.</title>',
           '  <defs><pattern id="hatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line class="hatch-line" x1="0" y1="0" x2="0" y2="6"/></pattern></defs>',
           f'  <path class="axis" d="M{CX} 4 V{height-4}"/>']
    for i in reversed(range(N)):
        out.append(plate(i, *PARTS[i]))
    out.append('</svg>')
    return "\n".join(out)


# ------------------------------------------------------- isometric blocks

def iso(ox, oy):
    return lambda u, v, z=0: (ox + (u - v), oy + (u + v) / 2 - z)


def block(I, u0, v0, a, b, h, cls="blk", z0=0):
    """A cuboid: u in [u0, u0+a], v in [v0, v0+b], z in [z0, z0+h]; returns its three visible faces."""
    top = poly([I(u0, v0, z0 + h), I(u0 + a, v0, z0 + h), I(u0 + a, v0 + b, z0 + h), I(u0, v0 + b, z0 + h)])
    front_l = poly([I(u0, v0 + b, z0 + h), I(u0 + a, v0 + b, z0 + h), I(u0 + a, v0 + b, z0), I(u0, v0 + b, z0)])
    front_r = poly([I(u0 + a, v0, z0 + h), I(u0 + a, v0 + b, z0 + h), I(u0 + a, v0 + b, z0), I(u0 + a, v0, z0)])
    return (f'<g class="{cls}"><path class="fl" d="{front_l}"/><path class="fl-h" d="{front_l}"/>'
            f'<path class="fr" d="{front_r}"/><path class="tp" d="{top}"/></g>')


def balloon(x, y, n, cls=""):
    return (f'<circle class="bal {cls}" cx="{f(x)}" cy="{f(y)}" r="13"/>'
            f'<text class="bal-n" x="{f(x)}" y="{f(y+0.5)}">{n}</text>')


def leader(x1, y1, x2, y2):
    return (f'<circle class="dot" cx="{f(x1)}" cy="{f(y1)}" r="2.4"/>'
            f'<path class="lead" d="M{f(x1)} {f(y1)} L{f(x2)} {f(y2)}"/>')


def label(x, y, text, sub=None, anchor="start"):
    s = f'<text class="name" x="{f(x)}" y="{f(y)}" text-anchor="{anchor}">{text}</text>'
    if sub:
        s += f'<text class="sub" x="{f(x)}" y="{f(y+17)}" text-anchor="{anchor}">{sub}</text>'
    return s


HATCH = '<defs><pattern id="hatch-{id}" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line class="hatch-line" x1="0" y1="0" x2="0" y2="6"/></pattern></defs>'


def figure(fid, w, h, title, body):
    return (f'<svg class="fig" viewBox="0 0 {w} {h}" role="img" aria-labelledby="{fid}-t" data-draw>'
            f'<title id="{fid}-t">{title}</title>{HATCH.format(id=fid)}<g style="--hatch:url(#hatch-{fid})">{body}</g></svg>')


def caption_under(I, u, v, z, text, sub=None):
    x, y = I(u, v, z)
    return label(x, y + 22, text, sub, "middle")



FIGURES = {
    "index.html": {"fig1": fig1},
    "get-started/index.html": {},
    "releases/0.2/index.html": {},
    "releases/0.1/index.html": {},
}
STAMPED = list(FIGURES) + ["404.html"]

if __name__ == "__main__":
    for page, figs in FIGURES.items():
        path = ROOT / page
        html = path.read_text()
        for name, draw in figs.items():
            pattern = re.compile(rf"<!--{name}:start-->.*?<!--{name}:end-->", re.S)
            if not pattern.search(html):
                raise SystemExit(f"{page}: no <!--{name}:start--> marker")
            html = pattern.sub(lambda _m: f"<!--{name}:start-->\n{draw()}\n<!--{name}:end-->", html)
        path.write_text(html)
        print(f"wrote {', '.join(figs)} into {page}")
    # Stamp the stylesheet and script with a content version so browsers never serve a stale copy.
    import hashlib
    version = hashlib.sha1((ROOT / "assets/site.css").read_bytes() + (ROOT / "assets/site.js").read_bytes()).hexdigest()[:8]
    for page in STAMPED:
        path = ROOT / page
        html = re.sub(r"(site\.(?:css|js))\?v=[0-9a-f]+", rf"\1?v={version}", path.read_text())
        path.write_text(html)
    print(f"asset version {version}")
