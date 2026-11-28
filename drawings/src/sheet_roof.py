from geom import *

S = 50.0
OX, OY = 42.0, 30.0   # X=0, Y=7540 at top


def P(X, Y):
    return (OX + X / S, OY + (7540 - Y) / S)


def R_(s, X0, Y0, X1, Y1, **kw):
    x0, y0 = P(X0, Y1); x1, y1 = P(X1, Y0)
    s.rect(x0, y0, x1 - x0, y1 - y0, **kw)


def roof_sheet():
    s = Svg()
    frame_tb(s, 'ROOF PLAN & SCHEDULES', '1:50 @ A3', 'A-102   (Sheet 3 of 5)')
    # gravel strips
    for a, b, c, d in ((-550, 0, -100, 7540), (5586, 0, 6036, 7540), (-100, 7090, 5586, 7540)):
        R_(s, a, b, c, d, fill='url(#gravel)', stroke='#bbb', sw=0.1)
    R_(s, -100, 0, 5586, 7090, fill='#e9e9e5', stroke='#888', sw=0.15)
    # slopes
    R_(s, 0, 0, HC, L, fill='#7e8a96')
    R_(s, HC, 0, W, L, fill='#5f6a76')
    for k in range(0, 15):
        y = k * L / 14
        a, b = P(0, y); c, _ = P(W, y)
        s.line(a, b, c, b, 0.15, '#c9d0d6')
    for y0, y1 in W2_BAYS:
        R_(s, W - xo_at(W2_Z[1]), y0, W - xo_at(W2_Z[0]), y1, fill='#c9e1ee', stroke=INK, sw=0.25)
    a, b = P(W - 200, 3236); s.text(a, b - 0.6, 'W2', 1.5, 800, 'end', '#fff')
    # ridge vent
    R_(s, HC - 60, 0, HC + 60, L, fill='#3f4852')
    a, b = P(HC, 0); _, d = P(HC, L)
    s.line(a, b, a, d, 0.15, '#e5e5e5', dash='0.6 0.6')
    # flashings: front ring & rear edge (white)
    R_(s, 0, 0, W, 60, fill='#f6f6f4', stroke='#999', sw=0.1)
    R_(s, 0, L - 60, W, L, fill='#f6f6f4', stroke='#999', sw=0.1)
    s.rect(*P(0, L), W / S, L / S, stroke=INK, sw=0.35)
    # hidden glazing line below
    for y in (GL0, GL1):
        a, b = P(0, y); c, _ = P(W, y)
        s.line(a, b, c, b, 0.2, '#e8f2f8', dash='1.4 0.8')
    a, b = P(4400, 1215); s.text(a, b + 0.6, 'glazing line below (recessed 1165)', 1.4, 500, 'middle', '#e8f2f8')
    # arrows
    for X, dirn in ((1350, -1), (4150, 1)):
        a, b = P(X, 3700)
        s.line(a - 9, b, a + 9, b, 0.35, '#fff')
        tip = a + 9 * dirn
        s.poly([(tip, b), (tip - dirn * 2, b - 1), (tip - dirn * 2, b + 1)], fill='#fff')
        s.text(a, b - 2, 'DOWN', 1.7, 700, 'middle', '#fff')
    a, b = P(HC, 5600)
    s.vtext(a - 2.2, b, 'APEX / VENTED RIDGE +4.877', 1.5, 700, 'middle', '#fff')
    # ODU on pad
    R_(s, 4350, 7140, 5250, 7480, fill='#fff', stroke='#333', sw=0.15)
    a, b = P(4800, 7310); s.circle(a, b, 2.4, stroke='#333', sw=0.15)
    s.text(a, b - 4.0, 'AC outdoor unit on pad', 1.3, 600, 'middle', '#333')
    # deck by others
    x0, y0 = P(1100, 0); x1, y1 = P(4400, -2300)
    s.rect(x0, y0 + 1, x1 - x0, y1 - y0 - 1, stroke='#8a6d3b', sw=0.18, extra='stroke-dasharray="1 0.6"')
    s.text((x0 + x1) / 2, y0 + 10, 'timber deck (by others)', 1.5, 500, 'middle', '#8a6d3b')
    a, b = P(HC, 0); s.text(a, b + 3.4, 'FRONT - PORCH & GLAZED GABLE (lake side)', 1.7, 700, 'middle')

    # notes with leaders
    def note(X, Y, tx, ty, rows):
        a, b = P(X, Y)
        s.circle(a, b, 0.45, fill=INK)
        s.line(a, b, tx - 1, ty, 0.13, '#333')
        lines(s, tx, ty + 0.6, rows, 1.55, 2.2)
    xr = OX + 6036 / S + 6
    note(4700, 5800, xr, 46, ['0.5 mm standing seam, slate grey,', 'seams base-to-apex @ ~500, machine-', 'curved R 5707, on 25 ventilated battens'])
    note(HC + 40, 4600, xr, 64, ['vented ridge cap (continuous),', 'air exits from the batten cavity'])
    note(5800, 3000, xr, 82, ['gravel drain strip 450 wide', '+ 100 dia perforated pipe', '(roof sheds water to ground)'])
    note(2400, 30, xr, 102, ['front feature arch: LGSF lattice,', 'white; drip edge over porch'])
    note(5000, L - 30, xr, 118, ['rear edge flashing, white PPGI'])
    s.circle(17, 268, 3.2, stroke=INK, sw=0.3)
    s.text(17, 269.2, '1', 3.0, 700, 'middle')
    s.text(23, 268.6, 'ROOF PLAN', 3.0, 800)
    s.line(23, 269.6, 49, 269.6, 0.25)
    s.text(23, 273, 'Scale 1:50', 1.6, 400, fill='#666')
    dim_h(s, P(0, 0)[0], P(W, 0)[0], OY - 6, "5486 (18'-0\")", ext_from=OY + 9, size=1.8)
    dim_v(s, OX - 15, P(0, 0)[1], P(0, L)[1], "6990 (22'-11\")", ext_from=OX - 11.5, size=1.8)

    # ---- schedules ----
    x = 205
    heading(s, x, 20, 'DOOR & WINDOW SCHEDULE')
    yy = table(s, x, 23, [10, 40, 22, 11, 44, 9, 62], ['MARK', 'TYPE', 'SIZE W x H', 'SILL', 'FRAME / GLASS', 'QTY', 'REMARKS'], [
        ['D1', '2-leaf sliding glass door', '1640 × 2400', '0', 'Black PC alu / 6-12-6 DGU tough.', '1', 'Main entry, lockable, insect screen'],
        ['D2*', 'Hinged flush door, inward', '750 × 2100', '0', 'WPC frame + WPC shutter', '1', 'Bath; parks on side wall, clear of WC'],
        ['W1*', 'Sliding window', '1200 × 900', '1050', 'Black PC alu / 5 mm tough.', '1', 'Kitchen, insect mesh (was 900 wide)'],
        ['W2*', 'Side windows set in shell', '450 × 1250 dev.', '900', 'Black PC alu / 6-12-6 DGU', '3', 'Right side, over daybed; middle top-hung'],
        ['V1', 'Louvre ventilator', '500 × 300', '1950', 'Alu / frosted glass', '1', 'Bath, + 150 exhaust fan'],
        ['V2*', 'Top-hung vent panes in FG', '2 × 820 × 600', '3300', 'Black PC alu / 6-12-6 DGU', '2', 'Chain winder; hot-air outlet, front'],
        ['V3*', 'Fixed louvre, bird mesh', '600 × 400', '3600', 'Alu, black', '1', 'Loft, rear apex; hot-air outlet'],
        ['FG', 'Fixed glazing, front gable', '~11.8 m² total', '0', 'MS RHS mullions / 6-12-6 DGU', '1 set', 'Low-E, follows arch, recessed 1165']])
    s.text(x, yy + 3, '* new or changed in R1', 1.4, 500, 'start', ACC)
    y2 = yy + 11
    heading(s, x, y2, 'ROOM FINISH SCHEDULE')
    yy = table(s, x, y2 + 3, [26, 50, 60, 62], ['ROOM', 'FLOOR', 'WALLS / CURVED LINING', 'CEILING'], [
        ['Living / Sleeping', 'F1 engineered wood 12 mm', 'Pine / ply wood lining, clear PU', 'Curved wood lining to apex'],
        ['Kitchenette', 'F1 engineered wood 12 mm', 'Wood lining; tile splash 600 high', 'Ply soffit under loft, +2.25'],
        ['Bath', 'F2 anti-skid tile 300×300', 'Cement board + tiles to 2100', 'MR cement board, painted, +2.25'],
        ['Porch*', 'F3 WPC decking, falls 1:80 out', 'Curved wood lining (soffit)', 'Curved wood lining, sealed'],
        ['Loft (storage)', '18 mm BWP ply, sealed', 'Wood lining', 'Curved wood lining'],
        ['Exterior', 'Plinth: plaster / fair-face', 'Standing seam, slate grey', 'Front: exposed arch, white']])
    y3 = yy + 9
    heading(s, x, y3, 'COUNTERS, FIXTURES & SERVICES')
    yy = table(s, x, y3 + 3, [26, 172], ['ITEM', 'SPECIFICATION (indicative - client to confirm)'], [
        ['Kitchen counter*', '2150 × 600, quartz/granite top on WPC base units; SS sink next to bath wet wall, 2-burner hob, UC fridge'],
        ['Bath*', 'Wall-hung WC + concealed cistern on rear gable; wall-hung basin on front partition; 1000×1000 shower, glass screen'],
        ['Furniture*', 'Queen bed with drawers; daybed 800 × 1900 (2nd bed); 2 lounge chairs; 700 dia table + 2 chairs'],
        ['TV*', '43" TV on motorised lift in 1200 × 350 × 750 cabinet at bed foot; power + HDMI point in floor below'],
        ['Loft access*', 'Hook-on aluminium ladder, 450 wide, stored on bath side wall; loft guard rail 900 high'],
        ['AC*', '1.5 TR split: indoor unit on loft upstand at +2.50 facing glazing; outdoor unit on ground pad at rear'],
        ['Electrical', 'Concealed wiring in LGSF service holes; external chik-blind rail at +2.40 in porch']])
    y4 = yy + 9
    heading(s, x, y4, 'ROOF BUILD-UP (outside → inside)')
    lines(s, x, y4 + 4, ['0.5 standing seam  ·  25 ventilated batten cavity  ·  breather membrane  ·  12 ply deck  ·',
                         '250 LGSF lattice arch rib with 100 rockwool + reflective foil  ·  12 pine / ply lining  =  320 shell'], 1.65, 2.4)
    return s.render()
