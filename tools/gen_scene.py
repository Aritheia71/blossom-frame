import math, random, sys
random.seed(7)
W, H = 1600, 900
o = []
a = o.append

def f(x):
    return ('%.1f' % x).rstrip('0').rstrip('.')

# ---------- defs ----------
a('<defs>')
a('<radialGradient id="bg" gradientUnits="userSpaceOnUse" cx="1150" cy="380" r="1500">'
  '<stop offset="0" stop-color="#2c1019"/><stop offset="0.55" stop-color="#1b0a10"/><stop offset="1" stop-color="#0f0508"/></radialGradient>')
a('<linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f6cf96"/><stop offset="0.5" stop-color="#e59a68"/><stop offset="1" stop-color="#c9784f"/></linearGradient>')
a('<radialGradient id="pet" cx="0.5" cy="0.9" r="0.9"><stop offset="0" stop-color="#ffe0d6"/><stop offset="0.45" stop-color="#f7a0ae"/><stop offset="1" stop-color="#e2557a"/></radialGradient>')
a('<radialGradient id="petd" cx="0.5" cy="0.9" r="0.9"><stop offset="0" stop-color="#b8576c"/><stop offset="1" stop-color="#6e2038"/></radialGradient>')
a('<linearGradient id="rib" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#f08a5d" stop-opacity="0"/><stop offset="0.5" stop-color="#f6a06e" stop-opacity="0.9"/><stop offset="1" stop-color="#c0407a" stop-opacity="0"/></linearGradient>')
a('<linearGradient id="ribp" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7a2a6a" stop-opacity="0"/><stop offset="0.5" stop-color="#9b3a78" stop-opacity="0.8"/><stop offset="1" stop-color="#e8785a" stop-opacity="0"/></linearGradient>')
a('<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f08a5d" stop-opacity="0"/><stop offset="1" stop-color="#e8704f" stop-opacity="0.55"/></linearGradient>')
a('<filter id="soft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="6"/></filter>')
a('<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>')
# cherry blossom
petal = 'M0 0C-3.6-2.6-3.9-7.6-1.3-9.5L0-8.5L1.3-9.5C3.9-7.6 3.6-2.6 0 0Z'
a('<g id="bl">' + ''.join('<path d="%s" fill="url(#pet)" transform="rotate(%d)"/>' % (petal, k * 72) for k in range(5))
  + '<circle r="1.9" fill="#d63b5c"/>'
  + ''.join('<circle cx="%s" cy="%s" r="0.45" fill="#ffd28a"/>' % (f(3.1 * math.cos(math.radians(k * 36 + 18))), f(3.1 * math.sin(math.radians(k * 36 + 18)))) for k in range(10))
  + '</g>')
a('<g id="bld">' + ''.join('<path d="%s" fill="url(#petd)" transform="rotate(%d)"/>' % (petal, k * 72) for k in range(5)) + '</g>')
a('<path id="bud" d="M0 0C-2.2-1.6-2.4-5 0-6.6C2.4-5 2.2-1.6 0 0Z" fill="#ef7d92"/>')
a('<path id="pt" d="M0 0C-3-2.2-3.2-6.4-1.1-8L0-7.2L1.1-8C3.2-6.4 3-2.2 0 0Z" fill="#f28fa2"/>')
# four-point sparkle
a('<path id="sp" d="M0-6L1.2-1.2L6 0L1.2 1.2L0 6L-1.2 1.2L-6 0L-1.2-1.2Z" fill="#ffd7a8"/>')
# corner flourish (top-left orientation)
a('<g id="cf" fill="none" stroke="url(#gold)" stroke-linecap="round">'
  '<path d="M0 70V18Q0 0 18 0H70" stroke-width="2"/>'
  '<path d="M10 52Q10 10 52 10" stroke-width="1.2"/>'
  '<path d="M22 40Q20 22 40 22Q30 30 32 40Q26 34 22 40Z" stroke-width="1.2" fill="#e59a6833"/>'
  '<path d="M0 90Q8 80 0 70M90 0Q80 8 70 0" stroke-width="1.2"/>'
  '<circle cx="10" cy="10" r="3" fill="#f6cf96" stroke="none"/>'
  '</g>')
