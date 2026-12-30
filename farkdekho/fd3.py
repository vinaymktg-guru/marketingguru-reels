#!/usr/bin/env python3
"""FARK DEKHO 2.0 – story episodes 3-6. python3 farkdekho/fd3.py maa|patthar|pul|nahi [--still t1,t2]"""
import sys, os, math, subprocess, wave
import numpy as np, skia
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fd, music2 as m2, fd2
from fd import *
from fd2 import MB, cam, vis, big, sky, brand, follow, slab, GOLD, WHITE, RED
PINK, SAREE, MAN = '#ff7fa8', '#b8325e', '#4f9be8'

def hairdo(c, J, p, face, cl, kind, A=255):
    hx, hy = J['head']; c.save(); c.translate(hx, hy); c.scale(face, 1); c.rotate(57 * (p['t'] + p['ht']) * .6)
    c.drawArc(skia.Rect.MakeLTRB(-23, -25, 23, 21), 150, 195, True, paint(cl, A))
    if kind == 'bun': c.drawCircle(-24, -6, 11, paint(cl, A))
    if kind == 'pony':
        q = skia.Path(); q.moveTo(-18, -8); q.cubicTo(-44, -10, -40, 24, -50, 36); c.drawPath(q, paint(cl, A, stroke=13))
    c.restore()
def person(c, p, x, g, body, hair='#17181f', kind=None, dress=None, face=1, s=1., yoff=0, a=1., glow=False, rot=0):
    c.save(); c.translate(x, g); c.scale(s, s); J = place(p, 0, 0, face, rot, yoff)
    draw_fig(c, J, body, a, glow=glow)
    if dress:
        q = skia.Path(); q.moveTo(*J['hip'])
        for k in ('lkn', 'lft', 'rft', 'rkn'): q.lineTo(*J[k])
        q.close(); c.drawPath(q, paint(dress, 255 * a)); c.drawPath(q, paint(dress, 255 * a, stroke=24))
        c.drawLine(*J['hip'], *J['neck'], paint(dress, 255 * a, stroke=22))
        for sd in 'lr':
            c.drawLine(*J['sh'], *J[sd + 'el'], paint(dress if sd == 'r' else mix(dress, '#000000', .25), 255 * a, stroke=15))
    if kind: hairdo(c, J, p, face, hair, kind, 255 * a)
    elif hair != body and kind is not None: pass
    c.restore(); return J
def male_hair(c, J, p, face, cl, x, g, s=1.):
    c.save(); c.translate(x, g); c.scale(s, s); c.drawCircle(*J['head'], fd.HR, paint('#ffd9c2')); hairdo(c, J, p, face, cl, 'short'); c.restore()
def man(c, p, x, g, face=1, body=MAN, hair='#17181f', **k):
    J = person(c, p, x, g, body, face=face, **k); male_hair(c, J, p, face, hair, x, g, k.get('s', 1.)); return J
def bubble(c, x, y, s, v, size=44, bg='#fff6e0', fg='#1a1426', tail=0):
    if v <= 0: return
    f = font('b', size); w = f.measureText(s) / 2 + 34; k = .8 + .2 * ease(v); c.save(); c.translate(x, y); c.scale(k, k)
    q = skia.Path(); q.moveTo(tail - 18, 30); q.lineTo(tail + 18, 30); q.lineTo(tail * 1.25, 78); q.close(); c.drawPath(q, paint(bg, 255 * v))
    rrect(c, -w, -size * .95, w, size * .8, 30, paint(bg, 255 * v)); text(c, s, 0, size * .3, 'b', size, fg, 255 * v, shadow=False); c.restore()
def shade(c, h=640): c.drawRect(skia.Rect.MakeWH(W, h), paint(shader=skia.GradientShader.MakeLinear([(0, 0), (0, h)], [col('#050914', 235), col('#050914', 0)])))
def sit(t=0): return P(t=.16, ht=.12, lt=1.35, lk=2.35, rt=1.25, rk=2.2, ls=.75, le=.9, rs=.9, re=.8)

