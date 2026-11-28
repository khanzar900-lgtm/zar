"""Geometry + SVG helpers for The Arc R1 drawing set. All building units in mm."""
import math, html

# ---- arch geometry (from original set: span 5486, R 5707 -> apex 4877) ----
R = 5707.0          # outer radius
RIN = 5387.0        # inner radius (320 shell) -> inner apex 4498, 3994 clear @ 2.1 m
W = 5486.0          # span
HC = W / 2
L = 6990.0          # shell length (12 bays @ 582.5, 13 frames)
PORCH = 1165.0      # 2 bays: covered porch, glazing recessed
GL0, GL1 = 1165.0, 1265.0   # glazing frame zone
REAR_IN = 6840.0    # inner face of rear gable (150 wall)
PART_Y0, PART_Y1 = 4840.0, 4940.0  # wet-core front partition
BATH_X1 = 2700.0    # bath side partition 2700-2800
LOFT_TOP, LOFT_SOF = 2400.0, 2250.0
GLV = -450.0


def zo(x):
    xm = x if x <= HC else W - x
    if xm < 0: return 0.0
    d = R - xm
    return math.sqrt(max(R * R - d * d, 0))


def zi(x):
    xm = x if x <= HC else W - x
    if xm < R - RIN: return 0.0
    d = R - xm
    return math.sqrt(max(RIN * RIN - d * d, 0))


def xi_at(z):  # inner face x (left side) at height z
    return R - math.sqrt(RIN * RIN - z * z)


def xo_at(z):
    return R - math.sqrt(R * R - z * z)


def profile(rad, n=60):
    """(x,z) from left base over apex to right base."""
    pm = math.acos((R - HC) / rad)
    left = [(R - rad * math.cos(pm * i / n), rad * math.sin(pm * i / n)) for i in range(n + 1)]
    right = [(W - x, z) for (x, z) in reversed(left[:-1])]
    return left + right


ACC = '#E0461F'     # revision accent
LIME = '#DDEB00'
INK = '#141414'


def esc(t):
    return html.escape(str(t), quote=False)