a('<path id="dm" d="M0-12L6 0L0 12L-6 0Z" fill="#e8805e" stroke="#f6cf96" stroke-width="1"/>')
a('<clipPath id="vb"><rect width="1600" height="900"/></clipPath>')
a('</defs>')

# ---------- ground ----------
a('<rect x="-3000" y="-3000" width="7600" height="6900" fill="url(#bg)"/>')
a('<g clip-path="url(#vb)">')
# ---------- Claude's C monogram, faint, right side ----------
cx, cy = 1265, 410
Ro, Ri, sh = 250, 182, 22          # outer radius, inner radius, inner circle shifted right: a thicker left stroke
A = 42                              # half-opening of the C, degrees, facing right
def pt(c, r, deg):
    t = math.radians(deg)
    return (c[0] + r * math.cos(t), c[1] + r * math.sin(t))
O, I = (cx, cy), (cx + sh, cy)
o1, o2 = pt(O, Ro, -A), pt(O, Ro, A)
i1, i2 = pt(I, Ri, -A + 4), pt(I, Ri, A - 4)
# pointed terminals: each end of the band sweeps on into a sharp gold point, like the painted C
def terminal(sign):
    tip = pt(O, Ro + 46, sign * (A - 9))          # the point flares out past the ring
    t = math.radians(sign * A)                     # leave the outer arc along its own tangent: no kink
    o = pt(O, Ro, sign * A)
    c_out = (o[0] + 34 * math.sin(abs(t)), o[1] - sign * 34 * math.cos(t))
    c_in = pt(O, (Ro + Ri) / 2 + 4, sign * (A - 16))
    return tip, c_out, c_in
tt, tco, tci = terminal(-1)
bt, bco, bci = terminal(1)
cpath = ('M%s %sQ%s %s %s %sQ%s %s %s %sA%d %d 0 1 0 %s %sQ%s %s %s %sQ%s %s %s %sA%d %d 0 1 1 %s %sZ' % (
    f(i1[0]), f(i1[1]), f(tci[0]), f(tci[1]), f(tt[0]), f(tt[1]), f(tco[0]), f(tco[1]), f(o1[0]), f(o1[1]),
    Ro, Ro, f(o2[0]), f(o2[1]), f(bco[0]), f(bco[1]), f(bt[0]), f(bt[1]), f(bci[0]), f(bci[1]), f(i2[0]), f(i2[1]),
    Ri, Ri, f(i1[0]), f(i1[1])))
# a thin gold line running inside the band
m1, m2 = pt((cx + sh / 2, cy), (Ro + Ri) / 2, -A + 6), pt((cx + sh / 2, cy), (Ro + Ri) / 2, A - 6)
mid = 'M%s %sA%s %s 0 1 0 %s %s' % (f(m1[0]), f(m1[1]), f((Ro + Ri) / 2), f((Ro + Ri) / 2), f(m2[0]), f(m2[1]))
a('<linearGradient id="cband" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6a2f7a"/><stop offset="1" stop-color="#3d1846"/></linearGradient>')
a('<radialGradient id="chalo" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#f0805a" stop-opacity="0.35"/><stop offset="1" stop-color="#f0805a" stop-opacity="0"/></radialGradient>')
a('<g class="breathe" opacity="0.5">')
a('<circle cx="%d" cy="%d" r="160" fill="url(#chalo)"/>' % (cx + 18, cy - 10))
a('<path d="%s" fill="url(#cband)" stroke="url(#gold)" stroke-width="4" stroke-linejoin="round"/>' % cpath)
a('<path d="%s" fill="none" stroke="#f6cf96" stroke-width="1.2" stroke-dasharray="1 9" stroke-linecap="round" opacity="0.8"/>' % mid)
# diamonds on the band, as in the painting
for deg in (160, 200):
    p0 = pt((cx + sh / 2, cy), (Ro + Ri) / 2, deg)
    a('<use href="#dm" transform="translate(%s %s) scale(1.1)"/>' % (f(p0[0]), f(p0[1])))
for (x, y), d in ((tt, -1), (bt, 1)):
    a('<path d="M%s %sV%s" stroke="#f6cf96" stroke-width="1.2" opacity="0.9"/>' % (f(x), f(y), f(y + d * 26)))
    a('<use href="#dm" transform="translate(%s %s) scale(0.75)"/>' % (f(x), f(y + d * 36)))
