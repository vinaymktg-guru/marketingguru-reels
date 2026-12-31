#!/usr/bin/env python3
"""FARK DEKHO 2.0 – story episodes 7-30 (January 2027). Every episode has its own action.
python3 farkdekho/fd4.py <name|all> [--still]   ;   names and dates in EPS at the bottom"""
import sys, os, math, subprocess, wave
import numpy as np, skia
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fd, music2 as m2, fd2, fd3
from fd import *
from fd2 import text, meas, cam, vis, big, sky, brand, follow, slab, GOLD, WHITE, RED
from fd3 import person, man, bubble, shade, sit, PINK, SAREE, MAN
SKIN, GREY, NIGHT = '#e2a63c', '#6a6880', ('#0a1226', '#1d2b4d')
Z = [1.0]
def view(c, cx, z, gy=1190, cy=0): Z[0] = z; c.save(); cam(c, cx, cy, z, 540, gy)
def w(c, s, x, y, size=26, cl=WHITE, a=255): text(c, s, x, y, 'b', size, cl, a, shadow=False)
def bub(c, x, y, s, v, size=40, tail=0, bg='#fff6e0', fg='#1a1426'):
    c.save(); c.translate(x, y); c.scale(1 / Z[0], 1 / Z[0]); bubble(c, 0, 0, s, v, size, bg, fg, tail); c.restore()
def rect(c, l, t, r, b, p): c.drawRect(skia.Rect.MakeLTRB(l, t, r, b), p if isinstance(p, skia.Paint) else paint(p))
def tag(c, s, x, y, size=24, bg='#8d3a3f', fg=WHITE, a=255):
    k = meas(s, 'b', size) / 2 + 14; rrect(c, x - k, y - size * .95, x + k, y + size * .45, 8, paint(bg, a)); w(c, s, x, y, size, fg, a)
def lady(c, p, x, g=0, face=1, cl=SAREE, kind='bun', hair='#17181f', s=1., **k): return person(c, p, x, g, SKIN, hair, kind, cl, face, s, **k)
def girl(c, p, x, g=0, face=1, s=1., cl=PINK, **k): return person(c, p, x, g, SKIN, '#1b1420', 'pony', cl, face, s, **k)
def crowd(c, p, x, g=0, face=1, a=1., cl=GREY, s=1.):
    c.save(); c.translate(x, g); c.scale(s, s); draw_fig(c, place(p, 0, 0, face), cl, a); c.restore()
def chairsit(k=0): return P(t=.02, ht=.05 + k, lt=1.45, lk=1.5, rt=1.5, rk=1.55, ls=.9, le=.9, rs=1.0, re=.8)
def stars(c, seed=4, n=110, y1=0, a=1.):
    r = np.random.default_rng(seed)
    for i in range(n): c.drawCircle(float(r.uniform(-900, 1700)), float(r.uniform(-900, y1)), float(r.uniform(1, 2.6)), paint('#ffffff', float(r.uniform(50, 170)) * a))
def poly(c, pts, p):
    q = skia.Path(); q.moveTo(*pts[0]); [q.lineTo(*z) for z in pts[1:]]; q.close(); c.drawPath(q, p)
def flag(c, x, y, wd, t=0., a=255):   # tricolour, 3:2, 24-spoke chakra
    h = wd * 2 / 3; sh = 4 * math.sin(t * 5)
    for i, cl in enumerate(('#FF9933', '#FFFFFF', '#138808')): poly(c, [(x, y + i * h / 3), (x + wd, y + i * h / 3 + sh), (x + wd, y + (i + 1) * h / 3 + sh), (x, y + (i + 1) * h / 3)], paint(cl, a))
    cx, cy, r = x + wd / 2, y + h / 2 + sh / 2, h / 3 * .46; c.drawCircle(cx, cy, r, paint('#000080', a, stroke=max(1, r * .12)))
    for k in range(24): c.drawLine(cx, cy, cx + r * math.cos(k * PI / 12), cy + r * math.sin(k * PI / 12), paint('#000080', a, stroke=max(.5, r * .06)))