# ------------------------------------------------------------ EP 3 MAA
def roti(c, x, y, n=1):
    c.drawOval(skia.Rect.MakeLTRB(x - 44, y - 11, x + 44, y + 9), paint('#c9d0dc')); c.drawOval(skia.Rect.MakeLTRB(x - 34, y - 12, x + 34, y + 3), paint('#8d95a5'))
    if n: c.drawOval(skia.Rect.MakeLTRB(x - 27, y - 15, x + 27, y - 2), paint('#e9bf77')); c.drawCircle(x - 7, y - 9, 3, paint('#a8733a')); c.drawCircle(x + 10, y - 7, 2.5, paint('#a8733a'))
def shawl(c, J, cl='#e0672f', a=1.):
    q = skia.Path(); hx, hy = J['head']; q.moveTo(hx, hy - 27); q.cubicTo(hx - 48, hy - 10, J['hip'][0] - 62, J['hip'][1] - 50, J['hip'][0] - 46, J['hip'][1] + 14)
    q.lineTo(J['hip'][0] + 34, J['hip'][1] + 14); q.cubicTo(J['hip'][0] + 50, J['hip'][1] - 40, hx + 18, hy + 30, hx + 4, hy + 20); q.cubicTo(hx - 20, hy + 14, hx - 16, hy - 10, hx, hy - 27); q.close()
    c.drawPath(q, paint(cl, 255 * a))
