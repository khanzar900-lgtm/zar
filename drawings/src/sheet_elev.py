from geom import *

S = 50.0


def ttl(s, x, y, n, t, sub):
    s.circle(x, y, 3.0, stroke=INK, sw=0.3)
    s.text(x, y + 1.1, str(n), 2.8, 700, 'middle')
    s.text(x + 5, y + 0.6, t, 2.8, 800)
    s.line(x + 5, y + 1.6, x + 5 + len(t) * 1.95, y + 1.6, 0.25)
    s.text(x + 5, y + 5, sub, 1.6, 400, fill='#666')


def ground(s, x0, x1, y):
    s.line(x0, y, x1, y, 0.35)
    for gx in range(int(x0) + 1, int(x1), 3):
        s.line(gx, y, gx - 0.6, y + 0.9, 0.1, '#999')


def arch_pts(ox, fy, rad, flip=False, n=80):
    return [(ox + ((W - x) if flip else x) / S, fy - z / S) for x, z in profile(rad, n)]


def front_elev(s, ox, fy):
    # plinth
    s.rect(ox - 100 / S, fy, 5686 / S, 450 / S, fill='#dcdcd8', stroke='#777', sw=0.15)
    # glazing seen through hood (in shade)
    ip = arch_pts(ox, fy, RIN)
    s.poly(ip, fill='#cfb68f', stroke='none')
    s.poly(ip, fill='#6f93aa', extra='opacity="0.16"')
    for mx in (1101, 1922, 2743, 3564, 4385):
        s.line(ox + mx / S, fy, ox + mx / S, fy - zi(mx) / S, 0.45, INK)
    xt = xi_at(2400)
    s.line(ox + xt / S, fy - 48, ox + (W - xt) / S, fy - 48, 0.45, INK)
    # V2 top-hung vents (2 panes, 1922-2743 & 2743-3564 at 3300-3900)
    for a, b in ((1922, 2743), (2743, 3564)):
        x0 = ox + max(a, xi_at(3900)) / S; x1 = ox + min(b, W - xi_at(3900)) / S
        y0, y1 = fy - 3900 / S, fy - 3300 / S
        s.line(x0, y1, x1, y1, 0.3, INK)
        s.line(x0, y0, x1, y0, 0.3, INK)
        s.poly([(x0, y1), ((x0 + x1) / 2, y0), (x1, y1)], stroke='#333', sw=0.12, close=False, extra='stroke-dasharray="0.8 0.5"')
    for rx in (700, 1500, 2350, 3150, 3950):
        s.line(ox + rx / S, fy - 500 / S, ox + (rx + 280) / S, fy - 1700 / S, 0.25, '#f4efe6')
    # porch deck edge
    s.line(ox + 320 / S, fy, ox + 5166 / S, fy, 0.3, '#8a6d3b')
    # chik rail
    s.line(ox + xt / S, fy - 48, ox + (W - xt) / S, fy - 48, 0.25, '#8a6d3b', dash='1 0.6')
    # ring (front feature arch)
    op = arch_pts(ox, fy, R)
    d = 'M' + ' L'.join(f'{x:.3f},{y:.3f}' for x, y in op) + ' Z M' + ' L'.join(f'{x:.3f},{y:.3f}' for x, y in reversed(ip)) + ' Z'
    s.path(d, fill='#f6f6f4', stroke=INK, sw=0.3, extra='fill-rule="evenodd"')
    # lattice zigzag
    o2, i2 = profile(R, 30), profile(RIN, 30)
    zz = [(ox + (o2 if k % 2 == 0 else i2)[k][0] / S, fy - (o2 if k % 2 == 0 else i2)[k][1] / S) for k in range(len(o2))]
    s.poly(zz, stroke='#9a9a9a', sw=0.15, close=False)