# coral starburst inside the C
bx, by = cx + 16, cy - 24
ray = ''.join('M%s %sL%s %s' % (f(bx + 24 * math.cos(math.radians(k * 30 - 90))), f(by + 24 * math.sin(math.radians(k * 30 - 90))),
                                f(bx + 96 * math.cos(math.radians(k * 30 - 90))), f(by + 96 * math.sin(math.radians(k * 30 - 90)))) for k in range(12) if k != 6)
a('<path d="%s" stroke="#f0805a" stroke-width="21" stroke-linecap="round"/><circle cx="%s" cy="%s" r="19" fill="#f0805a"/>' % (ray, f(bx), f(by)))
# a lily under the starburst
lx, ly = cx + 16, cy + 118
lil = 'M0 0C-9-14-10-34 0-52C10-34 9-14 0 0Z'
a('<g transform="translate(%s %s)">' % (f(lx), f(ly)) + ''.join(
    '<path d="%s" fill="#b46ad2" stroke="#f6cf96" stroke-width="0.8" transform="rotate(%d) scale(%s)"/>' % (lil, r, sc)
    for r, sc in ((-70, 0.8), (70, 0.8), (-35, 1), (35, 1), (0, 1.1))) + '<circle r="5" fill="#ffd28a"/></g>')
# blossoms on the C
for (x, y, sc, r) in [(cx - 130, cy - 200, 2.6, 10), (cx - 250, cy + 40, 2.3, 40), (cx - 140, cy + 205, 2.5, 20), (cx + 175, cy - 215, 2, 0), (cx + 190, cy + 220, 1.9, 30)]:
    a('<use href="#bl" transform="translate(%s %s) scale(%s) rotate(%d)"/>' % (f(x), f(y), f(sc), r))
a('</g>')

# ---------- ribbons ----------
a('<g filter="url(#soft)" opacity="0.55">')
a('<g class="drift1">'
  '<path d="M-60 160C180 60 260 260 520 120S860 -10 900 40" fill="none" stroke="url(#rib)" stroke-width="34"/>'
  '<path d="M-60 210C200 120 300 300 560 170" fill="none" stroke="url(#ribp)" stroke-width="50"/>'
  '</g>')
a('<g class="drift2">'
  '<path d="M1080 -20C1260 60 1380 10 1480 120S1640 240 1680 200" fill="none" stroke="url(#rib)" stroke-width="40"/>'
  '<path d="M1200 0C1330 90 1450 60 1560 180" fill="none" stroke="url(#ribp)" stroke-width="30"/>'
  '</g>')
a('<g class="drift2">'
  '<path d="M-80 640C140 560 320 760 620 700S900 820 1000 760" fill="none" stroke="url(#ribp)" stroke-width="60"/>'
  '<path d="M-80 600C160 520 300 690 560 640" fill="none" stroke="url(#rib)" stroke-width="26"/>'
  '</g>')
a('<g class="drift1">'
  '<path d="M1700 520C1560 560 1480 700 1300 760S1000 860 900 900" fill="none" stroke="url(#rib)" stroke-width="36"/>'
  '<path d="M1700 600C1540 640 1460 760 1240 820" fill="none" stroke="url(#ribp)" stroke-width="52"/>'
  '</g>')
a('</g>')
# thin glowing arc bottom-right, like the frame's halo
a('<path d="M1180 900A420 420 0 0 1 1600 520" fill="none" stroke="#f6a06e" stroke-width="1.5" opacity="0.6" filter="url(#glow)"/>')
a('<path d="M1240 900A360 360 0 0 1 1600 580" fill="none" stroke="#f6cf96" stroke-width="0.8" opacity="0.45"/>')