def maa_frame(c, t):
    b = 0 if t < 3.7 else 1 if t < 6.7 else 2 if t < 9.7 else 3; u = t - [0, 3.7, 6.7, 9.7][b]
    sky(c, *[('#1c1220', '#4a2a2c'), ('#0a1530', '#1d3560'), ('#0d0f22', '#2a2145'), ('#2a1a18', '#8a5230')][b])
    z = 2.0 + .05 * u; c.save(); cam(c, 0, -60, z, 540, 1090)
    if b == 1:   # window with cold wind
        r = np.random.default_rng(2)
        for i in range(60):
            x = (float(r.uniform(-400, 400)) + u * 190 + 400) % 800 - 400; y = float(r.uniform(-460, 0)) + 14 * math.sin(u * 3 + i); c.drawCircle(x, y, float(r.uniform(1.5, 4)), paint('#ffffff', 170))
    slab(c, -900, 900, 0, 900, '#7d5a48' if b in (0, 3) else '#4d5a80', '#3b2b2e' if b in (0, 3) else '#232c4a')
    if b != 1: light_glow(c, 0, -310, 300, .55)
    kid = [.55, .62, .72, 1.0][b]; grey = '#17181f' if b < 3 else '#eef0f3'
    if b == 0:
        g = smooth((u - 1.0) / .8); pm = sit(); pm.update(rs=lerp(.9, 1.45, vis(u, .8, 2.3, .4)), re=.2); person(c, pm, -120, 0, '#e2a63c', grey, 'bun', SAREE)
        pk = sit(); pk['ht'] = -.2 if u > 1.9 else .3; person(c, pk, 135, 0, '#e2a63c', '#17181f', 'pony', PINK, -1, kid)
        roti(c, lerp(-42, 68, g), -8)
        if u > 0: roti(c, -42, -8, 0) if g > .9 else None
    elif b == 1:
        g = smooth((u - .5) / .6); q = .06 * math.sin(u * 55) * g
        pm = blend(sit(), P(t=.4 + q, ht=.35 + q, lt=1.35, lk=2.35, rt=1.25, rk=2.2, ls=1.2 + q, le=1.7, rs=1.3 + q, re=1.6), smooth((u - 1.3) / .4)); 
        if .3 < u < 1.4: pm.update(rs=1.5, re=.1)
        Jm = person(c, pm, -95, 0, '#e2a63c', grey, 'bun', SAREE)
        Jk = person(c, sit(), 110, 0, '#e2a63c', '#17181f', 'pony', PINK, -1, kid)
        c.save()
        if g < 1: c.translate(lerp(-95, 110, g), -70 * math.sin(PI * g)); c.scale(lerp(1, -kid, g) if abs(lerp(1, -kid, g)) > .05 else .05, lerp(1, kid, g)); shawl(c, place(sit(), 0, 0))
        else: c.translate(110, 0); c.scale(-kid, kid); shawl(c, place(sit(), 0, 0))
        c.restore()
    elif b == 2:
        dr = max(0, math.sin(u * 2.6 - .6)) ** 3
        pm = sit(); pm.update(t=.3, ht=.25 + .7 * dr, rs=1.25, re=.35 + .2 * math.sin(u * 22) * (1 - dr), ls=1.15, le=.4); person(c, pm, -125, 0, '#e2a63c', grey, 'bun', SAREE)
        c.drawRect(skia.Rect.MakeLTRB(-62, -40, 12, -6), paint('#6a4a35')); rrect(c, -46, -82, 0, -66, 6, paint('#20232c')); c.drawRect(skia.Rect.MakeLTRB(-46, -80, -34, -40), paint('#20232c')); y = -52 + 6 * math.sin(u * 22) * (1 - dr); c.drawLine(-8, -68, -8, y, paint('#dfe5f0', stroke=4))
        c.drawCircle(10, -74, 13, paint('#c9d0dc', stroke=5))
        pk = sit(); pk.update(t=.35, ht=.5); person(c, pk, 150, 0, '#e2a63c', '#17181f', 'pony', PINK, -1, kid); c.drawRect(skia.Rect.MakeLTRB(62, -14, 112, -6), paint('#f4f1e6')); c.drawLine(87, -14, 87, -6, paint('#888888', stroke=2))
        c.drawCircle(150, -285, 36, paint('#f4f1e6')); c.drawCircle(150, -285, 36, paint('#20232c', stroke=5)); a = u * 5
        c.drawLine(150, -285, 150 + 26 * math.sin(a), -285 - 26 * math.cos(a), paint('#20232c', stroke=4)); c.drawLine(150, -285, 150 + 16 * math.sin(a / 12), -285 - 16 * math.cos(a / 12), paint('#20232c', stroke=5))
    else:
        g = smooth((u - 1.3) / .8); near = smooth((u - 3.4) / .7)
        pm = sit(); pm.update(t=.3, ht=.25 - .55 * smooth((u - 1.9) / .4)); Jm = person(c, pm, -110, 0, '#e2a63c', grey, 'bun', SAREE)
        pk = sit(); pk.update(rs=lerp(.9, 1.5, max(vis(u, 1.1, 2.6, .4), near)), re=.2, t=.16 + .25 * near); person(c, pk, lerp(135, 62, near), 0, '#e2a63c', '#17181f', 'pony', PINK, -1, kid)
        roti(c, lerp(45, -32, g), -8)
        if near > 0: c.save(); c.translate(-110, 0); shawl(c, place(pm, 0, 0), a=near); c.restore()
    c.restore(); shade(c); brand(c)
    f = max([0] + [1 - abs(t - x) / .14 for x in (3.7, 6.7)] + [1 - abs(t - 9.7) / .3])
    if f > 0: c.drawRect(skia.Rect.MakeWH(W, H), paint('#000000' if t < 8 else '#fff3cf', 255 * f))
    big(c, t + .25, 0, 2.0, [[('MAA ROZ EK', WHITE)], [('JHOOTH ', RED), ('BOLTI THI.', WHITE)]], 385, 118)
    for i, (a, e) in enumerate(((1.85, 3.6), (3.8, 6.6), (6.8, 9.5))): big(c, t, a, e, [[('JHOOTH #%d' % (i + 1), RED)]], 400, 112)
    bubble(c, 400, 640, '"Mujhe bhookh nahi hai."', vis(t, 1.95, 3.6), tail=-60)
    bubble(c, 420, 640, '"Mujhe thand nahi lagti."', vis(t, 4.6, 6.6), tail=-60)
    bubble(c, 420, 640, '"Main thaki nahi hoon."', vis(t, 7.4, 9.55), tail=-80)
    big(c, t, 9.95, 11.3, [[('SAALON BAAD...', GOLD)]], 400, 108)
    big(c, t, 11.4, 14.0, [[('WAHI JHOOTH', RED)], [('AAJ BETI NE BOLA.', WHITE)]], 385, 110)
    bubble(c, 640, 640, '"Maa, mujhe bhookh nahi hai."', vis(t, 11.5, 14.0), tail=90)
    big(c, t, 14.1, 99, [[('MAA KA KARZ NAHI,', WHITE)], [('PYAAR LAUTAO.', GOLD)]], 385, 112)
    follow(c, t, 14.7, 'MAA KO BHEJO. BAS AISE HI.')