# 7 ---- BEEJ: roots under the ground, patience
def beej(c, t):
    day = .5 + .5 * math.sin(t * 5) if t < 6 else 1; sky(c, mix('#0d1530', '#24508a', day * .7), mix('#2a3557', '#e0a566', day * .7))
    cy = kf(t, [(6.0, 0), (6.9, 90), (8.3, 90), (9.3, -190)]); z = kf(t, [(6, 1.7), (6.9, 1.55), (8.3, 1.55), (9.3, 1.12)]); view(c, 10, z, 1170, cy)
    slab(c, -900, 900, 0, 1500, '#7a5a36', '#4a3522'); rv = smooth((t - 6.2) / .5); u = clamp((t - .6) / 7.4)
    if rv: light_glow(c, 60, 180, 300, .35 * rv, '#ffcf7a')
    r = np.random.default_rng(8)
    for i in range(11):
        a = -1.15 + 2.3 * i / 10; L = (170 + float(r.uniform(0, 130))) * u; q = skia.Path(); q.moveTo(60, 8)
        for k in range(1, 9): f = k / 8; q.lineTo(60 + math.sin(a) * L * f + 14 * math.sin(k * 1.7 + i) * f, 8 + math.cos(a) * L * f)
        c.drawPath(q, paint('#f3d9a0', 255 * rv, stroke=9 - 4 * abs(a)))
    c.drawOval(skia.Rect.MakeLTRB(46, -6, 74, 14), paint('#c98a4b'))
    g = ease((t - 8.7) / 2.0)
    if g > 0:
        h = 470 * g; c.drawLine(60, 4, 60, -h, paint('#7a5230', stroke=20 * g + 6)); light_glow(c, 60, -h, 300, .4 * g, '#e8ffb0')
        for i, (dx, dy, rr) in enumerate(((0, -70, 95), (-85, -10, 74), (85, -14, 76), (-45, 45, 66), (50, 48, 66))): c.drawCircle(60 + dx * g, -h + dy * g, rr * g, paint('#4fae55' if i % 2 else '#3c9447'))
    pour = t < 6; p = P(t=.28, ht=.25, rs=1.15 + .06 * math.sin(t * 9), re=.25, ls=.4, le=.4) if pour else cheer(abs(math.sin(t * 7))) if t > 9.4 else P(t=.1, ht=-.5 * smooth((t - 8.8) / .5))
    J = man(c, p, -120, 0, 1)
    if pour:
        hx, hy = J['rhd'][0] - 120, J['rhd'][1]; rrect(c, hx - 8, hy - 14, hx + 34, hy + 18, 6, paint('#4f9be8')); c.drawLine(hx + 34, hy, hx + 62, hy - 12, paint('#4f9be8', stroke=8))
        for k in range(7): f = (t * 1.6 + k / 7) % 1; c.drawCircle(hx + 66 + 18 * f + (k % 3) * 6, hy - 10 + (-hy + 8) * f * f, 3.5, paint('#9ad3ff'))
    la = vis(t, 2.9, 5.9)
    if la:
        for k, x in enumerate((205, 270)): crowd(c, point(t + k), x, 0, -1, la)
        bub(c, 190, -265, 'Pagal hai kya?', la, 40, 20)
    c.restore()
    if t < 6: tag(c, 'DIN %d' % (1 + int(t * 16)), 540, 640, 44, '#0b1530', GOLD)
# 8 ---- CHHATA: umbrella in the rain, leadership
def umb(c, x, y, r, cl, tilt=0, pole=True):
    c.save(); c.translate(x, y); c.rotate(tilt); c.drawLine(0, 0, 0, 150, paint('#dfe5f0', stroke=6)) if pole else None; c.drawArc(skia.Rect.MakeLTRB(-r, -r * .62, r, r * .62), 180, 180, True, paint(cl))
    for k in (-1, 0, 1): c.drawLine(0, -r * .62, k * r * .5, 0, paint('#000000', 50, stroke=3))
    c.restore()
def chhata(c, t):
    sky(c, '#0b1220', '#2b3a52'); B = t < 5.9; view(c, 0, kf(t, [(0, 1.75), (5.85, 1.45)]) if B else kf(t, [(5.9, 1.5), (12, 1.6)])); slab(c, -900, 900, 0, 1300, '#5b6b86', '#263247')
    ux, uy, ur = (0, -232, 88) if B else (92, -262, 215); r = np.random.default_rng(3)
    for i in range(150):
        x = float(r.uniform(-420, 420)); y = (float(r.uniform(0, 760)) + t * 1150) % 760 - 720
        if abs(x - ux) < ur and y > uy - ur * .5: continue
        c.drawLine(x, y, x - 5, y + 24, paint('#a9c8f0', 130, stroke=3))
    cold = lambda k: P(t=.3 + .03 * math.sin(t * 40 + k), ht=.45, ls=1.0, le=1.8, rs=1.1, re=1.7)
    if B:
        for k, x in enumerate((-225, -140, 150)): crowd(c, cold(k), x, 0, 1 if x < 0 else -1, cl='#8fa0bd')
        man(c, P(t=-.06, ht=-.2, rs=1.9, re=1.1, ls=.5, le=-1.6), -20, 0, 1, '#e0262f'); umb(c, ux, uy, ur, '#8c1d25')
        bub(c, -150, -235, 'Sir, chhata...', vis(t, 3.0, 5.5), 38, 30); w(c, 'BOSS', -20, 52, 30, RED)
    else:
        for k, x in enumerate((55, 125, 195)): crowd(c, blend(cold(k), P(t=0, ht=-.25), smooth((t - 6.6) / .6)), x, 0, -1, cl='#c9d3e6')
        J = man(c, P(t=.05, ht=0, rs=2.2, re=.35, ls=.1, le=.2), -110, 0, 1, '#f6f4ee', glow=True); c.drawLine(ux, uy - 60, J['rhd'][0] - 128, J['rhd'][1] + 22, paint('#dfe5f0', stroke=7)); umb(c, ux, uy, ur, '#f5b81f', 5, False)
        for k in range(5): f = (t * 1.8 + k * .2) % 1; c.drawCircle(-110 + (k - 2) * 13, -190 + 150 * f, 3.5, paint('#9ad3ff', 220 * (1 - f)))
        w(c, 'LEADER', -110, 52, 30, GOLD)
    c.restore(); f = max(0, 1 - abs(t - 5.9) / .14)
    if f: rect(c, 0, 0, W, H, paint('#dfe9ff', 230 * f))
