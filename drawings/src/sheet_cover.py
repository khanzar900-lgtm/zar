from geom import *

A, B = math.radians(20), math.radians(30)
CA, SA, CB, SB = math.cos(A), math.sin(A), math.cos(B), math.sin(B)
VIEW = (1.0, -CA / CB, SA + CA * SB / CB)
LIGHT = (-0.45, -0.55, 0.70)
_n = math.sqrt(sum(c * c for c in LIGHT)); LIGHT = tuple(c / _n for c in LIGHT)


def proj(X, Y, Z):
    return (X * CA + Y * CB, X * SA - Y * SB - Z)


def shade(base, n):
    nl = sum(a * b for a, b in zip(n, LIGHT))
    k = 0.62 + 0.38 * max(0.0, nl)
    r, g, b = [int(base[i:i + 2], 16) for i in (1, 3, 5)]
    return '#%02x%02x%02x' % tuple(min(255, int(c * k)) for c in (r, g, b))


def cover_sheet():
    s = Svg()
    frame_tb(s, 'COVER & 3D VIEW', 'NTS', 'A-000   (Sheet 1 of 5)')
    s.defs.append('''<linearGradient id="glassg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#c9b18a"/><stop offset="1" stop-color="#a88f68"/></linearGradient>''')

    # ---- title ----
    s.text(18, 31, 'THE ARC', 13.5, 800, ls=-0.3)
    s.text(18, 40, 'LGSF Arch Cabin  -  A-frame hybrid / folded shape', 4.0, 400, fill='#333')
    s.text(18, 46, 'Architectural drawings  ·  Revision R1', 2.9, 400, fill='#666')
    s.rect(18, 47.4, 30, 0.9, fill=LIME)

    # ---- 3D: collect geometry in mm then fit ----
    polys = []  # (pts3d, fill, stroke, sw)
    outer = profile(R, 110)
    inner = profile(RIN, 110)
    # ground pad
    polys.append(([(-1800, -3000, GLV), (7600, -3000, GLV), (7600, 9200, GLV), (-1800, 9200, GLV)], '#eef0ea', 'none', 0))
    # gravel strips
    for x0, x1 in ((-550, -100), (5586, 6036)):
        polys.append(([(x0, 0, GLV), (x1, 0, GLV), (x1, 7540, GLV), (x0, 7540, GLV)], '#dcdcd6', 'none', 0))
    # plinth
    P0, P1, PY = -100, 5586, 7090
    polys.append(([(P0, 0, 0), (P1, 0, 0), (P1, PY, 0), (P0, PY, 0)], '#e2e1dc', '#9a9a9a', 0.12))
    polys.append(([(P0, 0, GLV), (P1, 0, GLV), (P1, 0, 0), (P0, 0, 0)], '#cfcfca', '#9a9a9a', 0.12))
    polys.append(([(P1, 0, GLV), (P1, PY, GLV), (P1, PY, 0), (P1, 0, 0)], '#bdbdb8', '#9a9a9a', 0.12))
    # porch decking
    ins = [(x, z) for x, z in inner if z < 1]
    polys.append(([(320, 0, 1), (5166, 0, 1), (5166, PORCH, 1), (320, PORCH, 1)], '#cdb48d', 'none', 0))
    # glazing plane (interior lining seen through)
    gl = [(x, PORCH, z) for x, z in inner]
    polys.append((gl, 'url(#glassg)', '#222', 0.25))
    GLASS_IDX = len(polys)
    s3 = []
    # mullions / transom / vents on glazing
    for mx in (1101, 1922, 2743, 3564, 4385):
        s3.append(((mx, PORCH, 0), (mx, PORCH, zi(mx)), INK, 0.45))
    xt = xi_at(2400)
    s3.append(((xt, PORCH, 2400), (W - xt, PORCH, 2400), INK, 0.45))
    xv = xi_at(3500)
    s3.append(((max(xv, 1922), PORCH, 3500), (min(W - xv, 3564), PORCH, 3500), INK, 0.3))
    for rx in (700, 1500, 2350, 3150, 3950):
        s3.append(((rx, PORCH, 400), (rx + 250, PORCH, 1500), '#f4efe6', 0.25))
    # hood soffit (inner surface, visible strips)
    for (x1, z1), (x2, z2) in zip(inner, inner[1:]):
        dx, dz = x2 - x1, z2 - z1
        n = (dz, 0.0, -dx)  # inward
        ln = math.hypot(dx, dz); n = (n[0] / ln, 0, n[2] / ln)
        if n[0] * VIEW[0] + n[2] * VIEW[2] > 0:
            polys.append(([(x1, 0, z1), (x2, 0, z2), (x2, PORCH, z2), (x1, PORCH, z1)], shade('#e6cfa6', n), 'none', 0))
    # outer roof strips
    roof = []
    for (x1, z1), (x2, z2) in zip(outer, outer[1:]):
        dx, dz = x2 - x1, z2 - z1
        ln = math.hypot(dx, dz)
        n = (-dz / ln, 0.0, dx / ln)
        if n[0] * VIEW[0] + n[2] * VIEW[2] > 0:
            roof.append(((x1, z1), (x2, z2)))
    rf = [(a[0], 0, a[1]) for a, _ in roof] + [(roof[-1][1][0], 0, roof[-1][1][1]), (roof[-1][1][0], L, roof[-1][1][1])] + [(a[0], L, a[1]) for a, _ in reversed(roof)]
    polys.append((rf, 'url(#roofg)', '#3a434c', 0.15))
    # seams (profile curves at ~500 c/c, visible part only)
    seams = []
    for k in range(0, 15):
        Y = k * L / 14
        seams.append([(a[0], Y, a[1]) for a, _ in roof] + [(roof[-1][1][0], Y, roof[-1][1][1])])
    # front ring
    ring_o = [(x, 0, z) for x, z in outer]
    ring_i = [(x, 0, z) for x, z in reversed(inner)]
    # deck (by others)
    deck = [(1100, -2300, -150), (4400, -2300, -150), (4400, 0, -150), (1100, 0, -150)]
    deck_f = [(1100, -2300, -300), (4400, -2300, -300), (4400, -2300, -150), (1100, -2300, -150)]
    deck_r = [(4400, -2300, -300), (4400, 0, -300), (4400, 0, -150), (4400, -2300, -150)]

    allpts = [proj(*p) for p in [(-1800, -3000, GLV), (7600, -3000, GLV), (7600, 9200, GLV), (-1800, 9200, GLV), (HC, L, 4877)]]
    us = [p[0] for p in allpts]; vs = [p[1] for p in allpts]
    bx0, by0, bx1, by1 = 16, 56, 292, 276
    k = min((bx1 - bx0) / (max(us) - min(us)), (by1 - by0) / (max(vs) - min(vs)))
    ou = bx0 + ((bx1 - bx0) - k * (max(us) - min(us))) / 2 - k * min(us)
    ov = by0 - k * min(vs)

    def T(p):
        u, v = proj(*p)
        return (ou + k * u, ov + k * v)
    g0 = T((roof[0][0][0], L / 2, roof[0][0][1])); g1 = T((W, L / 2, 0))
    s.defs.append(f'<linearGradient id="roofg" gradientUnits="userSpaceOnUse" x1="{g0[0]:.2f}" y1="{g0[1]:.2f}" x2="{g1[0]:.2f}" y2="{g1[1]:.2f}">'
                  '<stop offset="0" stop-color="#7b8793"/><stop offset="0.45" stop-color="#626e7a"/><stop offset="1" stop-color="#45505b"/></linearGradient>')

    # ground pad as soft diamond
    for pts, fill, st, sw in polys[:1]:
        s.poly([T(p) for p in pts], fill=fill, stroke=st, sw=sw)
    # shadow on ground (simple offset of footprint toward +X/+Y)
    sh = [(-100, 0, GLV), (5586, 0, GLV), (5586 + 2600, 2200, GLV), (5586 + 2600, 7090 + 2200, GLV), (2743 + 2600, 7090 + 2200, GLV), (-100, 7090, GLV)]
    s.poly([T(p) for p in sh], fill='#d9dbd3', extra='opacity="0.7"')
    for i, (pts, fill, st, sw) in enumerate(polys[1:], 1):
        s.poly([T(p) for p in pts], fill=fill, stroke=st, sw=sw)
        if i == GLASS_IDX - 1:
            for a, b, c, w in s3:
                x1, y1 = T(a); x2, y2 = T(b)
                s.line(x1, y1, x2, y2, w, c)
    for sm in seams:
        s.poly([T(p) for p in sm], stroke='#c9d0d6', sw=0.12, close=False)
    # side windows W2 on right slope
    wz = [W2_Z[0] + (W2_Z[1] - W2_Z[0]) * i / 10 for i in range(11)]
    for y0, y1 in W2_BAYS:
        pts = [(W - xo_at(z), y0, z) for z in wz] + [(W - xo_at(z), y1, z) for z in reversed(wz)]
        s.poly([T(p) for p in pts], fill='#9fbfd3', stroke='#1d1d1d', sw=0.35)
        a, b = T((W - xo_at(1100), y0 + 80, 1100)); c, d = T((W - xo_at(1900), y0 + 300, 1900))
        s.line(a, b, c, d, 0.25, '#eef5f9')
    # silhouette edge of roof
    s.poly([T((a[0], L, a[1])) for a, _ in roof], stroke='#3a434c', sw=0.2, close=False)
    # front ring (white lattice arch)
    d = 'M' + ' L'.join(f'{T(p)[0]:.3f},{T(p)[1]:.3f}' for p in ring_o) + ' Z M' + ' L'.join(f'{T(p)[0]:.3f},{T(p)[1]:.3f}' for p in ring_i) + ' Z'
    s.path(d, fill='#f6f6f4', stroke='#8d8d8d', sw=0.18, extra='fill-rule="evenodd"')
    zz = []
    N = 30
    for i in range(N + 1):
        t = i / N
        src = outer if i % 2 == 0 else inner
        idx = min(int(t * (len(src) - 1)), len(src) - 1)
        x, z = src[idx]
        zz.append(T((x, 0, z)))
    s.poly(zz, stroke='#b5b5b5', sw=0.15, close=False)
    # chik-blind rail at +2.40 inside hood
    xb = xi_at(2400)
    a, b = T((xb, 120, 2400)); c, d2 = T((W - xb, 120, 2400))
    s.line(a, b, c, d2, 0.25, '#8a6d3b', dash='1 0.6')
    for pts, fill in ((deck, '#c9a77a'), (deck_f, '#a88a60'), (deck_r, '#b39468')):
        s.poly([T(p) for p in pts], fill=fill, stroke='#8a6d3b', sw=0.12)
    # person on deck for scale
    px, py = T((2000, -1300, -150))
    person(s, px, py, 1750 * k * 1.0)
    s.text(150, 272, '3D VIEW - FRONT (LAKE SIDE)   |   indicative, not to scale', 1.9, 400, 'middle', '#777')
    # callouts
    def call(p3, tx, ty, txt):
        x, y = T(p3)
        s.circle(x, y, 0.5, fill=INK)
        s.line(x, y, tx, ty, 0.15, '#333')
        s.text(tx + (0.8 if tx > x else -0.8), ty + 0.6, txt, 1.75, 600, 'start' if tx > x else 'end', '#222')
    call((xi_at(3000), 0, 3000), 64, 112, 'porch: glazing recessed 1165 under the shell')
    call((2000, PORCH, 3300), 112, 72, 'high vents V2 (stack ventilation)')
    call((4800, 5200, 2300), 250, 150, 'standing seam over ventilated cavity')
    call((W - xo_at(1500), 3236, 1500), 228, 190, 'side windows W2 over the daybed')

    # ---- right column ----
    x = 300
    heading(s, x, 22, 'PROJECT DATA', 2.5)
    y = lines(s, x, 26, ["Shell footprint:  18'-0\" x 22'-11\" = 413 sq ft (38.3 m²)",
                         'Enclosed built-up:  344 sq ft (32.0 m²)  +  covered porch',
                         'Carpet area:  284 sq ft (26.3 m²);  240 sq ft (22.3 m²)',
                         '   at ≥ 2.1 m headroom',
                         "Height:  16'-0\" (4877) floor to apex",
                         'Plinth:  450 above ground',
                         'Programme:  living / sleeping + daybed, bath, kitchenette,',
                         '   covered porch, storage loft',
                         'Structure:  13 LGSF lattice arch frames @ 582.5',
                         'Envelope:  curved standing seam, slate grey, ventilated',
                         'Front:  glazed gable recessed 1165 under the shell,',
                         '   sliding door + high-level vents'], 1.65, 2.4)
    heading(s, x, y + 4, 'DRAWING INDEX', 2.5)
    y = lines(s, x, y + 8, ['A-000   Cover & 3D view', 'A-101   Ground floor plan', 'A-102   Roof plan & schedules',
                            'A-201   Elevations', 'A-301   Sections X-X & Y-Y', '',
                            'Structural set (separate): S-101 to S-103', '   — to be revised for 2 added frames'], 1.65, 2.4)
    heading(s, x, y + 4, 'R1 DESIGN CHANGES', 2.5)
    items = [('Covered porch.', 'Shell extended 2 frames (1165); glazing set back', 'under it. Shades upper glass, dry entry.'),
             ('Stack ventilation.', 'Top-hung vents V2 at head of front glazing +', 'louvre V3 at rear apex let hot air out.'),
             ('Bath re-planned (3.2 → 4.5 m²).', 'WC + basin clear of the door;', 'shower moved to the > 3 m headroom zone.'),
             ('Loft access.', 'Hook-on ladder (old set showed none).', ''),
             ('AC.', 'Indoor unit on loft upstand, throws along ridge;', 'outdoor unit on a ground pad, serviceable.'),
             ('Furniture.', 'Bed faces the lake; daybed = 2nd bed; seats', 'at the glazing; dining for two.'),
             ('Kitchen.', 'W1 widened 900 → 1200 for cross-ventilation;', 'counter 2150, sink on the bath wet wall.'),
             ('Roof build-up.', '25 ventilated batten cavity + vented ridge +', 'reflective foil, for Nagpur summer heat.'),
             ('Side windows.', '3 windows W2 in the right-side shell over the', 'daybed: light, side view, cross-ventilation.'),
             ('TV.', '43" TV on a lift in a cabinet at the bed foot;', 'hidden when down, so the lake view stays clear.')]
    y += 8
    for i, (h, a, b) in enumerate(items, 1):
        delta(s, x + 1.8, y - 0.6, i, 3.2)
        s.text(x + 5, y, h, 1.65, 700)
        s.text(x + 5, y + 2.3, a, 1.6, 400, fill='#333')
        if b:
            s.text(x + 5, y + 4.6, b, 1.6, 400, fill='#333')
        y += 7.4 if b else 5.1
    return s.render()