# ------------------------------------------------------------ EP 4 PATTHAR
WD = ['NAHI HOGA', 'LOG HASENGE', 'UMAR NIKAL GAYI', 'LADKI HO', 'LOG KYA KAHENGE']; BW, BH = 210, 66
TL = [1.1, 2.5, 3.8, 5.0, 6.2]
def patthar_frame(c, t):
    q = smooth((t - 7.4) / 1.5); sky(c, mix('#141026', '#26396e', q), mix('#3a2140', '#f08a4b', q))
    tops = [(-150, 0)] + [(100 + i * BW, -(i + 1) * BH) for i in range(5)]
    keys = [(0, -260), (.8, -90)]; 
    for i in range(5): keys += [(TL[i] + .35, tops[i][0] + (60 if i == 0 else 0)), (TL[i] + .8, tops[i + 1][0])]
    x = kf(t, keys); lvl = 0; yo = 0; climb_ = False
    for i in range(5):
        a, b = TL[i] + .35, TL[i] + .8
        if t >= b: lvl = tops[i + 1][1]
        elif t > a: u = (t - a) / (b - a); lvl = lerp(tops[i][1], tops[i + 1][1], smooth(u * 1.4)); yo = 34 * math.sin(PI * u); climb_ = True
    cx = kf(t, [(7.3, x + 30), (8.8, 470)]) if t > 7.3 else x + 30; cy = kf(t, [(7.3, lvl - 100), (8.8, -190)]) if t > 7.3 else lvl - 100; z = kf(t, [(0, 1.8), (7.3, 1.7), (8.8, .72)])
    shake = 9 * sum(math.exp(-(t - a) * 9) * math.sin((t - a) * 70) for a in TL if a < t < a + .6)
    c.save(); cam(c, cx, cy + shake / z, z, 540, 1090)
    sy = lerp(300, -560, q); light_glow(c, 1040, sy, 420, .8 * q, '#ffd27a'); c.drawCircle(1040, sy, 105, paint('#ffe6a8', 255 * q))
    slab(c, -2000, 3000, 0, 1600, '#6a5a86', '#2c2442')
    for i in range(3):  # the crowd
        p = point(t + i); p['rs'] = 1.75 + .2 * math.sin(t * 9 + i * 2)
        if t > 8.4: p = blend(p, P(t=-.12, ht=-.5), smooth((t - 8.4) / .5))
        draw_fig(c, place(p, -400 - 72 * i, 0, 1), '#5d5a70')
    for i in range(5):
        a = TL[i]; d = t - (a - .32)
        if d < 0: continue
        fall = clamp(d / .32); l = 100 + i * BW - BW / 2; top = -(i + 1) * BH - 700 * (1 - fall ** 2); lit = smooth((t - TL[i] - .75) / .3)
        c.drawRect(skia.Rect.MakeLTRB(l + 2, top, l + BW - 2, top + (i + 1) * BH), paint(mix('#4a4658', '#a9792f', lit)))
        for k in range(1, i + 1): c.drawLine(l + 2, top + k * BH, l + BW - 2, top + k * BH, paint('#000000', 70, stroke=3))
        c.drawRect(skia.Rect.MakeLTRB(l + 2, top, l + BW - 2, top + 9), paint(mix('#77728c', '#ffd27a', lit)))
        text(c, WD[i], l + BW / 2, top + 46, 'b', 20.5 if len(WD[i]) > 12 else 26, WHITE, shadow=False)
        e = t - a
        if 0 < e < .45:
            for k in range(8): c.drawCircle(l + BW * k / 7 + (k - 3.5) * 60 * e, -8 - 60 * e * (k % 3), 13 * (1 - e / .45), paint('#b9b3c9', 170 * (1 - e / .45)))
    near = any(a - .3 < t < a + .3 for a in TL); p = run(1.0) if climb_ else cover() if near else run(phase_of(x))
    if t > 7.1: p = blend(stand(), P(t=-.05, ht=-.25, ls=-1.3, le=-.1, rs=1.4, re=.1), smooth((t - 7.4) / .7))
    person(c, p, x, lvl, WHITE, '#1b1420', 'pony', PINK, 1, .95, yo, glow=True)
    if t > 9.6:   # a little girl starts up the same steps
        prog = (t - 9.6) / 1.15; i = min(int(prog), 3); f = clamp(prog - i) if prog < 4 else 1; gx = lerp(tops[i][0], tops[i + 1][0], smooth(f)); gy = lerp(tops[i][1], tops[i + 1][1], smooth(f * 1.5))
        person(c, run(phase_of(gx) * 1.6), gx, gy, WHITE, '#1b1420', 'pony', '#ffc23d', 1, .6, 40 * math.sin(PI * f))
    c.restore(); shade(c); brand(c)
    big(c, t + .25, 0, 2.6, [[('LOGON NE USPAR', WHITE)], [('PATTHAR ', RED), ('PHENKE.', WHITE)]], 385, 116)
    big(c, t, 2.75, 5.0, [[('WOH RUKI NAHI.', GOLD)]], 415, 112)
    big(c, t, 5.1, 7.3, [[('AUR BADE ', WHITE), ('PATTHAR.', RED)]], 415, 108)
    big(c, t, 7.7, 10.2, [[('PATTHAR UNKE.', WHITE)], [('SEEDHI USKI.', GOLD)]], 385, 122)
    big(c, t, 10.35, 99, [[('AB USPE AUR BHI', WHITE)], [('CHADHENGE.', GOLD)]], 385, 116)
    follow(c, t, 11.3, 'JISSE LOG ROKTE HAIN, USE BHEJO')