# 9 ---- PHONE: dinner table, family
def phonetable(c, t):
    q = smooth((t - 8.6) / .8); sky(c, mix('#0a1024', '#2e1a14', q), mix('#16233f', '#a4603a', q)); view(c, 0, kf(t, [(0, 1.35), (12, 1.6)]), 1230); slab(c, -900, 900, 0, 1300, mix('#46536f', '#9a6a44', q), mix('#1e283d', '#4a2f22', q))
    light_glow(c, 0, -330, 330, .15 + .6 * q); c.drawLine(0, -620, 0, -350, paint('#20232c', stroke=5)); poly(c, [(-46, -318), (46, -318), (22, -356), (-22, -356)], paint('#d8a24a'))
    pop = [6.3, 7.1, 7.7, 8.3]; who = [(-215, 1, 0), (-120, 1, 1), (120, -1, 2), (215, -1, 3)]
    for i, (x, fc, k) in enumerate(who):
        d = smooth((t - pop[(i * 3) % 4]) / .5); s = [1, .82, .72, 1][k]; pz = blend(P(t=.12, ht=.65, lt=1.45, lk=1.5, rt=1.5, rk=1.55, ls=1.15, le=1.35, rs=1.25, re=1.25), chairsit(-.1 + .12 * math.sin(t * 5 + k)), d)
        rect(c, x - fc * 34 - 24, -56 * s, x - fc * 34 + 24, 0, '#6a4a35')
        J = [lambda: man(c, pz, x, 0, fc), lambda: girl(c, pz, x, 0, fc, s), lambda: man(c, pz, x, 0, fc, '#ffc23d', s=s), lambda: lady(c, pz, x, 0, fc)][k]()
        if d < .5:
            px, py = x + (J['rhd'][0]) * s + 4 * fc, J['rhd'][1] * s - 10; light_glow(c, px, py - 20, 90, .8, '#7cc4ff'); phone(c, px, py, .3 * fc)
        else:
            u = clamp((d - .5) * 2); phone(c, lerp(x + 40 * fc, (i - 1.5) * 24, u), lerp(-110, -120, u), 1.57 * u)
    rrect(c, -165, -104, 165, -90, 5, paint('#8a5a2b')); rect(c, -140, -92, -128, 0, '#5d3d20'); rect(c, 128, -92, 140, 0, '#5d3d20')
    for x in (-110, 110): c.drawOval(skia.Rect.MakeLTRB(x - 30, -114, x + 30, -102), paint('#dfe5f0'))
    if q: 
        for k, (x, s_) in enumerate(((-170, 'Aaj kya hua?'), (165, 'Haha!'))): bub(c, x, -250 - 20 * k, s_, vis(t, 9.0 + k * .7, 11.4 + k), 38, 0)
    c.restore()
# 10 --- BOJH: weights fall off the climber's back
BJ = ['LOG KYA SOCHENGE', 'PURANI GALTI', 'JALAN', 'GUSSA']; BT = [4.9, 5.9, 6.8, 7.6]
def bojh(c, t):
    q = smooth((t - 7.8) / 1.6); sky(c, mix('#151229', '#2c5a97', q), mix('#3b2c4f', '#f3a563', q)); sl = .42; G = lambda x: -max(0, min(x, 1500)) * sl
    x = kfl(t, [(0, 0), (4.9, 210), (5.9, 280), (6.8, 390), (7.6, 540), (9.6, 1500), (13, 1560)]); view(c, x + 40, kf(t, [(0, 1.7), (7.6, 1.5), (9.6, 1.25)]), 1200, G(x))
    light_glow(c, 1620, -930, 420, .8 * q); c.drawCircle(1620, -930, 95, paint('#ffe6a8', 255 * q))
    poly(c, [(-900, 0), (0, 0), (1500, G(1500)), (2600, G(1500)), (2600, 1500), (-900, 1500)], paint('#5a4d73')); c.drawLine(0, 0, 1500, G(1500), paint('#9a8abf', stroke=10)); c.drawLine(1500, G(1500), 2600, G(1500), paint('#9a8abf', stroke=10))
    n = sum(t < a for a in BT); g = G(x); p = walk(phase_of(x) * 1.4, .8); p.update(t=.16 + .15 * n, ht=.1 + .1 * n, ls=1.9, le=1.9, rs=2.0, re=1.8)
    if n == 0: p = run(phase_of(x)) if t < 9.6 else cheer(0)
    for i, a in enumerate(BT):
        k = sum(BT[j] > t for j in range(i)); wd = [250, 200, 120, 120][i]; e = t - a; bx = x - 34; by = g - 178 - 46 * (len(BT) - 1 - i if t < BT[0] else sum(BT[j] > t for j in range(i + 1, 4)))
        if e < 0: c.save(); c.translate(bx, by + 3 * math.sin(t * 9 + i))
        elif e < 1.4: X = kfl(a, [(0, 0), (4.9, 210), (5.9, 280), (6.8, 390), (7.6, 540)]) - 34 - 260 * e; c.save(); c.translate(X, min(G(X) - 22, G(X + 34 + 260 * e) - 200 + 900 * e * e)); c.rotate(-300 * e)
        else: continue
        rrect(c, -wd / 2, -21, wd / 2, 21, 7, paint('#7b3142' if i % 2 else '#8d3a3f')); w(c, BJ[i], 0, 9, 24); c.restore()
    man(c, p, x, g, 1, glow=n == 0); c.restore()