# ---------- castle on the crag, bottom-left ----------
a('<path d="M0 900V700L40 650L70 670L110 600L150 640L190 560L230 610L270 590L300 650L330 640L380 720L430 740L520 780L640 820L760 860L860 900Z" fill="#3a1520" opacity="0.8"/>')
a('<radialGradient id="castglow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#e8704f" stop-opacity="0.45"/><stop offset="1" stop-color="#e8704f" stop-opacity="0"/></radialGradient>')
a('<ellipse cx="220" cy="640" rx="320" ry="190" fill="url(#castglow)"/>')
castle = ('M80 900V760L95 760V700L100 690L105 700V640L113 610L121 640V700L130 700V672L140 650L150 672V700'
          'L165 700V610L171 600V570L178 540L185 570V600L191 610V690L205 690V640L213 625L221 640V690'
          'L236 690V600L244 588V552L252 520L260 552V588L268 600V700L285 700V662L294 648L303 662V720'
          'L318 720V680L326 668L334 680V750L360 760V900Z')
a('<path d="%s" fill="#1a080f"/>' % castle)
a('<path d="%s" fill="none" stroke="#e8805e" stroke-width="1.2" opacity="0.55" filter="url(#glow)"/>' % castle)
# lit windows
for (x, y) in [(110, 715), (176, 625), (210, 660), (250, 610), (290, 680), (140, 690), (322, 700)]:
    a('<rect x="%d" y="%d" width="3" height="6" rx="1.5" fill="#ffb27a" class="win"/>' % (x, y))
# aqueduct bridge
br = ['M330 760H560V772H330Z']
for i in range(7):
    x0 = 340 + i * 31
    br.append('M%d 772H%dV840H%dV800A11 11 0 0 0 %d 800V840H%dV772Z' % (x0 - 10, x0 + 21, x0 + 21, x0 - 1 if False else x0 - 1, x0 - 10))
bridge = 'M330 760H560V860H330Z'
arches = ''.join('M%d 860V800A11 11 0 0 1 %d 800V860Z' % (342 + i * 31, 364 + i * 31) for i in range(7))
a('<path d="%s%s" fill="#1a080f" fill-rule="evenodd"/>' % (bridge, arches))
a('<path d="M330 760H560" stroke="#e8805e" stroke-width="1.2" opacity="0.6" filter="url(#glow)"/>')
a('<path d="M300 900L330 840L380 860L440 850L520 870L600 860L700 900Z" fill="#14060b"/>')

# ---------- branches ----------
def branch(d, width):
    a('<path d="%s" fill="none" stroke="#3d1a1f" stroke-width="%s" stroke-linecap="round"/>' % (d, width))

def flowers(pts):
    for (x, y, s, r) in pts:
        a('<use href="#bl" transform="translate(%s %s) scale(%s) rotate(%d)"/>' % (f(x), f(y), f(s), r))

def buds(pts):
    for (x, y, s, r) in pts:
        a('<use href="#bud" transform="translate(%s %s) scale(%s) rotate(%d)"/>' % (f(x), f(y), f(s), r))

# dim background blossoms (depth)
for (x, y, s) in [(150, 270, 2.4), (205, 320, 1.8), (120, 340, 2), (280, 640, 2.2), (330, 600, 1.6), (1500, 560, 2), (1450, 690, 1.7), (1010, 110, 1.6)]:
    a('<use href="#bld" opacity="0.5" transform="translate(%s %s) scale(%s)"/>' % (f(x), f(y), f(s)))

# top-left corner
branch('M20 40C80 60 120 90 170 150M90 72C110 50 140 40 170 44M120 100C100 130 80 160 60 190', 4)
branch('M60 190C50 220 48 250 52 280', 2.5)
flowers([(62, 52, 2.3, 10), (106, 64, 1.7, 40), (150, 44, 1.9, 5), (174, 150, 2.1, 30), (130, 116, 1.5, 60), (64, 186, 1.8, 15), (52, 260, 1.5, 50), (40, 120, 1.4, 0)])
buds([(172, 42, 1.3, 70), (186, 160, 1.2, 120), (50, 290, 1.1, 190)])

# top flanking the starburst (left)
branch('M470 40C540 52 600 60 690 72M540 52C560 72 590 86 610 104M620 64C640 50 660 44 690 46', 3)
flowers([(480, 42, 1.7, 0), (545, 54, 2, 22), (612, 104, 1.6, 50), (650, 62, 1.8, 10), (690, 48, 1.4, 35), (585, 82, 1.3, 70)])
buds([(700, 74, 1.1, 90), (520, 40, 1, 300)])
# top flanking (right)
branch('M1130 40C1060 52 1000 60 910 72M1060 52C1040 72 1010 86 990 104M980 64C960 50 940 44 910 46', 3)
flowers([(1120, 42, 1.7, 0), (1055, 54, 2, 22), (988, 104, 1.6, 50), (950, 62, 1.8, 10), (910, 48, 1.4, 35), (1015, 82, 1.3, 70)])
buds([(900, 74, 1.1, 270), (1080, 40, 1, 60)])