# ------------------------------------------------------------ EP 5 PUL
def pul_frame(c, t):
    sky(c, '#0b1430', mix('#3b1f3f', '#d9774a', smooth((t - 9.2) / 1.5)))
    d = kf(t, [(0, 62), (.7, 62), (1.1, 105), (2.3, 105), (2.7, 175), (3.9, 175), (4.3, 270), (5.3, 270), (6.0, 340), (11.2, 340)])
    z = kf(t, [(0, 2.0), (.7, 2.0), (6.0, 1.02), (10.4, 1.02), (11.6, 1.75)])
    walk_ = kf(t, [(9.3, 0), (11.2, 1)]); c.save(); cam(c, 0, -80, z, 540, 1080)
    e = d - 40
    for sd in (-1, 1):
        l, r = (-3000, -e) if sd < 0 else (e, 3000); c.drawRect(skia.Rect.MakeLTRB(l, 0, r, 1500), paint(shader=skia.GradientShader.MakeLinear([(0, 0), (0, 700)], [col('#5a4a78'), col('#15122a')]))); c.drawRect(skia.Rect.MakeLTRB(l, 0, r, 12), paint('#a99ad0'))
    if e > 30: c.drawRect(skia.Rect.MakeLTRB(-e, 420, e, 1500), paint(shader=skia.GradientShader.MakeLinear([(0, 420), (0, 800)], [col('#060814', 0), col('#060814', 255)])))
    for sd, a, w, cl in ((-1, 7.6, 'GALTI MERI BHI THI', MAN), (1, 8.4, 'MERI BHI', PINK)):  # the two halves of the bridge
        u = ease((t - a) / .55)
        if u <= 0: continue
        x0, x1 = sorted((sd * e, sd * e * (1 - u))); c.drawRect(skia.Rect.MakeLTRB(x0, -4, x1, 40), paint(cl)); c.drawRect(skia.Rect.MakeLTRB(x0, -4, x1, 4), paint('#ffffff', 150))
        if u > .6: text(c, w, sd * e / 2, 29, 'b', 26 if sd < 0 else 30, WHITE, 255 * clamp((u - .6) / .3), shadow=False)
    xm = lerp(-d, -34, walk_); xw = -xm; walking = 9.3 < t < 11.15
    turns = ((.7, -1), (2.3, 1), (3.9, -1), (4.9, 1))
    for sd, x, fn in ((-1, xm, man), (1, xw, None)):
        face = -sd; sh = max([0] + [vis(t, a, a + .85, .12) for a, s_ in turns if s_ == sd]); p = blend(P(t=-.05, ls=.3, le=.9, rs=.35, re=.8), P(t=.28, ht=.1, ls=-.5, le=.3, rs=1.5, re=.15), sh)
        if 5.6 < t < 9.3: p = blend(p, P(t=.15, ht=.6), smooth((t - 5.6) / .6)); face = sd if t < 7.2 else -sd
        if (sd < 0 and t > 7.4) or (sd > 0 and t > 8.2): p = P(t=.1, ht=0, rs=1.3, re=.1)
        if walking: p = walk(phase_of(x) * 1.2)
        if t >= 11.15: p = P(t=.2, ht=.12, ls=1.25, le=.5, rs=1.35, re=.5)
        g = 0 if abs(x) > e else -4
        if fn: man(c, p, x, g, face)
        else: person(c, p, x, g, '#ffd9c2', '#1b1420', 'pony', PINK, face)
    if t > 11.3:
        u = ease((t - 11.3) / .4); c.save(); c.translate(0, -290 - 8 * math.sin(t * 4)); c.scale(u * 1.5, u * 1.5); h = skia.Path(); h.moveTo(0, 22); h.cubicTo(-52, -14, -22, -44, 0, -18); h.cubicTo(22, -44, 52, -14, 0, 22); c.drawPath(h, paint('#ff4d6d')); c.restore()
    c.restore(); shade(c); brand(c)
    for (a, sd), w, s_ in zip(turns, ('"TUM HAMESHA...!"', '"TUM KABHI NAHI...!"', '"GALTI TUMHARI HAI!"', '"NAHI, TUMHARI!!"'), (42, 48, 54, 62)):
        bubble(c, 540 + sd * (190 if s_ < 50 else 130), 660, w, vis(t, a, a + (.95 if s_ == 54 else 1.15), .1), s_, '#ff5a5f', WHITE, tail=sd * 60)
    big(c, t + .25, 0, 2.6, [[('JITNA ', WHITE), ('CHILLAYE', RED)], [('UTNA DOOR GAYE.', WHITE)]], 385, 114)
    big(c, t, 2.75, 5.5, [[('AUR ', WHITE), ('DOOR...', RED)]], 415, 118)
    big(c, t, 5.7, 7.4, [[('EGO JEET GAYA.', RED)], [('RISHTA HAAR GAYA.', WHITE)]], 385, 112)
    big(c, t, 7.55, 10.9, [[('PHIR KISI NE', WHITE)], [('PEHLE BOLA.', GOLD)]], 385, 116)
    big(c, t, 11.05, 99, [[('SORRY CHHOTA NAHI,', WHITE)], [('PUL ', GOLD), ('BANATA HAI.', WHITE)]], 385, 110)
    follow(c, t, 11.8, 'JISSE BAAT BAND HAI, USE BHEJO')