# 11 --- SHEESHA: mirror, self belief
def sheesha(c, t):
    q = smooth((t - 8.6) / .8); sky(c, mix('#120f22', '#3a1f4d', q), mix('#2b2440', '#c9688a', q)); view(c, 20, kf(t, [(0, 1.5), (6, 1.8), (12, 1.6)]), 1210); slab(c, -900, 900, 0, 1300, '#6d5a86', '#2c2442')
    u = smooth((t - 6.1) / .9); s1 = lerp(kf(t, [(0, .9), (4.8, .62)]), 1.12, q)
    rrect(c, 40, -330, 250, 4, 16, paint('#c98a4b')); c.save(); c.clipRect(skia.Rect.MakeLTRB(54, -316, 236, -6)); rect(c, 54, -316, 236, -6, paint(shader=skia.GradientShader.MakeLinear([(54, -316), (236, 0)], [col('#7fa3c9'), col('#33507a')])))
    if u: light_glow(c, 145, -150, 220, .8 * u, '#fff0b8')
    low = P(t=.3, ht=.6, ls=.1, le=.2, rs=.2, re=.2); hi = P(t=-.05, ht=-.2, ls=-.7, le=1.5, rs=.7, re=-1.5)
    girl(c, blend(low, hi, u), 145, -8, -1, lerp(s1, 1.3, u), glow=u > .5); c.restore(); c.drawLine(75, -290, 120, -250, paint('#ffffff', 110, stroke=6))
    girl(c, blend(low, hi, q) if t < 5.8 or q else blend(low, P(t=0, ht=-.1, rs=1.0, re=.4), smooth((t - 5.8) / .5)), -110, 0, 1, s1, glow=q > .5)
    for i, (s_, a, x, y) in enumerate((('"TUMSE NAHI HOGA"', .5, -150, -300), ('"RANG DEKHA HAI?"', 1.6, -60, -255), ('"BAS GHAR SAMBHALO"', 2.8, -150, -210))):
        v = vis(t, a, 5.6)
        if v: tag(c, s_, x, y + 6 * math.sin(t * 2 + i), 21, '#4a4658', '#e8d9ff', 255 * v)
    c.restore()
# 12 --- MASHAAL: torch relay, mentor
def torch(c, x, y, t):
    light_glow(c, x, y - 26, 210, .75, '#ffb14a'); c.drawLine(x, y + 22, x, y - 12, paint('#8a5a2b', stroke=9))
    for k, (r, cl) in enumerate(((17, '#ff7a2a'), (11, '#ffc23d'), (5, '#fff6d8'))): c.drawOval(skia.Rect.MakeLTRB(x - r, y - 14 - r * 2.2 - 4 * math.sin(t * 17 + k), x + r, y - 8), paint(cl))
def mashaal(c, t):
    sky(c, '#060a16', '#141d38'); X = [(0, -420), (2.6, -110), (4.4, -46), (13, -46)]; Y = [(5.6, 44), (6.2, 80), (11.2, 1500)]
    xo = kfl(t, X); xy = kfl(t, Y) if t > 5.6 else 44; view(c, kf(t, [(0, -330), (2.6, -40), (5.6, 0), (6.6, 160), (11, 1230)]), kf(t, [(0, 1.7), (6, 1.7), (9, 1.05)])); stars(c, 5, 160, -100)
    slab(c, -1200, 2600, 0, 1300, '#3a4664', '#1a2338')
    for i in range(7):
        x = 240 + i * 190; on = smooth((xy - x + 30) / 40) if t > 5.6 else 0; c.drawLine(x, 0, x, -170, paint('#59606f', stroke=8)); c.drawCircle(x, -182, 15, paint(mix('#39415a', '#ffe6a8', on)))
        if on: light_glow(c, x, -182, 190, .6 * on)
    slow = clamp((t - 1.5) / 2.5); po = run(phase_of(xo)) if t < 1.6 else walk(phase_of(xo) * 1.3, .6) if t < 4.4 else P(t=.25, ht=.1)
    po = dict(po); po.update(rs=lerp(1.9, 1.35, slow), re=.4, t=.15 + .22 * slow)
    if t > 6.3: po = blend(po, clap(t), smooth((t - 6.3) / .4)) if t < 8 else clap(t)
    J = man(c, po, xo, 0, 1, '#b9bec9', '#f2f2f2'); py = P(t=-.05, ht=0, rs=1.35 if t > 4.2 else .2, re=.2) if t < 5.8 else run(phase_of(xy)); 
    if t > 5.8: py.update(rs=2.2, re=.4)
    K = man(c, py, xy, 0, -1 if t < 5.7 else 1, glow=t > 5.6)
    u = smooth((t - 5.0) / .6); a = (J['rhd'][0] + xo, J['rhd'][1]); b = (K['rhd'][0] + xy, K['rhd'][1]); torch(c, lerp(a[0], b[0], u), lerp(a[1], b[1], u) - 12, t); c.restore()