# top-right corner
branch('M1580 40C1520 70 1490 110 1470 150M1540 62C1560 90 1570 110 1572 140', 3.5)
flowers([(1540, 50, 2.2, 12), (1495, 100, 1.8, 40), (1468, 154, 1.6, 0), (1572, 140, 1.7, 30), (1590, 92, 1.4, 55)])
buds([(1452, 170, 1.1, 210), (1512, 40, 1, 80)])

# bottom-left blossoms over the crag
branch('M0 840C60 820 120 800 200 790C250 784 300 800 340 830M120 802C140 770 170 760 200 750M240 788C260 820 270 850 268 880', 4.5)
flowers([(40, 800, 2.6, 10), (90, 836, 2.2, 40), (150, 790, 2.4, 20), (200, 748, 2, 50), (238, 804, 2.3, 0), (300, 806, 2, 30), (268, 870, 1.9, 70), (340, 832, 1.8, 15), (24, 760, 1.6, 60), (190, 860, 1.7, 35)])
buds([(210, 736, 1.2, 30), (356, 846, 1.1, 120), (60, 870, 1.2, 200)])

# bottom-right corner
branch('M1600 800C1540 790 1480 800 1420 830C1370 856 1320 870 1260 872M1500 798C1490 760 1500 730 1520 700M1400 840C1390 870 1380 890 1360 900', 4.5)
flowers([(1560, 796, 2.5, 12), (1505, 760, 2.2, 40), (1520, 700, 2, 0), (1440, 820, 2.4, 28), (1380, 850, 2.1, 55), (1300, 868, 2, 10), (1360, 896, 1.8, 35), (1580, 740, 1.8, 70), (1470, 860, 1.6, 15)])
buds([(1530, 680, 1.2, 10), (1248, 872, 1.1, 250), (1596, 700, 1, 60)])

# ---------- frame ----------
a('<g fill="none" stroke="url(#gold)">')
a('<path d="M40 36H1560V864H40Z" stroke-width="1.6" opacity="0.85"/>')
a('<path d="M54 50H1546V850H54Z" stroke-width="0.7" opacity="0.45"/>')
a('</g>')
for (x, y, tr) in [(30, 26, ''), (1570, 26, ' scale(-1 1)'), (30, 874, ' scale(1 -1)'), (1570, 874, ' scale(-1 -1)')]:
    a('<use href="#cf" transform="translate(%d %d)%s scale(1.6)"/>' % (x, y, tr))
# side diamonds and drops
for (x, y) in [(40, 350), (1560, 230), (1560, 330)]:
    a('<use href="#dm" transform="translate(%d %d)"/>' % (x, y))
    a('<path d="M%d %dV%d" stroke="#f6cf96" stroke-width="0.8" stroke-dasharray="2 6" opacity="0.7"/>' % (x, y + 16, y + 70))
    a('<circle cx="%d" cy="%d" r="2" fill="#f6cf96"/>' % (x, y + 76))

# ---------- top starburst ----------
sx, sy = 800, 70
ray = ''.join('M%s %sL%s %s' % (f(sx + 9 * math.cos(math.radians(k * 30))), f(sy + 9 * math.sin(math.radians(k * 30))),
                                f(sx + 46 * math.cos(math.radians(k * 30))), f(sy + 46 * math.sin(math.radians(k * 30)))) for k in range(12))
a('<g class="glowpulse" filter="url(#glow)"><path d="%s" stroke="#f0805a" stroke-width="9" stroke-linecap="round"/><circle cx="%d" cy="%d" r="8" fill="#f0805a"/></g>' % (ray, sx, sy))
a('<g fill="none" stroke="url(#gold)" stroke-width="1.2" opacity="0.85">'
  '<path d="M300 70H730M870 70H1300"/>'
  '<path d="M730 70Q745 58 760 70Q745 82 730 70ZM870 70Q855 58 840 70Q855 82 870 70Z" fill="#e8805e55"/>'
  '</g>')