# ------------------------------------------------------------ EP 6 NAHI
def nahi_frame(c, t):
    br = smooth((t - 8.6) / .7); sky(c, mix('#120d18', '#123a5c', br), mix('#33202c', '#3fa3a0', br))
    HT = kf(t, [(0, 252), (.9, 252), (1.15, 226), (2.5, 226), (2.75, 198), (4.1, 198), (4.35, 168), (5.7, 168), (5.95, 136), (8.0, 136), (8.6, 262)])
    z = kf(t, [(0, 1.75), (5.95, 1.7), (7.9, 1.7), (8.9, 1.55), (13, 1.5)]); sh = 8 * sum(math.exp(-(t - a) * 9) * math.sin((t - a) * 70) for a in (1.12, 2.72, 4.32, 5.92, 8.55) if a < t < a + .6)
    c.save(); cam(c, 0, -110 + sh / z, z, 540, 1070)
    if br: light_glow(c, 0, -150, 420, .6 * br, '#bff5ea')
    slab(c, -900, 900, 0, 900, mix('#6b5566', '#8fe0d0', br), mix('#33262f', '#1f5e66', br))
    lv = [('THODA ADJUST KARO', .9), ('CHUP RAHO', 2.5), ('SAB KARTE HAIN', 4.1), ('"HAAN" BOL DO', 5.7)]
    k = clamp((252 - HT) / 116)
    lo = blend(stand(), P(t=.5, ht=.35, lt=.35, lk=.75, rt=.45, rk=.95, ls=.5, le=.5, rs=.6, re=.5), smooth(k * 2))
    if k > .5: lo = blend(P(t=.5, ht=.35, lt=.35, lk=.75, rt=.45, rk=.95, ls=.5, le=.5, rs=.6, re=.5), P(t=.85, ht=.5, lt=1.0, lk=1.95, rt=1.2, rk=2.1, ls=.9, le=.4, rs=1.0, re=.4), smooth(k * 2 - 1))
    up = smooth((t - 8.0) / .55); p = blend(lo, lift(), up)
    if t > 9.0: p = blend(lift(), P(t=-.06, ht=-.12, ls=-.5, le=1.3, rs=.5, re=-1.3), smooth((t - 9.0) / .5))
    q = .03 * math.sin(t * 40) * k * (t < 8); p = dict(p); p['t'] += q
    man(c, p, -118, 0, 1, glow=t > 8.4); person(c, p, 118, 0, '#ffd9c2', '#1b1420', 'pony', PINK, -1, glow=t > 8.4)
    Jt = place(p, 0, 0); tops_ = [Jt['head'][1] - 28] + ([Jt['lhd'][1] - 8, Jt['rhd'][1] - 8] if t > 7.9 else []); HT = max(HT if t < .9 else 0, -min(tops_))
    for i, (w, a) in enumerate(lv):   # stacked slabs pressing down
        u = clamp((t - a) / .25)
        if u <= 0: continue
        y = -HT - 60 - i * 62 - 500 * (1 - u * u); e = max(0, t - 8.6)
        for sd in (-1, 1):
            c.save(); c.translate(sd * (150 + e * (420 + 90 * i)), y + 31 - e * (520 + 60 * i) + 1300 * e * e); c.rotate(sd * e * (150 + 40 * i)); 
            c.drawRect(skia.Rect.MakeLTRB(-150, -29, 150, 29), paint('#7b3142' if i % 2 else '#8d3a3f')); c.drawRect(skia.Rect.MakeLTRB(-150, -29, 150, -23), paint('#d46a6f')); c.restore()
        if e == 0: text(c, w, 0, y + 42, 'b', 29, WHITE, shadow=False)
    c.restore(); shade(c); brand(c)
    f = max(0, 1 - abs(t - 8.6) / .13)
    if f: c.drawRect(skia.Rect.MakeWH(W, H), paint('#ffffff', 220 * f))
    big(c, t + .25, 0, 2.4, [[('HAR "HAAN" PE', WHITE)], [('THODA AUR JHUKE.', RED)]], 385, 114)
    big(c, t, 2.55, 5.6, [[('SABKO ', WHITE), ('KHUSH ', GOLD), ('RAKHA.', WHITE)]], 415, 110)
    big(c, t, 5.8, 7.75, [[('KHUD ', WHITE), ('GAYAB', RED), (' HO GAYE.', WHITE)]], 415, 110)
    big(c, t, 7.95, 9.7, [[('"NAHI."', GOLD)]], 420, 170)
    big(c, t, 9.85, 99, [[('NAHI BOLNA BADTAMEEZI NAHI,', WHITE)], [('SELF-RESPECT HAI.', GOLD)]], 385, 112)
    follow(c, t, 10.8, 'JO SABKO "HAAN" BOLTA HAI, USE BHEJO')