class Svg:
    def __init__(self):
        self.e = []
        self.defs = []

    def add(self, s):
        self.e.append(s)

    def line(self, x1, y1, x2, y2, w=0.18, c=INK, dash=None, cap='butt', op=None):
        d = f' stroke-dasharray="{dash}"' if dash else ''
        o = f' stroke-opacity="{op}"' if op else ''
        self.add(f'<line x1="{x1:.3f}" y1="{y1:.3f}" x2="{x2:.3f}" y2="{y2:.3f}" stroke="{c}" stroke-width="{w}" stroke-linecap="{cap}"{d}{o}/>')

    def rect(self, x, y, w, h, fill='none', stroke='none', sw=0.18, extra=''):
        if w < 0: x, w = x + w, -w
        if h < 0: y, h = y + h, -h
        self.add(f'<rect x="{x:.3f}" y="{y:.3f}" width="{w:.3f}" height="{h:.3f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>')

    def poly(self, pts, fill='none', stroke='none', sw=0.18, close=True, extra=''):
        p = ' '.join(f'{x:.3f},{y:.3f}' for x, y in pts)
        tag = 'polygon' if close else 'polyline'
        self.add(f'<{tag} points="{p}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>')

    def path(self, d, fill='none', stroke='none', sw=0.18, extra=''):
        self.add(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>')

    def circle(self, cx, cy, r, fill='none', stroke='none', sw=0.18, extra=''):
        self.add(f'<circle cx="{cx:.3f}" cy="{cy:.3f}" r="{r:.3f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>')

    def ellipse(self, cx, cy, rx, ry, fill='none', stroke='none', sw=0.18, extra=''):
        self.add(f'<ellipse cx="{cx:.3f}" cy="{cy:.3f}" rx="{rx:.3f}" ry="{ry:.3f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>')

    def text(self, x, y, t, size=2.0, weight=400, anchor='start', fill=INK, extra='', ls=None):
        l = f' letter-spacing="{ls}"' if ls is not None else ''
        self.add(f'<text x="{x:.3f}" y="{y:.3f}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" fill="{fill}"{l} {extra}>{esc(t)}</text>')

    def vtext(self, x, y, t, size=2.0, weight=400, anchor='middle', fill=INK):
        self.add(f'<text x="{x:.3f}" y="{y:.3f}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" fill="{fill}" transform="rotate(-90 {x:.3f} {y:.3f})">{esc(t)}</text>')

    def render(self):
        return ('<svg xmlns="http://www.w3.org/2000/svg" width="420mm" height="297mm" viewBox="0 0 420 297" '
                'font-family="Inter, sans-serif">'
                + '<defs>' + ''.join(self.defs) + COMMON_DEFS + '</defs>'
                + '<rect x="0" y="0" width="420" height="297" fill="#fff"/>'
                + ''.join(self.e) + '</svg>')


COMMON_DEFS = '''
<pattern id="hatch" width="1.2" height="1.2" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
  <rect width="1.2" height="1.2" fill="#fff"/><line x1="0" y1="0" x2="0" y2="1.2" stroke="#666" stroke-width="0.12"/></pattern>
<pattern id="hatchc" width="1.6" height="1.6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
  <rect width="1.6" height="1.6" fill="#e6e6e6"/><line x1="0" y1="0" x2="0" y2="1.6" stroke="#777" stroke-width="0.12"/></pattern>
<pattern id="earth" width="3" height="3" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)">
  <rect width="3" height="3" fill="#fff"/><line x1="0" y1="0" x2="0" y2="3" stroke="#aaa" stroke-width="0.1"/></pattern>
<pattern id="gravel" width="4" height="4" patternUnits="userSpaceOnUse">
  <rect width="4" height="4" fill="#ececea"/><circle cx="1" cy="1" r="0.28" fill="#9a9a9a"/><circle cx="3" cy="2.4" r="0.22" fill="#a8a8a8"/>
  <circle cx="1.8" cy="3.4" r="0.18" fill="#b0b0b0"/><circle cx="3.3" cy="0.4" r="0.15" fill="#aaa"/></pattern>
'''


def dim_h(s, x1, x2, y, label=None, ext_from=None, size=1.7, c='#333'):
    """Horizontal dimension line with architectural ticks."""
    s.line(x1, y, x2, y, 0.13, c)
    for x in (x1, x2):
        s.line(x - 0.7, y + 0.7, x + 0.7, y - 0.7, 0.3, c)
        if ext_from is not None:
            s.line(x, ext_from, x, y + (1.2 if y > ext_from else -1.2), 0.1, '#777')
    if label is not None:
        s.text((x1 + x2) / 2, y - 0.8, label, size, 400, 'middle', c)


def dim_v(s, x, y1, y2, label=None, ext_from=None, size=1.7, c='#333'):
    s.line(x, y1, x, y2, 0.13, c)
    for y in (y1, y2):
        s.line(x - 0.7, y + 0.7, x + 0.7, y - 0.7, 0.3, c)
        if ext_from is not None:
            s.line(ext_from, y, x + (1.2 if x > ext_from else -1.2), y, 0.1, '#777')
    if label is not None:
        s.vtext(x - 0.8, (y1 + y2) / 2, label, size, 400, 'middle', c)


def level(s, x, y, label, length=14, side='left'):
    """Level marker: line + open triangle, label above the line."""
    x2 = x + length if side == 'left' else x - length
    s.line(x, y, x2, y, 0.15)
    tx = x2 - 1.2 if side == 'left' else x2 + 1.2
    s.poly([(tx - 1, y - 1.4), (tx + 1, y - 1.4), (tx, y)], fill='#fff', stroke=INK, sw=0.15)
    s.text(x + (0.5 if side == 'left' else -0.5), y - 0.9, label, 1.75, 500, 'start' if side == 'left' else 'end')


def person(s, x, yb, h):
    """Human silhouette, h = height on paper (mm)."""
    k = h / 1750.0
    hd = 230 * k
    s.circle(x, yb - h + hd / 2, hd / 2, fill='#4a4a4a')
    s.rect(x - 210 * k, yb - h + hd + 40 * k, 420 * k, 620 * k, fill='#4a4a4a')
    s.rect(x - 160 * k, yb - h + hd + 600 * k, 140 * k, h - hd - 600 * k, fill='#4a4a4a')
    s.rect(x + 20 * k, yb - h + hd + 600 * k, 140 * k, h - hd - 600 * k, fill='#4a4a4a')


def tag(s, x, y, t, w=6.0, h=3.2):
    s.ellipse(x, y, w / 2, h / 2, fill='#fff', stroke=INK, sw=0.18)
    s.text(x, y + 0.62, t, 1.7, 700, 'middle')


def delta(s, x, y, n, size=4.2):
    h = size * 0.87
    s.poly([(x, y - h * 0.62), (x + size / 2, y + h * 0.38), (x - size / 2, y + h * 0.38)], fill='#fff', stroke=ACC, sw=0.3)
    s.text(x, y + h * 0.27, str(n), size * 0.42, 800, 'middle', ACC)


def heading(s, x, y, t, size=2.6):
    s.text(x, y, t, size, 800)


def lines(s, x, y, rows, size=1.75, lh=2.55, weight=400, fill='#222'):
    for i, r in enumerate(rows):
        s.text(x, y + i * lh, r, size, weight, 'start', fill)
    return y + len(rows) * lh


def table(s, x, y, cols, header, rows, rh=3.4, size=1.6):
    """cols: list of widths."""
    tw = sum(cols)
    s.rect(x, y, tw, rh, fill=INK)
    cx = x
    for wcol, htxt in zip(cols, header):
        s.text(cx + 1, y + rh * 0.68, htxt, size * 0.92, 700, 'start', '#fff')
        cx += wcol
    yy = y + rh
    for r in rows:
        cx = x
        for i, (wcol, cell) in enumerate(zip(cols, r)):
            s.text(cx + 1, yy + rh * 0.68, cell, size, 700 if i == 0 else 400, 'start',
                   ACC if (i == 0 and str(cell).endswith('*')) else '#222')
            cx += wcol
        yy += rh
        s.line(x, yy, x + tw, yy, 0.12, '#888')
    return yy


def frame_tb(s, drawing, scale, sheet):
    s.rect(10, 7, 400, 283, stroke=INK, sw=0.35)
    x0, y0, w = 302.0, 222.0, 108.0
    s.rect(x0, y0, w, 68, fill='#fff', stroke=INK, sw=0.35)
    s.rect(x0, y0, w, 16, fill=INK)
    # logo
    q = 3.0
    lx, ly = x0 + 3.5, y0 + 3.2
    s.rect(lx, ly, q, q, fill='#fff')
    s.rect(lx, ly + q + 0.8, q, q, fill='#fff')
    s.rect(lx + q + 0.8, ly + q + 0.8, q, q, fill='#fff')
    cx, cy, r = lx + q + 0.8 + q / 2, ly + q / 2, 1.7
    s.path(f'M{cx},{cy-r} Q{cx},{cy} {cx+r},{cy} Q{cx},{cy} {cx},{cy+r} Q{cx},{cy} {cx-r},{cy} Q{cx},{cy} {cx},{cy-r}Z', fill=LIME)
    s.text(x0 + 15, y0 + 8.4, 'BuildVick', 5.0, 700, fill='#fff', ls=-0.1)
    s.text(x0 + 15, y0 + 12.8, 'by WESTRUCT', 2.0, 700, fill=LIME)
    s.text(x0 + w - 2, y0 + 5, 'WESTRUCT CONSTRUCTIONTECH PVT. LTD', 1.85, 700, 'end', '#fff')
    s.text(x0 + w - 2, y0 + 8.6, 'Light Gauge Steel Framing  |  Nagpur, India', 1.5, 400, 'end', '#ddd')
    s.text(x0 + w - 2, y0 + 12, 'buildvick.com  |  zain@westruct.in', 1.5, 500, 'end', LIME)
    rows = [('PROJECT', 'THE ARC  |  LGSF Arch Cabin (A-frame hybrid)', 600),
            ('CLIENT', '', 400), ('DRAWING', drawing, 800), ('SCALE', scale, 400),
            ('SHEET', sheet, 400), ('REVISION', 'R1  —  design revision', 700),
            ('PREPARED BY', 'Westruct Constructiontech Pvt. Ltd', 400), ('DATE', '28-11-2026', 400)]
    yy = y0 + 16
    for lab, val, wt in rows:
        s.line(x0, yy, x0 + w, yy, 0.13, '#999')
        s.text(x0 + 2, yy + 4.1, lab, 1.4, 500, 'start', '#666')
        if lab == 'CLIENT':
            s.line(x0 + 26, yy + 4.3, x0 + 62, yy + 4.3, 0.13, '#333')
        elif lab == 'REVISION':
            delta(s, x0 + 28, yy + 3.2, 'R1', 3.6)
            s.text(x0 + 31.5, yy + 4.2, 'Design revision R1 — supersedes issue of 28-11-2026', 1.75, 600, 'start', ACC)
        else:
            s.text(x0 + 26, yy + 4.2, val, 2.15 if wt == 800 else 1.85, wt)
        yy += 6.5

# side windows W2: 3 bays on the right side, over the daybed (frames @ 582.5)
W2_BAYS = [(2330 + 65, 2912.5 - 65), (2912.5 + 65, 3495 - 65), (3495 + 65, 4077.5 - 65)]
W2_Z = (900.0, 2100.0)
