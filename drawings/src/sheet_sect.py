from geom import *
from sheet_elev import ttl, ground

CUTY = 3040.0  # section Y-Y cut position (X)


def sect_sheet():
    s = Svg()
    frame_tb(s, 'SECTIONS', '1:40 / 1:50 @ A3', 'A-301   (Sheet 5 of 5)')

    # ================= SECTION X-X (1:40), at Y=3500 looking to rear =================
    S = 40.0
    ox, fy = 62.0, 196.0

    def p(X, Z):
        return (ox + X / S, fy - Z / S)

    op = profile(R, 90)
    ip = profile(RIN, 90)
    interior = [p(x, z) for x, z in ip]
    s.defs.append('<clipPath id="xxin"><polygon points="' + ' '.join(f'{x:.3f},{y:.3f}' for x, y in interior) + '"/></clipPath>')
    # ground & foundations
    s.rect(ox - 1800 / S, fy + 450 / S, (W + 3600) / S, 700 / S, fill='url(#earth)')
    ground(s, ox - 1800 / S, ox + (W + 1800) / S, fy + 450 / S)
    for X0 in (-100, W - 350):
        s.rect(*p(X0, 0), 450 / S, 450 / S, fill='url(#hatchc)', stroke=INK, sw=0.25)
        s.rect(*p(X0 + 75, -450), 300 / S, 650 / S, fill='url(#hatchc)', stroke=INK, sw=0.2, extra='stroke-dasharray="1 0.5"')
    s.rect(*p(350, 0), (W - 700) / S, 180 / S, fill='url(#hatch)', stroke=INK, sw=0.2)
    s.text(ox + HC / S, fy + 1000 / S, 'foundation: see structural S-101 (revise for 13 frames)', 1.5, 400, 'middle', '#777')
    # interior background (beyond): rear wall + wet-core partition
    g = ['<g clip-path="url(#xxin)">']
    def rr(X0, Z0, X1, Z1, fill, stroke='#666', sw=0.12):
        x0, y0 = p(X0, Z1); x1, y1 = p(X1, Z0)
        g.append(f'<rect x="{x0:.3f}" y="{y0:.3f}" width="{x1-x0:.3f}" height="{y1-y0:.3f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
    rr(0, 0, W, 4900, '#f5eee0', 'none')          # rear gable, wood lining
    rr(0, 0, BATH_X1 + 100, LOFT_SOF, '#e7e3dc')   # bath front partition
    rr(1950, 0, 2700, 2100, '#f4f4f4', INK, 0.2)   # D2
    rr(2800, 0, W, LOFT_SOF, '#f2ebdc', 'none')    # kitchen alcove back wall
    rr(3100, 1050, 4300, 1950, '#c9e1ee', INK, 0.3)  # W1
    rr(2800, 0, 4950, 900, '#ffffff', '#444', 0.18)  # counter
    rr(2800, 860, 4950, 900, '#cfcfcf', '#444', 0.12)
    for xx in (3337, 3875, 4350):
        rr(xx, 0, xx + 1, 860, '#444', 'none')
    rr(0, LOFT_SOF, W, LOFT_TOP, '#b99a6b', '#6b5530', 0.15)  # loft fascia
    rr(2443, 3600, 3043, 4000, '#dfe3e6', INK, 0.25)  # V3
    for zz in range(3670, 4000, 70):
        rr(2443, zz, 3043, zz + 8, '#666', 'none')
    rr(3350, 2450, 4350, 2750, '#ffffff', '#444', 0.18)  # AC IDU
    g.append('</g>')
    s.add(''.join(g))
    # loft guard rail (beyond)
    xl = xi_at(3300)
    s.line(*p(xl, 3300), *p(W - xl, 3300), 0.25, '#6b5530')
    for xx in range(int(xi_at(3300)) + 200, int(W - xi_at(3300)), 600):
        s.line(*p(xx, LOFT_TOP), *p(xx, 3300), 0.15, '#6b5530')
    s.text(*p(3850, 2560), 'AC', 1.4, 700, 'middle', '#444')
    # ladder (beyond)
    for xx in (2880, 3270):
        s.line(*p(xx, 0), *p(xx, LOFT_TOP + 400), 0.25, '#333')
    for zz in range(250, 2500, 250):
        s.line(*p(2880, zz), *p(3270, zz), 0.12, '#333')
    s.text(*p(1150, 1150), 'bath wall beyond', 1.4, 400, 'middle', '#777')
    s.text(*p(2325, 1500), 'D2', 1.5, 700, 'middle', '#555')
    s.text(*p(3700, 1300), 'W1', 1.5, 700, 'middle', '#555')
    s.text(*p(HC, 3050), 'LOFT (storage) +2.40', 2.0, 800, 'middle')
    s.text(*p(4000, 1580), 'KITCHENETTE', 1.8, 800, 'middle')
    s.text(*p(1150, 1900), 'LIVING / SLEEPING', 1.8, 800, 'middle')
    # cut furniture at Y=3500: bed & daybed
    s.rect(*p(470, 550), 1500 / S, 550 / S, fill='url(#hatch)', stroke=INK, sw=0.25)
    s.text(*p(1220, 200), 'bed (cut)', 1.3, 500, 'middle', '#333')
    s.rect(*p(4250, 450), 780 / S, 450 / S, fill='url(#hatch)', stroke=INK, sw=0.25)
    s.rect(*p(4900, 800), 130 / S, 350 / S, fill='url(#hatch)', stroke=INK, sw=0.25)
    s.text(*p(4600, 600), 'daybed', 1.3, 500, 'middle', '#333')
    # floor finish
    s.line(*p(320, 0), *p(W - 320, 0), 0.35, '#8a6d3b')
    # shell cut
    d = 'M' + ' L'.join(f'{x:.3f},{y:.3f}' for x, y in [p(*q) for q in op]) + ' Z M' + ' L'.join(f'{x:.3f},{y:.3f}' for x, y in [p(*q) for q in reversed(ip)]) + ' Z'
    s.path(d, fill=INK, extra='fill-rule="evenodd"')
    # W2 side window cut in right shell (Y=3800 is inside bay 3560-4012)
    wz = [W2_Z[0] + (W2_Z[1] - W2_Z[0]) * i / 12 for i in range(13)]
    wp = [p(W - xo_at(z), z) for z in wz] + [p(W - xi_at(z), z) for z in reversed(wz)]
    s.poly(wp, fill='#c9e1ee', stroke='#fff', sw=0.25)
    s.poly([p(W - (xo_at(z) + xi_at(z)) / 2, z) for z in wz], stroke='#4a90b8', sw=0.35, close=False)
    tag(s, *p(W + 700, 1500), 'W2')
    delta(s, *p(W + 700, 2150), 9, 3.6)
    # vented cavity line inside shell (white hairline)
    cp = profile(R - 40, 90)
    s.poly([p(*q) for q in cp], stroke='#fff', sw=0.12, close=False, extra='stroke-dasharray="0.6 0.5"')
    person(s, *p(HC + 80, 0), 1750 / S)
    # headroom
    x21 = xi_at(2100)
    s.line(*p(x21, 2100), *p(W - x21, 2100), 0.18, '#c0392b', dash='0.6 0.6')
    s.text(*p(HC + 900, 2150), '3994 clear @ 2.1 m', 1.5, 600, 'middle', '#c0392b')
    # levels right
    xr = ox + W / S + 8
    for lv, lab in ((4877, '+4.877 top of roof'), (4498, '+4.498 ceiling apex'), (2400, '+2.400 loft'), (0, '+/-0.000 FFL'), (-450, '-0.450 GL')):
        s.line(ox + (W / 2) / S if lv > 4000 else ox + (W - 320) / S, fy - lv / S, xr, fy - lv / S, 0.1, '#999', dash='0.6 0.6')
        level(s, xr, fy - lv / S, lab, 22)
    dim_h(s, *p(0, 0)[:1], p(W, 0)[0], fy + 1250 / S, "5486 (18'-0\")", ext_from=fy + 470 / S, size=1.8)
    # build-up callouts (left)
    def call(X, Z, ty, rows):
        x, y = p(X, Z)
        s.circle(x, y, 0.45, fill='#fff' if Z > 0 else INK)
        tx = 14
        s.line(x, y, tx + 38, ty, 0.13, '#333')
        lines(s, tx, ty - 1.4 - (len(rows) - 1) * 2.1, rows, 1.5, 2.1)
    zc = 3600; call(xo_at(zc) + 60, zc, 60, ['0.5 standing seam on 25 ventilated', 'battens + membrane + 12 ply deck'])
    zc = 2700; call(xi_at(zc) - 180, zc, 80, ['250 LGSF lattice arch rib', '+ 100 rockwool + reflective foil'])
    zc = 1500; call(xi_at(zc) + 5, zc, 100, ['12 pine / ply wood lining, clear PU'])
    call(130, -200, 205, ['RCC plinth beam 450 x 450'])
    s.circle(*p(xo_at(4600), 4600), 0.5, fill=LIME, stroke=INK, sw=0.1)
    ttl(s, 20, 252, 1, 'SECTION X-X  (looking to rear)', 'Scale 1:40  |  cut 3.80 m from front of shell')
    delta(s, *p(3075, 2000), 4, 3.6)
    delta(s, *p(3850, 2950), 5, 3.6)
    delta(s, *p(2743, 4250), 2, 3.6)

    # ================= SECTION Y-Y (1:50), at X=3040 looking left =================
    S2 = 50.0
    ox2, fy2 = 258.0, 176.0

    def q(Y, Z):
        return (ox2 + Y / S2, fy2 - Z / S2)

    zin, zout = zi(CUTY), zo(CUTY)
    s.rect(ox2 - 1200 / S2, fy2 + 450 / S2, (L + 1500) / S2, 500 / S2, fill="url(#earth)")
    ground(s, ox2 - 1200 / S2, ox2 + (L + 300) / S2, fy2 + 450 / S2)
    s.rect(*q(-0, 0), 7090 / S2, 450 / S2, fill='url(#hatchc)', stroke=INK, sw=0.25)
    # interior beyond
    s.rect(*q(GL1, zin), (REAR_IN - GL1) / S2, zin / S2, fill='#f5eee0')
    s.rect(*q(PART_Y0, LOFT_SOF), (REAR_IN - PART_Y0) / S2, LOFT_SOF / S2, fill='#e7e3dc', stroke='#666', sw=0.12)
    s.text(*q(5900, 1500), 'bath side wall beyond', 1.3, 400, 'middle', '#777')
    # bed beyond
    s.rect(*q(2840, 550), 2000 / S2, 550 / S2, fill='#fff', stroke='#555', sw=0.15)
    s.rect(*q(4790, 1100), 50 / S2, 1100 / S2, fill='#e8e2d6', stroke='#555', sw=0.15)
    s.text(*q(3800, 250), 'bed beyond', 1.3, 400, 'middle', '#777')
    # TV lift cabinet beyond (TV shown raised, dashed)
    s.rect(*q(2470, 750), 340 / S2, 750 / S2, fill='#fff', stroke='#555', sw=0.15)
    s.rect(*q(2600, 1400), 60 / S2, 650 / S2, fill='none', stroke='#555', sw=0.15, extra='stroke-dasharray="0.8 0.5"')
    s.text(*q(2640, 1550), 'TV (raised)', 1.3, 500, 'middle', '#555')
    delta(s, *q(2640, 2000), 10, 3.6)
    # lounge chair beyond
    s.rect(*q(1650, 420), 650 / S2, 420 / S2, fill='#fff', stroke='#555', sw=0.15)
    s.rect(*q(2170, 850), 130 / S2, 850 / S2, fill='#fff', stroke='#555', sw=0.15)
    # porch: deck
    s.line(*q(0, 0), *q(GL0, 0), 0.35, '#8a6d3b')
    # glazing cut
    s.rect(*q(GL0, zin), 100 / S2, zin / S2, fill='#c9e1ee', stroke=INK, sw=0.25)
    for zz in (0, 2400, 3300, 3900):
        s.rect(*q(GL0 - 10, zz + 40), 120 / S2, 80 / S2, fill=INK)
    s.poly([q(GL0 + 100, 3900), q(GL0 - 300, 3350)], stroke='#333', sw=0.15, close=False, extra='stroke-dasharray="0.8 0.5"')
    # floor finish
    s.line(*q(GL1, 0), *q(REAR_IN, 0), 0.35, '#8a6d3b')
    # kitchen counter (cut)
    s.rect(*q(6240, 900), 600 / S2, 900 / S2, fill='url(#hatch)', stroke=INK, sw=0.25)
    # loft (cut) + guard
    s.rect(*q(PART_Y0, LOFT_TOP), (REAR_IN - PART_Y0) / S2, (LOFT_TOP - LOFT_SOF) / S2, fill=INK)
    s.line(*q(PART_Y0 + 30, LOFT_TOP), *q(PART_Y0 + 30, 3300), 0.3, INK)
    s.line(*q(PART_Y0 + 30, 3300), *q(PART_Y0 + 400, 3300), 0.3, INK)
    s.text(*q(5900, 2900), 'LOFT (storage)', 1.8, 800, 'middle')
    # ladder (cut)
    s.line(*q(4240, 0), *q(PART_Y0, LOFT_TOP + 300), 0.5, INK)
    for t in [i / 9 for i in range(1, 9)]:
        yy = 4240 + t * (PART_Y0 - 4240); zz = t * (LOFT_TOP + 300)
        s.line(*q(yy - 80, zz), *q(yy + 80, zz), 0.25, INK)
    # rear gable (cut) with V3 opening
    s.rect(*q(REAR_IN, zin), 150 / S2, (zin - 4000) / S2, fill=INK)
    s.rect(*q(REAR_IN, 3600), 150 / S2, 3600 / S2, fill=INK)
    s.rect(*q(REAR_IN, 4000), 150 / S2, 400 / S2, fill='#dfe3e6', stroke=INK, sw=0.2)
    # shell (cut at X=3040): band along full length
    s.rect(*q(0, zout), L / S2, (zout - zin) / S2, fill=INK)
    s.line(*q(0, zout - 40), *q(L, zout - 40), 0.12, '#fff', dash='0.6 0.5')
    # ODU behind
    s.rect(*q(7140, 300), 250 / S2, 600 / S2, fill='#f2f2f2', stroke='#333', sw=0.15)
    person(s, *q(3300, 0), 1750 / S2)
    s.text(*q(3300, 3000), 'LIVING / SLEEPING', 1.8, 800, 'middle')
    s.text(*q(580, 2900), 'PORCH', 1.8, 800, 'middle')
    s.text(*q(580, 2550), '(covered)', 1.4, 400, 'middle', '#555')
    s.text(*q(5550, 1100), 'KITCHEN', 1.4, 700, 'middle', '#333')
    # chik blind provision
    s.line(*q(120, 2400), *q(120, 300), 0.18, '#8a6d3b', dash='1 0.6')
    s.rect(*q(60, 2480), 120 / S2, 80 / S2, fill='#8a6d3b')
    # stack ventilation arrows
    def arrow(pts, col):
        s.poly([q(*a) for a in pts], stroke=col, sw=0.35, close=False)
        (y1, z1), (y2, z2) = pts[-2], pts[-1]
        a, b = q(y2, z2); c, d = q(y1, z1)
        ang = math.atan2(b - d, a - c)
        s.poly([(a, b), (a - 1.6 * math.cos(ang - 0.4), b - 1.6 * math.sin(ang - 0.4)),
                (a - 1.6 * math.cos(ang + 0.4), b - 1.6 * math.sin(ang + 0.4))], fill=col)
    arrow([(-250, 700), (700, 700), (2000, 900)], '#2f7fb5')
    arrow([(2400, 1700), (2800, 3000), (2200, 3700), (1500, 3650)], ACC)
    arrow([(1500, 3650), (600, 3550), (-150, 3300)], ACC)
    arrow([(4200, 3000), (5400, 3700), (6600, 3800), (7600, 3800)], ACC)
    s.text(*q(-250, 1100), 'cool air in', 1.4, 600, 'start', '#2f7fb5')
    s.text(*q(150, 3150), 'hot air out V2', 1.4, 600, 'start', ACC)
    s.text(*q(7000, 4150), 'out V3', 1.4, 600, 'start', ACC)
    # dims
    chain = [0, PORCH, GL1, PART_Y0, PART_Y1, REAR_IN, L]
    yd = fy2 + 1200 / S2
    for a, b in zip(chain, chain[1:]):
        dim_h(s, q(a, 0)[0], q(b, 0)[0], yd, f'{b-a:.0f}', ext_from=fy2 + 480 / S2, size=1.35)
    dim_h(s, q(0, 0)[0], q(L, 0)[0], yd + 6, "6990 (22'-11\")", size=1.8)
    dim_v(s, q(GL1 + 350, 0)[0], q(0, 0)[1], q(0, zin)[1], f'{zin:.0f}', size=1.4)
    dim_v(s, q(REAR_IN - 250, 0)[0], q(0, 0)[1], q(0, LOFT_SOF)[1], '2250', size=1.4)
    xl2 = ox2 - 20
    for lv, lab in ((zout, f'+{zout/1000:.3f} roof at cut'), (zin, f'+{zin/1000:.3f} ceiling at cut'), (2400, '+2.400 loft'),
                    (0, '+/-0.000 FFL'), (-450, '-0.450 GL')):
        level(s, xl2 - 1, fy2 - lv / S2, lab, 19)
    s.text(ox2 + L / S2 / 2, fy2 - zout / S2 - 2, 'apex +4.877 at ridge (behind the cut, not visible)', 1.4, 400, 'middle', '#777')
    ttl(s, 258, 214, 2, 'SECTION Y-Y', 'Scale 1:50  |  cut 3.04 m from left face, looking left (as marked on A-101)')
    delta(s, *q(1500, 4000), 2, 3.6)
    delta(s, *q(800, 1700), 1, 3.6)
    return s.render()
