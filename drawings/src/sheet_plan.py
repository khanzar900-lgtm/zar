from geom import *

S = 30.0
OX, OY = 42.0, 23.0


def P(X, Y):
    return (OX + X / S, OY + (7090 - Y) / S)


def R_(s, X0, Y0, X1, Y1, **kw):
    x0, y0 = P(X0, Y1)
    x1, y1 = P(X1, Y0)
    s.rect(x0, y0, x1 - x0, y1 - y0, **kw)


def L_(s, X0, Y0, X1, Y1, **kw):
    a, b = P(X0, Y0)
    c, d = P(X1, Y1)
    s.line(a, b, c, d, **kw)


def plan_sheet():
    s = Svg()
    s.defs.append('''
<pattern id="wood" width="5" height="60" patternUnits="userSpaceOnUse">
 <rect width="5" height="60" fill="#f1e6cf"/><line x1="0" y1="0" x2="0" y2="60" stroke="#d9c7a3" stroke-width="0.12"/>
 <line x1="0" y1="21" x2="5" y2="21" stroke="#dccaa6" stroke-width="0.1"/></pattern>
<pattern id="wood2" width="5" height="60" patternUnits="userSpaceOnUse" patternTransform="translate(2.5 0)">
 <line x1="0" y1="47" x2="5" y2="47" stroke="#dccaa6" stroke-width="0.1"/></pattern>
<pattern id="tile" width="10" height="10" patternUnits="userSpaceOnUse">
 <rect width="10" height="10" fill="#eef2f4"/><path d="M10 0V10H0" fill="none" stroke="#c7d0d6" stroke-width="0.12"/></pattern>
<pattern id="deck" width="40" height="4.7" patternUnits="userSpaceOnUse">
 <rect width="40" height="4.7" fill="#dcc7a6"/><line x1="0" y1="4.7" x2="40" y2="4.7" stroke="#b89d74" stroke-width="0.12"/></pattern>
''')
    frame_tb(s, 'GROUND FLOOR PLAN', '1:30 @ A3', 'A-101   (Sheet 2 of 5)')

    # plinth
    R_(s, -100, 0, 5586, 7090, fill='#f4f4f0', stroke='#8a8a8a', sw=0.18)
    # floors
    R_(s, 456, GL1, 5030, REAR_IN, fill='url(#wood)')
    R_(s, 456, GL1, 5030, REAR_IN, fill='url(#wood2)')
    R_(s, 456, PART_Y1, BATH_X1, REAR_IN, fill='url(#tile)')
    R_(s, 456, 0, 5030, GL0, fill='url(#deck)')
    # rug
    cx, cy = P(3150, 3350)
    s.ellipse(cx, cy, 950 / S, 700 / S, fill='#e9dcc4', stroke='#d6c4a2', sw=0.12)
    # shell below cut (outer face, low zone)
    for a, b in ((0, 128), (5358, 5486)):
        R_(s, a, 0, b, 6990, fill='#d7d7d7', stroke='#9a9a9a', sw=0.1)
    # cut shell
    R_(s, 128, 0, 456, 6990, fill=INK)
    R_(s, 5030, 0, 5358, 6990, fill=INK)
    for y0, y1 in W2_BAYS:
        R_(s, 5030, y0, 5358, y1, fill='#fff', stroke=INK, sw=0.15)
        L_(s, 5194, y0, 5194, y1, w=0.35, c='#4a90b8')
    # rear gable with W1 opening (3100-4300)
    R_(s, 456, REAR_IN, 3100, 6990, fill=INK)
    R_(s, 4300, REAR_IN, 5030, 6990, fill=INK)
    R_(s, 3100, REAR_IN, 4300, 6990, fill='#fff', stroke=INK, sw=0.15)
    L_(s, 3100, 6915, 4300, 6915, w=0.35, c='#4a90b8')
    # partitions
    for (a, b, c, d) in ((456, PART_Y0, 1950, PART_Y1), (2700, PART_Y0, 2800, PART_Y1), (2700, PART_Y1, 2800, REAR_IN)):
        R_(s, a, b, c, d, fill='#5a5a5a')
    # glazing line
    R_(s, 456, GL0, 5030, GL1, fill='#fff')
    for yy in (1195, 1235):
        L_(s, 456, yy, 1922, yy, w=0.15, c='#4a90b8')
        L_(s, 3564, yy, 5030, yy, w=0.15, c='#4a90b8')
    R_(s, 456, 1190, 1922, 1240, fill='#d4e8f4')
    R_(s, 3564, 1190, 5030, 1240, fill='#d4e8f4')
    for mx in (1101, 1922, 3564, 4385):
        R_(s, mx - 30, GL0, mx + 30, GL1, fill=INK)
    # D1 two leaves
    R_(s, 1922, 1170, 2793, 1210, fill='#d4e8f4', stroke=INK, sw=0.15)
    R_(s, 2693, 1220, 3564, 1260, fill='#d4e8f4', stroke=INK, sw=0.15)
    for (x1, x2, yy) in ((2550, 2150, 1080), (2950, 3350, 1080)):
        a, b = P(x1, yy); c, d = P(x2, yy)
        s.line(a, b, c, d, 0.15)
        dirn = 1 if x2 > x1 else -1
        s.poly([(c, d), (c - dirn * 1.2, d - 0.5), (c - dirn * 1.2, d + 0.5)], fill=INK)

    # headroom 2.1 lines
    for xx in (746, 4740):
        L_(s, xx, GL1, xx, REAR_IN, w=0.18, c='#c0392b', dash='0.5 0.6')
    a, b = P(4740, 3000)
    s.vtext(a + 1.4, b, '2.1 m headroom', 1.5, 500, 'middle', '#c0392b')
    a, b = P(746, 2000)
    s.vtext(a - 0.6, b, '2.1 m headroom', 1.5, 500, 'middle', '#c0392b')
    # overhead: ridge + loft edge + blind rail
    L_(s, 2743, 0, 2743, 6990, w=0.15, c='#555', dash='3 1 0.6 1')
    a, b = P(2743, 2150)
    s.vtext(a - 0.8, b, 'RIDGE ABOVE (+4.877)', 1.4, 500, 'middle', '#555')
    L_(s, 2800, PART_Y0, 5030, PART_Y0, w=0.18, c='#555', dash='1.2 0.8')
    L_(s, 456, 150, 5030, 150, w=0.15, c='#8a6d3b', dash='1.2 0.8')

    # ---- furniture ----
    fs = dict(fill='#fff', stroke='#333', sw=0.18)
    # bed (head on bath wall, faces lake)
    R_(s, 470, 2840, 1970, PART_Y0, **fs)
    R_(s, 470, 4720, 1970, PART_Y0, fill='#e8e2d6', stroke='#333', sw=0.15)
    R_(s, 560, 4330, 1170, 4690, **fs)
    R_(s, 1270, 4330, 1880, 4690, **fs)
    L_(s, 470, 4150, 1970, 4150, w=0.15, c='#333')
    L_(s, 470, 4150, 1970, 3650, w=0.12, c='#777')
    L_(s, 520, 2900, 520, 4100, w=0.12, c='#999', dash='0.8 0.6')
    L_(s, 1920, 2900, 1920, 4100, w=0.12, c='#999', dash='0.8 0.6')
    # TV lift cabinet at bed foot
    R_(s, 620, 2470, 1820, 2810, fill='#fff', stroke='#333', sw=0.18)
    L_(s, 720, 2640, 1720, 2640, w=0.5, c='#333')
    a, b = P(1220, 2560); s.text(a, b, 'TV lift cabinet', 1.3, 600, 'middle', '#333')
    # daybed under low side
    R_(s, 4250, 2300, 5030, 4200, **fs)
    for y0 in (2300, 2933, 3566):
        R_(s, 4300, y0 + 30, 4880, y0 + 603, fill='#fff', stroke='#666', sw=0.12)
    R_(s, 4900, 2300, 5030, 4200, fill='#efefef', stroke='#333', sw=0.12)
    # lounge chairs facing lake
    for x0 in (560, 1260):
        R_(s, x0, 1650, x0 + 620, 2300, **fs)
        R_(s, x0, 2170, x0 + 620, 2300, fill='#ececec', stroke='#333', sw=0.12)
        R_(s, x0, 1650, x0 + 90, 2170, fill='#ececec', stroke='#333', sw=0.12)
        R_(s, x0 + 530, 1650, x0 + 620, 2170, fill='#ececec', stroke='#333', sw=0.12)
    # dining for two
    cx, cy = P(4250, 1850)
    s.circle(cx, cy, 375 / S, **fs)
    R_(s, 3600, 1640, 4000, 2060, **fs)
    R_(s, 4500, 1640, 4900, 2060, **fs)
    # kitchen
    R_(s, 2800, 6240, 4950, REAR_IN, **fs)
    R_(s, 2900, 6330, 3400, 6750, fill='#f3f6f7', stroke='#333', sw=0.15, extra='rx="0.6"')
    cx, cy = P(3150, 6730); s.circle(cx, cy, 0.5, fill='#333')
    R_(s, 3580, 6320, 4270, 6760, fill='#fff', stroke='#666', sw=0.12)
    for hx in (3750, 4100):
        cx, cy = P(hx, 6540); s.circle(cx, cy, 4.2, stroke='#333', sw=0.15); s.circle(cx, cy, 2.4, stroke='#999', sw=0.1)
    R_(s, 4350, 6240, 4950, REAR_IN, fill='#f4f4f4', stroke='#333', sw=0.15)
    a, b = P(4650, 6600); s.text(a, b, 'UC', 1.3, 500, 'middle', '#555')
    s.text(a, b + 1.6, 'FRIDGE', 1.3, 500, 'middle', '#555')
    # bath
    R_(s, 500, 6640, 1100, REAR_IN, fill='#f0f0f0', stroke='#333', sw=0.15)
    cx, cy = P(800, 6400); s.ellipse(cx, cy, 190 / S, 260 / S, **fs)
    R_(s, 900, PART_Y1, 1450, 5380, **fs)
    cx, cy = P(1175, 5150); s.ellipse(cx, cy, 200 / S, 150 / S, stroke='#666', sw=0.12)
    R_(s, 1700, 5840, 2700, REAR_IN, fill='#e4eef4', stroke='#333', sw=0.15)
    cx, cy = P(2200, 6340); s.circle(cx, cy, 1.0, stroke='#333', sw=0.15)
    L_(s, 1700, 5840, 1700, REAR_IN, w=0.45, c='#4a90b8')
    L_(s, 1700, 5840, 2150, 5840, w=0.45, c='#4a90b8')
    # D2: hinged inward, leaf parks on side partition
    R_(s, 2660, PART_Y1, 2700, 5690, fill='#fff', stroke=INK, sw=0.15)
    a, b = P(1950, PART_Y1); c, d = P(2700, 5690)
    s.path(f'M{a:.3f},{b:.3f} A{750/S:.3f},{750/S:.3f} 0 0 0 {c:.3f},{d:.3f}', stroke='#555', sw=0.12, extra='stroke-dasharray="0.8 0.5"')
    # ladder (hook-on) to loft
    R_(s, 2860, 4240, 3290, PART_Y0, fill='#fff', stroke='none')
    L_(s, 2880, 4240, 2880, PART_Y0, w=0.25, c='#333')
    L_(s, 3270, 4240, 3270, PART_Y0, w=0.25, c='#333')
    for yy in range(4300, 4840, 110):
        L_(s, 2880, yy, 3270, yy, w=0.12, c='#333')
    # porch
    R_(s, 600, 700, 1800, 1100, fill='#fff', stroke='#333', sw=0.15)
    for xx in range(700, 1800, 150):
        L_(s, xx, 720, xx, 1080, w=0.08, c='#aaa')
    R_(s, 3800, 780, 4700, 1100, fill='#fff', stroke='#333', sw=0.15)
    L_(s, 3800, 940, 4700, 940, w=0.08, c='#aaa')
    # AC indoor unit on loft upstand (above)
    R_(s, 3350, PART_Y0 - 40, 4350, PART_Y0 + 180, fill='none', stroke='#555', sw=0.15, extra='stroke-dasharray="1 0.6"')

    # ---- labels ----
    def room(X, Y, name, sub, w=26):
        x, y = P(X, Y)
        s.rect(x - w / 2, y - 4.2, w, 8.2, fill='#fff', stroke='#333', sw=0.15)
        s.text(x, y - 0.6, name, 2.0, 800, 'middle')
        s.text(x, y + 2.6, sub, 1.45, 400, 'middle', '#444')

    room(3150, 2650, 'LIVING / SLEEPING', '17.3 m²  |  F1', 28)
    room(3900, 5600, 'KITCHENETTE', '4.5 m²  |  F1', 22)
    room(1150, 5800, 'BATH', '4.5 m²  |  F2', 15)
    room(2743, 520, 'PORCH (covered)', '5.6 m²  |  F3', 26)
    a, b = P(3920, 5120)
    s.text(a, b, 'LOFT OVER +2.40  (storage 7.1 m², not counted)', 1.35, 500, 'middle', '#555')
    a, b = P(3850, 4600)
    s.text(a, b, 'AC indoor unit on loft upstand, above', 1.3, 500, 'middle', '#555')
    a, b = P(3075, 4130)
    s.text(a, b, 'hook-on ladder', 1.3, 500, 'middle', '#333')
    a, b = P(1220, 3400)
    s.text(a, b, 'QUEEN BED', 1.5, 700, 'middle', '#555')
    s.text(a, b + 2, 'storage drawers under', 1.3, 400, 'middle', '#777')
    a, b = P(4640, 3250)
    s.vtext(a, b, 'DAYBED / 2nd bed  800 x 1900', 1.35, 600, 'middle', '#555')
    a, b = P(2743, 150)
    s.text(a, b - 0.9, 'shell / hood over  ·  chik-blind rail at +2.40 (dashed)', 1.3, 500, 'middle', '#8a6d3b')
    a, b = P(1200, 900)
    s.text(a, b + 0.5, 'bench', 1.3, 500, 'middle', '#555')
    a, b = P(4250, 940)
    s.text(a, b + 0.5, 'shoe rack', 1.3, 500, 'middle', '#555')

    # tags
    for X, Y, t in ((2743, 1550, 'D1'), (850, 1450, 'FG'), (4700, 1450, 'FG'), (2350, 4640, 'D2'),
                    (1350, 7420, 'V1'), (3700, 7420, 'W1'), (4650, 2185, 'W2'), (2743, 7420, 'V3'), (4850, 450, 'V2')):
        x, y = P(X, Y)
        tag(s, x, y, t)
    x, y = P(2743, 7420); s.text(x, y - 2.4, 'high', 1.2, 400, 'middle', '#666')
    x, y = P(4850, 450); s.text(x, y + 3.2, 'high, in FG', 1.2, 400, 'middle', '#666')
    # revision deltas
    for X, Y, n in ((300, 520, 1), (2400, 7420, 2), (300, 5650, 3), (3075, 4000, 4), (4500, 4550, 5),
                    (1220, 3900, 6), (4300, 7420, 7), (4380, 2185, 9), (2000, 2640, 10)):
        x, y = P(X, Y)
        delta(s, x, y, n)

    # ---- dimensions ----
    yb = OY + 7090 / S
    grid = [0, 414, 1101, 1922, 2743, 3564, 4385, 5072, 5486]
    y1 = yb + 6
    for a, b in zip(grid, grid[1:]):
        dim_h(s, P(a, 0)[0], P(b, 0)[0], y1, f'{b-a:.0f}', ext_from=yb + 0.8, size=1.45)
    dim_h(s, P(0, 0)[0], P(5486, 0)[0], y1 + 8, '5486 (18\'-0")', size=1.9)
    xr = OX + 5586 / S + 6
    chain = [0, PORCH, GL1, PART_Y0, PART_Y1, REAR_IN, 6990]
    for a, b in zip(chain, chain[1:]):
        dim_v(s, xr, P(0, a)[1], P(0, b)[1], f'{b-a:.0f}', ext_from=OX + 5586 / S + 0.8, size=1.45)
    dim_v(s, xr + 8, P(0, 0)[1], P(0, 6990)[1], '6990 (22\'-11")', size=1.9)
    s.text(OX + 2, yb + 23.5, 'ENTRY FROM DECK / LAKE SIDE', 1.8, 700)

    # section markers
    yX = P(0, 3800)[1]
    s.line(OX - 10, yX, OX + 5586 / S + 22, yX, 0.15, '#333', dash='3 1 0.6 1')
    for xm in (OX - 13, OX + 5586 / S + 25):
        s.circle(xm, yX, 2.6, fill='#fff', stroke=INK, sw=0.25)
        s.poly([(xm - 2.6, yX), (xm + 2.6, yX), (xm, yX - 5.2)], fill=INK)
        s.circle(xm, yX, 2.6, fill='#fff', stroke=INK, sw=0.25)
        s.text(xm, yX + 0.8, 'X', 2.1, 800, 'middle')
    xY = P(3040, 0)[0]
    s.line(xY, OY - 5, xY, yb + 14, 0.15, '#333', dash='3 1 0.6 1')
    for ym in (OY - 7.5, yb + 17):
        s.poly([(xY, ym - 2.6), (xY, ym + 2.6), (xY - 5.2, ym)], fill=INK)
        s.circle(xY, ym, 2.6, fill='#fff', stroke=INK, sw=0.25)
        s.text(xY, ym + 0.8, 'Y', 2.1, 800, 'middle')

    # ---- right panel ----
    x = 262
    heading(s, x, 22, 'LEGEND')
    leg = [('#141414', 'Arch shell cut at +1.20 (LGSF + insulation)'),
           ('#5a5a5a', 'LGSF partition, 89 stud + boards'),
           ('#d7d7d7', 'Shell below cut, outside (low zone)'),
           ('#d4e8f4', 'Glazing / sliding door'),
           ('url(#wood)', 'F1 engineered wood flooring'),
           ('url(#tile)', 'F2 anti-skid vitrified tile 300×300'),
           ('url(#deck)', 'F3 WPC decking, porch (falls 1:80 out)')]
    y = 26
    for f, t in leg:
        s.rect(x, y, 7, 2.6, fill=f, stroke='#666', sw=0.1)
        s.text(x + 9, y + 2.0, t, 1.65)
        y += 3.6
    for dash, col, t in (('1.2 0.8', '#555', 'Above cut: loft edge (+2.40), ridge, AC unit'),
                         ('0.5 0.6', '#c0392b', 'Line of 2.1 m headroom')):
        s.line(x, y + 1.3, x + 7, y + 1.3, 0.2, col, dash=dash)
        s.text(x + 9, y + 2.0, t, 1.65)
        y += 3.6
    delta(s, x + 3.5, y + 1.6, 'n', 3.4)
    s.text(x + 9, y + 2.0, 'R1 design change — see list below', 1.65)

    y += 10
    heading(s, x, y, 'AREA STATEMENT')
    y = lines(s, x, y + 4, ['Shell footprint ........... 412.8 sq ft (38.3 m²)',
                            'Enclosed built-up ....... 344.0 sq ft (32.0 m²)',
                            'Carpet area ................ 283.5 sq ft (26.3 m²)',
                            'At ≥ 2.1 m headroom .. 240 sq ft (22.3 m²)',
                            'Covered porch ........... 5.6 m² (open, not counted)',
                            'Storage loft +2.40 ...... 7.1 m² (not counted)'], 1.7)
    y += 5
    heading(s, x, y, 'PLAN NOTES')
    y = lines(s, x, y + 4, ['1. Plan cut at +1.20 above FFL. The arch walls slope',
                            '   inward above this level (black band = shell at cut).',
                            '2. All dimensions in mm. Do not scale.',
                            '3. Furniture indicative; deck / jetty by others.',
                            '4. Doors, windows, finishes: see A-102.',
                            '5. Frames @ 582.5: 2 bays form the porch, 10 enclosed.'], 1.7)
    y += 5
    heading(s, x, y, 'R1 CHANGES ON THIS SHEET')
    y = lines(s, x, y + 4, ['1  Shell extended 1165 (2 frames): covered porch,',
                            '    glazing recessed into shade.',
                            '2  High vents V2 (front) + V3 (rear apex): stack vent.',
                            '3  Bath 3.2 → 4.5 m²: WC + basin out of door swing,',
                            '    shower moved to the >3 m headroom zone.',
                            '4  Hook-on ladder gives access to the loft.',
                            '5  AC indoor unit on loft upstand; outdoor unit at',
                            '    ground level on a pad (was high on the gable).',
                            '6  Bed faces the lake; daybed = 2nd bed.',
                            '7  W1 widened to 1200 for cross-ventilation.',
                            '9  Side windows W2 (3 nos) in the shell over the daybed.',
                            '10 TV lift cabinet at the bed foot; keeps lake view.'], 1.7, 2.45)
    return s.render()