# ------------------------------------------------------------ audio
CH = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]; UP = [[53, 57, 60], [55, 59, 62], [48, 52, 55, 60], [57, 60, 64]]
def audio(dur, secs, ev, key=0, seed=1):
    SR = m2.SR; N = int(dur * SR); rng = np.random.default_rng(seed); mus = np.zeros(N); fx = np.zeros(N); T = np.arange(N) / SR
    def note(t0, n, d, v): m2.add(mus, t0 * SR, m2.piano_note(m2.midi(n + key), d, v))
    def drum(t0, v):
        q = np.arange(int(.8 * SR)) / SR; m2.add(mus, t0 * SR, np.sin(2 * np.pi * np.cumsum(48 + 90 * np.exp(-q * 18)) / SR) * np.exp(-q * 6) * v)
    for a, b, mood in secs:
        beat = dict(soft=.66, tense=.36, lift=.5)[mood]; i = 0; t0 = a
        while t0 < b - .1:
            ch = (UP if mood == 'lift' else CH)[(i // 4) % 4]
            if i % 4 == 0:
                e = min(b, t0 + 4 * beat); m = (T >= t0) & (T < e + .6); q = T[m] - t0; en = np.clip(q / .4, 0, 1) * np.clip((e + .6 - t0 - q) / .6, 0, 1)
                mus[m] += m2.lp(sum(m2.saw(m2.midi(n + key), q) for n in ch), 1900) * en * dict(soft=.035, tense=.05, lift=.07)[mood]
            if mood == 'soft': note(t0, [ch[0] + 12, ch[2] + 12, ch[1] + 24, ch[2] + 12][i % 4], 2.4, .55)
            elif mood == 'tense': note(t0, ch[i % 3], .8, .5); drum(t0, .7 if i % 2 == 0 else .35)
            else:
                note(t0, ch[i % 3] + 24, 1.8, .55); note(t0 + beat / 2, ch[(i + 1) % 3] + 12, 1.4, .4); drum(t0, .8 if i % 2 == 0 else .4)
            t0 += beat; i += 1
    for k, a in ev: m2.add(fx, a * SR, fd.sfx(k, rng))
    n = int(SR * 2); ir = np.random.default_rng(3).standard_normal(n) * np.exp(-np.linspace(0, 6, n)); ir = m2.lp(ir, 5000); ir /= np.sqrt((ir ** 2).sum())
    L = 1 << (N + n).bit_length(); wet = np.fft.irfft(np.fft.rfft(mus, L) * np.fft.rfft(ir, L), L)[:N]
    o = mus + .3 * wet; o = np.tanh((o / np.abs(o).max() * 1.1 + fx * .4) * 1.2) * np.clip((dur - T) / .25, 0, 1); return np.stack([o, o], 1) * .9
CFG = dict(
    maa=(3, maa_frame, 17.0, [(0, 9.6, 'soft'), (9.8, 14, 'soft'), (14.05, 17, 'lift')], [('whoosh', 4.1), ('chime', 9.7), ('chime', 14.1)], -2),
    patthar=(4, patthar_frame, 14.0, [(0, 7.2, 'tense'), (7.5, 14, 'lift')], [('slam', a) for a in TL] + [('whoosh', a + .35) for a in TL] + [('chime', 7.7)], 0),
    pul=(5, pul_frame, 14.6, [(0, 5.5, 'tense'), (5.7, 9.2, 'soft'), (9.3, 14.6, 'lift')], [('no', a) for a in (.7, 2.3, 3.9, 4.9)] + [('rumble', a) for a in (.8, 2.4, 4.0)] + [('thud', 8.1), ('thud', 8.9), ('chime', 11.3)], 3),
    nahi=(6, nahi_frame, 13.8, [(0, 5.9, 'tense'), (8.6, 13.8, 'lift')], [('slam', a) for a in (1.12, 2.72, 4.32, 5.92, 8.55)] + [('chime', 9.0)], 2))
def main():
    k = sys.argv[1]; n, fn, dur, secs, ev, key = CFG[k]; s = skia.Surface(W, H); c = s.getCanvas()
    def fr(t): c.save(); c.clear(col('#0a1226')); fn(c, t); c.restore(); return s.toarray(colorType=skia.kRGBA_8888_ColorType)
    from PIL import Image
    if len(sys.argv) > 2:
        ts = [float(x) for x in sys.argv[3].split(',')]; sh = Image.new('RGB', (324 * 6, 576 * -(-len(ts) // 6)))
        for i, t in enumerate(ts): sh.paste(Image.fromarray(fr(t)[..., :3]).resize((324, 576)), (324 * (i % 6), 576 * (i // 6)))
        sh.save('out/%s_sheet.jpg' % k, quality=88); return
    with wave.open('/tmp/%s.wav' % k, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(m2.SR); w.writeframes((np.clip(audio(dur, secs, ev, key, n), -1, 1) * 32767).astype('<i2').tobytes())
    out = 'out/%sfark-dekho-ep%02d-%s.mp4' % ('mb-' if MB else '', n, k)
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', '%dx%d' % (W, H), '-r', '30', '-i', '-', '-i', '/tmp/%s.wav' % k, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-level', '4.1', '-af', 'loudnorm=I=-14:TP=-1.5', '-ar', '44100', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for i in range(int(dur * 30)): p.stdin.write(fr(i / 30).tobytes())
    p.stdin.close(); p.wait(); print(out)
if __name__ == '__main__': main()