# 13 --- BARF: iceberg, price of success
BW_ = [('SUBAH 5 BAJE', 0, 95), ('100 BAAR "NAHI"', -80, 160), ('UDHAAR', 130, 215), ('AKELE ROYA', -100, 275), ('TYOHAAR CHHODE', 50, 335), ('PHIR KOSHISH', -10, 400)]
def barf(c, t):
    d = smooth((t - 5.6) / 1.5); sky(c, '#0f2547', '#6fa6d6'); view(c, 0, kf(t, [(0, 1.7), (5.6, 1.7), (7.1, 1.02), (12.5, 1.08)]), 1190, kf(t, [(5.6, 0), (7.1, 210)]))
    rect(c, -1200, 0, 1200, 1600, paint(shader=skia.GradientShader.MakeLinear([(0, 0), (0, 900)], [col('#1d6aa5'), col('#04142b')])))
    poly(c, [(-150, 0), (-115, -70), (-60, -105), (60, -105), (110, -60), (150, 0)], paint('#f2fbff')); poly(c, [(20, -105), (60, -105), (110, -60), (150, 0), (60, 0)], paint('#c5e3f5'))
    poly(c, [(-150, 0), (150, 0), (300, 150), (330, 330), (180, 560), (0, 680), (-190, 545), (-330, 300), (-270, 120)], paint('#8fc6e8', 90 + 130 * d)); poly(c, [(150, 0), (300, 150), (330, 330), (180, 560), (0, 680), (60, 300)], paint('#5a9ac6', 60 + 110 * d))
    c.drawLine(-1200, 0, 1200, 0, paint('#d9f1ff', 200, stroke=6))
    for i, (s_, x, y) in enumerate(BW_): v = ease((t - 6.7 - i * .33) / .35); w(c, s_, x, y + 20 * (1 - v), 33, '#0b2440', 255 * v)
    man(c, cheer(abs(math.sin(t * 6))), -20, -105, 1, glow=True); trophy(c, 62, -105, .8, .5)
    for k, x in enumerate((-300, 300)): poly(c, [(x - 70, -6), (x + 70, -6), (x + 50, 26), (x - 50, 26)], paint('#8a5a2b')); crowd(c, point(t + k), x, -6, 1 if x < 0 else -1, 1, '#c9d3e6', .8)
    bub(c, -190, -235, 'Kismat achhi hai!', vis(t, 2.9, 5.4), 40, -60); bub(c, 200, -290, 'Setting hogi!', vis(t, 3.7, 5.4), 40, 60); c.restore()
# 14 --- PATANG: kite and string, family
def patang(c, t):
    sky(c, '#2a6fb8', '#f7c98a'); view(c, 0, .98, 1370); c.drawCircle(280, -560, 60, paint('#fff0b8')); light_glow(c, 280, -560, 260, .6)
    for i in range(6): x = -520 + i * 190; h = 70 + 40 * (i % 3); rect(c, x, -h, x + 150, 0, mix('#7a4a5a', '#a4604a', i / 6))
    slab(c, -900, 900, 0, 900, '#c98a4b', '#7a4a35')
    kx = kf(t, [(0, 60), (2.6, 130), (4.9, 100), (6.0, 220), (7.2, 250), (8.4, 250), (10.4, 120)]) + 14 * math.sin(t * 2.2); ky = kf(t, [(0, -470), (4.9, -500), (5.3, -520), (7.2, -34), (8.4, -34), (10.4, -640)], lambda u: clamp(u))
    cut = 4.95 < t < 8.5; J = girl(c, P(t=-.1, ht=-.35, ls=1.7, le=.5, rs=1.9 + .15 * math.sin(t * 5), re=.3) if not cut else P(t=0, ht=-.3 if t < 6.6 else .3, rs=.9, re=.3), -230, 0, 1, 1.15)
    man(c, P(t=-.05, ht=-.3, rs=1.4, re=.3) if t < 8.6 else P(t=-.1, ht=-.35, ls=1.7, le=.5, rs=1.9, re=.3), -330, 0, 1); hx, hy = -230 + J['rhd'][0] * 1.15, J['rhd'][1] * 1.15
    if not cut:
        q = skia.Path(); q.moveTo(hx, hy); q.quadTo((hx + kx) / 2 + 40, (hy + ky) / 2 + 90, kx, ky + 30); c.drawPath(q, paint('#ffffff', 230, stroke=3))
    else: q = skia.Path(); q.moveTo(hx, hy); q.quadTo(hx + 60, hy + 60, hx + 90, -6); c.drawPath(q, paint('#ffffff', 200, stroke=3))
    c.save(); c.translate(kx, ky); c.rotate(12 * math.sin(t * 2.4) if not cut else 340 * clamp((t - 5.2) / 2) + 20); poly(c, [(0, -62), (52, 0), (0, 62), (-52, 0)], paint('#e0262f')); poly(c, [(0, -62), (52, 0), (0, 62)], paint('#f5b81f')); c.drawLine(0, -62, 0, 62, paint('#20232c', stroke=3)); poly(c, [(0, 58), (15, 88), (-15, 88)], paint('#e0262f'))
    c.drawCircle(-14, -8, 5, paint('#ffffff')); c.drawCircle(14, -8, 5, paint('#20232c')); c.restore()
    bub(c, 60, -640, '"Dor mujhe rok rahi hai!"', vis(t, 2.2, 4.8), 42, 60); c.restore()