def rear_elev(s, ox, fy):
    s.rect(ox - 100 / S, fy, 5686 / S, 450 / S, fill='#dcdcd8', stroke='#777', sw=0.15)
    op = arch_pts(ox, fy, R)
    s.defs.append(f'<clipPath id="rearclip"><polygon points="{" ".join(f"{x:.3f},{y:.3f}" for x, y in op)}"/></clipPath>')
    s.poly(op, fill='#5f6a76', stroke=INK, sw=0.3)
    g = [f'<g clip-path="url(#rearclip)">']
    for k in range(1, 11):
        x = ox + k * W / 11 / S
        g.append(f'<line x1="{x:.3f}" y1="{fy-100:.3f}" x2="{x:.3f}" y2="{fy:.3f}" stroke="#8a96a1" stroke-width="0.15"/>')
    g.append('</g>')
    s.add(''.join(g))
    # edge flashing
    ip = profile(R - 70, 80)
    s.poly([(ox + x / S, fy - z / S) for x, z in ip], stroke='#f0f0f0', sw=0.5, close=False)

    def win(Xa, Xb, z0, z1, louvre=False):
        xa, xb = ox + (W - Xb) / S, ox + (W - Xa) / S   # mirrored: seen from behind
        s.rect(xa, fy - z1 / S, xb - xa, (z1 - z0) / S, fill='#c9e1ee' if not louvre else '#dfe3e6', stroke=INK, sw=0.4)
        if louvre:
            for zz in range(int(z0) + 70, int(z1), 70):
                s.line(xa, fy - zz / S, xb, fy - zz / S, 0.15, '#555')
        else:
            s.line((xa + xb) / 2, fy - z1 / S, (xa + xb) / 2, fy - z0 / S, 0.3, INK)
            s.line(xa + 1, fy - z0 / S - 3, xa + 4, fy - z1 / S + 3, 0.2, '#fff')
    win(3100, 4300, 1050, 1950)
    win(1100, 1600, 1950, 2250, True)
    win(2443, 3043, 3600, 4000, True)
    # ODU on pad + pipe
    xa, xb = ox + (W - 5200) / S, ox + (W - 4400) / S
    s.rect(xa - 0.5, fy + 300 / S, xb - xa + 1, 100 / S, fill='#bbb', stroke='#666', sw=0.12)
    s.rect(xa, fy - 300 / S, xb - xa, 600 / S, fill='#f2f2f2', stroke='#333', sw=0.2)
    s.circle(xa + (xb - xa) * 0.4, fy, 4.2, stroke='#555', sw=0.15)
    s.text(xb - 0.8, fy - 3.6, 'ODU', 1.2, 700, 'end', '#555')
    xp = ox + (W - 4600) / S
    s.line(xp, fy - 300 / S, xp, fy - 2600 / S, 0.7, '#e6e6e6')
    s.line(xp, fy - 300 / S, xp, fy - 2600 / S, 0.12, '#555')
    s.text(xp + 1, fy - 2700 / S, 'AC pipe in duct, enters at loft', 1.2, 400, 'start', '#e6e6e6')


def side_elev(s, ox, fy, mirror, windows=False):
    """mirror=False: front at left (right side elevation)."""
    def X(Y):
        return ox + ((L - Y) if mirror else Y) / S
    s.rect(min(X(0), X(7090)), fy, 7090 / S, 450 / S, fill='#dcdcd8', stroke='#777', sw=0.15)
    if mirror:
        s.rect(X(0) - 0.01, fy, 0.01, 0.01)
    gid = 'sideg' + ('m' if mirror else '')
    s.defs.append(f'<linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8793a0"/>'
                  '<stop offset="0.35" stop-color="#6c7884"/><stop offset="1" stop-color="#525d68"/></linearGradient>')
    x0, x1 = min(X(0), X(L)), max(X(0), X(L))
    s.rect(x0, fy - 4877 / S, x1 - x0, 4877 / S, fill=f'url(#{gid})', stroke=INK, sw=0.3)
    for k in range(1, 14):
        xx = X(k * L / 14)
        s.line(xx, fy - 4877 / S, xx, fy, 0.15, '#a3adb6')
    # end flashings
    for Y in (0, L - 60):
        xa = X(Y); xb = X(Y + 60)
        s.rect(min(xa, xb), fy - 4877 / S, abs(xb - xa), 4877 / S, fill='#f4f4f2', stroke='#999', sw=0.1)
    # front ring depth hint: porch line (hidden) dashed
    xg = X(PORCH)
    s.line(xg, fy - 4877 / S + 1, xg, fy, 0.15, '#c8d0d6', dash='1 0.8')
    if windows:
        for i, (y0, y1) in enumerate(W2_BAYS):
            xa, xb = X(y0), X(y1)
            za, zb = fy - W2_Z[1] / S, fy - W2_Z[0] / S
            s.rect(xa, za, xb - xa, zb - za, fill='#c9e1ee', stroke=INK, sw=0.4)
            s.line(xa + 1, zb - 3, xa + 5, za + 3, 0.2, '#fff')
            if i == 1:
                s.poly([(xa, zb), ((xa + xb) / 2, za), (xb, zb)], stroke='#333', sw=0.12, close=False, extra='stroke-dasharray="0.8 0.5"')
        tag(s, X(3236), fy - 2600 / S, 'W2')
        delta(s, X(4400), fy - 1500 / S, 9)
    # ODU beyond rear
    xa, xb = X(7140), X(7440)
    s.rect(min(xa, xb), fy - 300 / S, abs(xb - xa), 600 / S, fill='#f2f2f2', stroke='#333', sw=0.2)
    s.rect(min(xa, xb) - 0.4, fy + 300 / S, abs(xb - xa) + 0.8, 100 / S, fill='#bbb', stroke='#666', sw=0.12)
    s.text(X(PORCH / 2), fy - 4877 / S - 1.5, 'porch', 1.4, 500, 'middle', '#666')