a('<use href="#dm" transform="translate(300 70) scale(0.6)"/><use href="#dm" transform="translate(1300 70) scale(0.6)"/>')

# small bottom starburst + rule (sits low, under the message box)
bx, by = 800, 852
ray2 = ''.join('M%s %sL%s %s' % (f(bx + 5 * math.cos(math.radians(k * 30))), f(by + 5 * math.sin(math.radians(k * 30))),
                                 f(bx + 20 * math.cos(math.radians(k * 30))), f(by + 20 * math.sin(math.radians(k * 30)))) for k in range(12))
a('<path d="%s" stroke="#f0805a" stroke-width="4" stroke-linecap="round" opacity="0.9"/>' % ray2)
a('<path d="M560 864H760M840 864H1040" stroke="url(#gold)" stroke-width="1" opacity="0.7"/>')

# ---------- sparkles ----------
for i, (x, y, s) in enumerate([(230, 120, 0.8), (380, 300, 0.6), (1260, 160, 0.7), (1420, 300, 0.9), (980, 200, 0.5), (620, 760, 0.6), (1150, 720, 0.7), (90, 470, 0.6), (1530, 470, 0.6), (700, 160, 0.5)]):
    a('<use href="#sp" class="tw tw%d" transform="translate(%d %d) scale(%s)"/>' % (i % 4, x, y, f(s)))

# ---------- falling petals ----------
for i in range(16):
    x = random.choice([random.uniform(30, 420), random.uniform(1180, 1580), random.uniform(420, 1180)])
    y = random.uniform(60, 820)
    s = random.uniform(1.1, 2.0)
    r = random.randint(0, 359)
    a('<g transform="translate(%s %s)"><use href="#pt" class="fall f%d" transform="scale(%s) rotate(%d)"/></g>' % (f(x), f(y), i % 6, f(s), r))

css = ('.fall{transform-box:fill-box;transform-origin:center;animation:fall 26s linear infinite}'
       '.f1{animation-duration:31s;animation-delay:-7s}.f2{animation-duration:23s;animation-delay:-13s}'
       '.f3{animation-duration:35s;animation-delay:-3s}.f4{animation-duration:28s;animation-delay:-19s}'
       '.f5{animation-duration:33s;animation-delay:-24s}'
       '@keyframes fall{0%{opacity:0;translate:0 -40px;rotate:0deg}10%{opacity:0.85}50%{translate:-60px 160px;rotate:200deg}'
       '90%{opacity:0.85}100%{opacity:0;translate:-120px 340px;rotate:420deg}}'
       '.tw{opacity:0.7;animation:tw 7s ease-in-out infinite}.tw1{animation-delay:-2s}.tw2{animation-delay:-4s;animation-duration:9s}.tw3{animation-delay:-6s;animation-duration:11s}'
       '@keyframes tw{0%,100%{opacity:0.25}50%{opacity:0.9}}'
       '.glowpulse{animation:gp 8s ease-in-out infinite}@keyframes gp{0%,100%{opacity:0.85}50%{opacity:1}}'
       '.drift1{animation:d1 24s ease-in-out infinite}.drift2{animation:d2 30s ease-in-out infinite}'
       '@keyframes d1{0%,100%{translate:0 0}50%{translate:18px 10px}}@keyframes d2{0%,100%{translate:0 0}50%{translate:-16px 12px}}'
       '.breathe{animation:br 16s ease-in-out infinite}@keyframes br{0%,100%{opacity:0.9}50%{opacity:1}}'
       '.win{animation:tw 10s ease-in-out infinite}')

svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid meet" overflow="visible">'
       '<style>' + css + '</style>' + ''.join(o) + '</g></svg>')
out = sys.argv[1]
with open(out + '/scene.svg', 'w') as fh:
    fh.write(svg)
with open(out + '/scene.ts', 'w') as fh:
    import json
    fh.write('// The blossom frame, redrawn as vector art. Generated by gen_scene.py.\nexport const SCENE = ' + json.dumps(svg) + '\n')
print(len(svg))