# 15 --- JAWAN: Army Day
def jawan(c, t):
    q = smooth((t - 3.2) / 2.2); sky(c, '#050a18', mix('#1d2340', '#24405f', q)); view(c, kf(t, [(0, 0), (3.2, 0), (5.6, 1300)]), kf(t, [(0, 1.45), (5.6, 1.6), (12.5, 1.75)]), 1200); stars(c, 9, 170, -140)
    for i in range(8): x = 620 + i * 190; h = 260 + 120 * ((i * 7) % 3); poly(c, [(x - 210, 0), (x, -h), (x + 210, 0)], paint('#2a3b58')); poly(c, [(x - 60, -h * .72), (x, -h), (x + 60, -h * .72), (x + 20, -h * .66), (x - 20, -h * .74)], paint('#dfe9f7'))
    slab(c, -900, 640, 0, 1300, '#4a5a50', '#1c2a28'); slab(c, 640, 2600, 0, 1300, '#eaf2fb', '#7f95b3')
    rect(c, -190, -210, 190, 0, '#5a3d3a'); poly(c, [(-230, -205), (0, -330), (230, -205)], paint('#8c4436')); light_glow(c, 0, -100, 250, .5); rrect(c, -130, -165, 130, -30, 6, paint('#f7cf86'))
    for k, (x, s) in enumerate(((-75, .52), (0, .42), (70, .5))): rrect(c, x - 34, -50, x + 34, -32, 8, paint(['#4f9be8', PINK, SAREE][k])); c.drawCircle(x - 24, -58, 12, paint(SKIN)); w(c, 'z', x - 6, -72 - 8 * ((t * .8 + k * .3) % 1), 18, '#5a3d3a')
    sx = 1300; r = np.random.default_rng(6)
    c.drawLine(sx + 125, 0, sx + 125, -330, paint('#d8dbe4', stroke=7)); flag(c, sx + 128, -328, 120, t)
    sal = smooth((t - 9.0) / .5); p = blend(P(t=0, ht=-.05, ls=.06, le=.05, rs=-.06, re=.05), P(t=0, ht=-.08, ls=.04, le=.05, rs=1.75, re=2.25), sal); J = person(c, p, sx, 0, '#5b6b3a', glow=t > 8.8)
    hx, hy = sx + J['head'][0], J['head'][1]; c.drawCircle(hx, hy, fd.HR, paint('#d9a066')); c.drawArc(skia.Rect.MakeLTRB(hx - 26, hy - 28, hx + 26, hy + 20), 180, 180, True, paint('#3f4d26'))
    for i in range(130): x = sx - 420 + (float(r.uniform(0, 840)) - t * 120) % 840; y = (float(r.uniform(0, 620)) + t * 130) % 620 - 600; c.drawCircle(x, y, float(r.uniform(1.5, 4)), paint('#ffffff', 200 * q))
    c.restore()