def elev_sheet():
    s = Svg()
    frame_tb(s, 'ELEVATIONS', '1:50 @ A3', 'A-201   (Sheet 4 of 5)')
    # row 1: side elevations
    fy1 = 112.0
    oxL, oxR = 46.0, 198.0
    ground(s, 24, 345, fy1 + 9)
    side_elev(s, oxL, fy1, True)     # left side: front at right
    side_elev(s, oxR, fy1, False, True)    # right side: front at left, W2 windows
    person(s, oxL + 4500 / S, fy1, 35)
    for lv, lab in ((4877, '+4.877'), (0, '+/-0.000 FFL'), (-450, '-0.450 GL')):
        level(s, 14, fy1 - lv / S, lab, 18)
    ttl(s, oxL, fy1 + 18, 3, 'LEFT SIDE ELEVATION', "Scale 1:50  |  length 6990 (22'-11\")  |  front (lake) at right")
    ttl(s, oxR, fy1 + 18, 4, 'RIGHT SIDE ELEVATION', "Scale 1:50  |  length 6990 (22'-11\")  |  front (lake) at left")
    # row 2: front & rear
    fy2 = 240.0
    oxF, oxB = 38.0, 168.0
    ground(s, 24, 290, fy2 + 9)
    front_elev(s, oxF, fy2)
    rear_elev(s, oxB, fy2)
    person(s, 157.5, fy2, 35)
    for lv, lab in ((4877, '+4.877'), (2400, '+2.400'), (0, '+/-0.000 FFL'), (-450, '-0.450 GL')):
        level(s, 14, fy2 - lv / S, lab, 18)
    ttl(s, oxF, fy2 + 18, 1, 'FRONT ELEVATION (LAKE SIDE)', "Scale 1:50  |  width 5486 (18'-0\")  |  glazing recessed 1165")
    ttl(s, oxB, fy2 + 18, 2, 'REAR ELEVATION', "Scale 1:50  |  width 5486 (18'-0\")")
    # tags on elevations
    tag(s, oxF + HC / S, fy2 - 3600 / S, 'V2')
    tag(s, oxF + 1500 / S, fy2 - 1200 / S, 'FG')
    tag(s, oxF + HC / S, fy2 - 1200 / S, 'D1')
    tag(s, oxB + (W - 3700) / S, fy2 - 2300 / S, 'W1')
    tag(s, oxB + (W - 1350) / S, fy2 - 2650 / S, 'V1')
    tag(s, oxB + HC / S, fy2 - 4250 / S, 'V3')
    delta(s, oxF + 300 / S, fy2 - 2900 / S, 1)
    delta(s, oxF + 4200 / S, fy2 - 3600 / S, 2)
    delta(s, oxB + (W - 3700) / S + 7, fy2 - 1500 / S, 7)
    delta(s, oxB + (W - 4800) / S, fy2 - 1100 / S, 5)

    # materials + notes
    x = 352
    heading(s, x, 20, 'MATERIALS')
    mats = [('#5f6a76', 'Standing seam, 0.5 mm Al-Zn/PPGI,', 'slate grey RAL 7015 (to confirm)'),
            ('#f6f6f4', 'Front feature arch, LGSF lattice,', 'painted white'),
            ('#c9e1ee', '6-12-6 low-E DGU in black', 'powder-coated frames'),
            ('#b49c76', 'Interior pine / ply lining', '(seen through glass, in shade)'),
            ('#dcdcd8', 'RCC plinth, 450 high,', 'fair-face / grey plaster'),
            ('#141414', 'Mullions, frames & trims:', 'black (RAL 9005)'),
            ('#dfe3e6', 'Louvres V1 / V3, alu, black,', 'with bird / insect mesh')]
    y = 24
    for c, a, b in mats:
        s.rect(x, y, 6, 4, fill=c, stroke='#666', sw=0.12)
        s.text(x + 8, y + 1.6, a, 1.55)
        s.text(x + 8, y + 3.8, b, 1.55)
        y += 6.6
    heading(s, x, y + 4, 'NOTES')
    lines(s, x, y + 8, ['Human figure 1.75 m for scale.', 'Deck, jetty & landscape by others.',
                        'Colours to be confirmed by client', 'on physical samples.',
                        'Side elevations: dashed line marks', 'the glazing set back behind the', 'porch hood.',
                        'AC outdoor unit at ground level on', 'a pad behind the rear gable.',
                        'Side windows W2 on the right side', 'only; left side stays solid.'], 1.6, 2.35)
    return s.render()