# 16 --- DUKAAN: the shop that opened every day
def dukaan(c, t):
    D = [(0, 1), (2.8, 30), (5.4, 99), (7.5, 100)]; n = [d for a, d in D if t >= a][-1]; a0 = [a for a, d in D if t >= a][-1]; u = t - a0; ok = n == 100
    sky(c, *(('#24508a', '#f3b36a') if ok else ('#1a2747', '#54648a'))); view(c, 0, 1.5 + .012 * u, 1215); slab(c, -900, 900, 0, 1300, '#8a7a66', '#3d352d')
    rect(c, -200, -330, 120, 0, '#6a3f35'); rect(c, -180, -240, 100, -80, '#2a1a18'); light_glow(c, -40, -200, 210, .55); 
    for i in range(3):
        for j in range(5): rrect(c, -170 + j * 54, -232 + i * 46, -134 + j * 54, -204 + i * 46, 5, paint(['#4f9be8', '#ffc23d', '#e0662f', '#5fae6a'][(i + j) % 4], 200))
    for i in range(8): poly(c, [(-215 + i * 44, -270), (-171 + i * 44, -270), (-180 + i * 46, -222), (-226 + i * 46, -222)], paint('#e0262f' if i % 2 else '#fff6e0'))
    pose = P(t=0, ht=-.1, ls=.8, le=.9, rs=.9, re=.8) if n < 99 else P(t=.2, ht=.5, ls=1.3, le=1.4, rs=1.4, re=1.3)
    if ok and t > 9.0: pose = P(t=-.05, ht=-.2, ls=.9, le=.4, rs=1.5, re=.2)
    man(c, pose, -50, -22, 1, '#ffc23d'); rect(c, -190, -84, 110, 0, '#8a5a2b'); rect(c, -200, -92, 120, -80, '#c98a4b')
    if not ok:
        for k in range(3): x = -420 + (u * 230 + k * 330) % 900; crowd(c, walk(phase_of(x) * 1.2), x, 30, 1, .9)
        bub(c, 180, -250, '"Band kar de dukaan."', vis(t, 5.6, 7.3), 40, -60)
    else:
        for k in range(4):
            x, p, f = mover(t, [(7.5 + k * .5, 520 + k * 90), (8.8 + k * .55, 165 + k * 74)]); (lady if k % 2 == 0 else man)(c, p if t < 8.9 + k * .55 else P(t=0, rs=1.3 if k == 0 else .1, re=.2), x, 24, -1)
        for k in range(5): f = clamp((t - 9.4 - k * .12) / .6); c.drawCircle(120 - 120 * f, -110 - 90 * math.sin(PI * f), 10, paint(GOLD, 255 * (0 < f < 1)))
    c.restore(); tag(c, 'DIN %d' % n, 540, 640, 50, '#0b1530', GOLD); f = max([0] + [1 - abs(t - a) / .13 for a, _ in D[1:]])
    if f: rect(c, 0, 0, W, H, paint('#000000', 255 * f))
# 17 --- SUNO: the talking balloon, listening
def suno(c, t):
    q = smooth((t - 5.6) / .8); sky(c, mix('#1a1530', '#123a5c', q), mix('#46305a', '#4fa39a', q)); view(c, 30, kf(t, [(0, 1.6), (5.4, 1.3), (7.5, 1.6)])); slab(c, -900, 900, 0, 1300, '#66779a', '#26324c')
    xc = kf(t, [(0, 80), (.8, 80), (5.3, 285), (6.6, 285), (8.0, 90)]); k = kf(t, [(0, .35), (5.35, 1)]); pop = t > 5.4
    if not pop:
        cx, cy, R = -70 + 70 * k, -250 - 60 * k, 55 + 150 * k; c.drawCircle(cx + 5 * math.sin(t * 30) * k, cy, R, paint('#ff6b5e')); poly(c, [(-105, -178), (-80, -186), (cx - 20, cy + R * .7), (cx - 60, cy + R * .6)], paint('#ff6b5e'))
        for i, s_ in enumerate(('BEST PRODUCT!', 'No. 1 COMPANY!', 'SCHEME BHI HAI!', 'AAJ HI LE LO!', 'SUNIYE TOH...')):
            if t > .3 + i: w(c, s_, cx, cy - R * .5 + i * R * .27, 8 + 19 * k)
    elif t < 5.9:
        for i in range(14): a = i / 14 * 2 * PI; d = 160 + 900 * (t - 5.4); c.drawCircle(math.cos(a) * d, -310 + math.sin(a) * d * .7, 14 * (1 - (t - 5.4) * 2), paint('#ff6b5e'))
    ps = P(t=.15, ht=0, rs=1.5 + .3 * math.sin(t * 14), re=.3, ls=1.2 - .3 * math.sin(t * 14), le=.6) if not pop else P(t=.12, ht=.15, rs=2.1, re=2.2, ls=.1, le=.2); hs = smooth((t - 9.6) / .4)
    if t > 9.6: ps = blend(ps, P(t=.12, rs=1.3, re=.1), hs)
    man(c, ps, -120, 0, 1, '#ff6b5e' if not pop else MAN); _, pw, f = mover(t, [(6.6, 285), (8.0, 90)]); 
    pl = P(t=-.2 - .15 * k, ht=.1, ls=2.0, le=1.9, rs=2.1, re=1.8) if not pop else pw if 6.6 < t < 8 else P(t=.1, rs=1.0 + .2 * math.sin(t * 8), re=.6)
    if t > 9.6: pl = P(t=.12, rs=1.3, re=.1)
    lady(c, pl, xc, 0, -1, '#3f8f6a'); bub(c, -90, -260, '"Aapko kya chahiye?"', vis(t, 6.0, 8.0), 42, -20); bub(c, 60, -262, '"Meri dikkat yeh hai..."', vis(t, 8.1, 9.8), 42, 50)
    if t > 9.9: v = ease((t - 9.9) / .3); tag(c, 'ORDER PAKKA', -15, -245, 34 * v + 1, '#1f8a4c')
    c.restore()
# 18 --- MAA KI GHADI: the clock that never stops
MG_ = [(0, 'SUBAH 5: CHAI'), (1.3, 'SUBAH 7: TIFFIN'), (2.5, 'DIN 10: OFFICE'), (3.7, 'SHAAM 5: HOMEWORK'), (4.8, 'RAAT 9: BARTAN'), (5.9, 'RAAT 11: KAL KI TAIYARI')]
def maaghadi(c, t):
    q = smooth((t - 7.6) / .8); sky(c, mix('#101a36', '#2e1a14', q), mix('#33406a', '#b0643c', q)); view(c, 0, kf(t, [(0, 1.6), (7.4, 1.6), (9, 1.5)]), 1210); slab(c, -900, 900, 0, 1300, '#7d6a5a', '#33292a')
    ang = lerp(0, 2 * PI * 6, clamp(t / 7.2)); c.drawCircle(0, -165, 200, paint('#f4f1e6', 40 + 30 * q)); c.drawCircle(0, -165, 200, paint('#f4f1e6', 170, stroke=9))
    for i in range(12): a = i * PI / 6; c.drawLine(178 * math.sin(a), -165 - 178 * math.cos(a), 192 * math.sin(a), -165 - 192 * math.cos(a), paint('#f4f1e6', 210, stroke=7))
    c.drawLine(0, -165, 165 * math.sin(ang), -165 - 165 * math.cos(ang), paint(GOLD, 230, stroke=8)); c.drawLine(0, -165, 105 * math.sin(ang / 12 + 2.6), -165 - 105 * math.cos(ang / 12 + 2.6), paint('#ffffff', 200, stroke=11))
    i = max(k for k, m in enumerate(MG_) if t >= m[0]); u = t - MG_[i][0]; b = math.sin(t * 13)
    tir = i / 5
    if t < 7.4:
        p = [P(t=.2, rs=1.3 + .15 * b, re=.4, ls=1.1, le=.5), P(t=.25, rs=1.2, re=.5 + .3 * b, ls=1.2, le=.5 - .3 * b), P(t=.15, ht=.2, rs=1.3, re=.3 + .15 * b, ls=1.25, le=.3 - .15 * b), P(t=.3, ht=.3, rs=1.1, re=.3 + .2 * b, ls=.4), P(t=.3, rs=1.3 + .3 * b, re=.5, ls=1.3, le=.6), P(t=.38, ht=.5, rs=1.1 + .15 * b, re=.6, ls=1.0, le=.7)][i]
        lady(c, p, -30, 0, 1); rect(c, 26, -88, 110, -78, '#8a5a2b'); rect(c, 34, -78, 42, 0, '#5d3d20'); rect(c, 94, -78, 102, 0, '#5d3d20')
        if i == 0: rrect(c, 46, -112, 88, -88, 5, paint('#b8c0cf')); [c.drawCircle(60 + 9 * math.sin(t * 4 + k), -126 - 26 * ((t + k * .3) % 1), 6, paint('#ffffff', 150 * (1 - (t + k * .3) % 1))) for k in range(3)]
        elif i == 1: rrect(c, 46, -116, 90, -88, 4, paint('#e0262f')); rrect(c, 56, -124, 80, -114, 3, paint('#ffc23d'))
        elif i == 2: poly(c, [(44, -90), (96, -90), (108, -132), (58, -132)], paint('#9ad3ff')); light_glow(c, 78, -110, 80, .5, '#9ad3ff')
        elif i == 3: girl(c, chairsit(.4), 150, 0, -1, .68); rect(c, 60, -94, 104, -88, '#f4f1e6')
        elif i == 4: [c.drawOval(skia.Rect.MakeLTRB(48, -98 - k * 9, 104, -88 - k * 9), paint('#dfe5f0')) for k in range(4)]
        else: rrect(c, 50, -108, 100, -88, 4, paint('#5fae6a')); rrect(c, 58, -124, 92, -108, 4, paint('#4f9be8'))
        tag(c, MG_[i][1], 0, 46, 28, '#0b1530', GOLD)
    else:
        rect(c, -90, -56, -40, 0, '#6a4a35'); lady(c, blend(P(t=.3, ht=.4), chairsit(-.15), smooth((t - 7.9) / .6)), -40, 0, 1); x = kf(t, [(7.4, 330), (8.5, 75)]); man(c, P(t=.15, rs=1.25, re=.2) if t > 8.5 else walk(phase_of(x)), x, 0, -1); rrect(c, x - 74, -124, x - 52, -100, 4, paint('#fff6e0'))
        x2 = kf(t, [(7.7, -380), (8.9, -150)]); girl(c, P(t=.3, rs=1.6 + .2 * math.sin(t * 9), re=.4, ls=1.5, le=.4) if t > 8.9 else walk(phase_of(x2)), x2, 0, 1, .72); bub(c, 90, -250, '"Aaj aap baitho."', vis(t, 8.7, 11.0), 42, 0)
    c.restore()
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fd4b.py')).read())
