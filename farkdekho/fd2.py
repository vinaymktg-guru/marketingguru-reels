#!/usr/bin/env python3
"""FARK DEKHO 2.0 pilots: single-camera stories with a zoom-out reveal.
python3 farkdekho/fd2.py papa|wheel [--still t1,t2,...]"""
import sys, os, math, subprocess, wave
import numpy as np, skia
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fd, music2 as m2
MB = os.environ.get('BRAND') == 'mb'   # Mera Bachcha look: plum + gold, Outfit, The Embrace mark
if MB:
    _col = fd.col
    def _plum(h, a=255):
        r, g, b = (int(h.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4))
        if b >= r and b > g and r + g + b < 330: h = '#%02x%02x%02x' % (min(255, int(b * 1.02)), int(r * .5), int(b * .76))
        return _col(h, a)
    fd.col = _plum
BA = os.environ.get('BRAND') == 'ba'   # Bharat AI look: navy + saffron, Devanagari Hindi
PRE = 'mb-' if MB else 'ba-' if BA else ''
from fd import *
TF['a'] = skia.Typeface.MakeFromFile(os.path.join(ROOT, 'fonts', 'outfit800.ttf' if MB else 'Poppins-Bold.ttf' if BA else 'anton.ttf'))
TF['o'] = skia.Typeface.MakeFromFile(os.path.join(ROOT, 'fonts', 'outfit500.ttf'))
GOLD, WHITE, RED = ('#F2A33A' if MB else '#FF8A1F' if BA else '#f5b81f'), '#ffffff', ('#ff6b7d' if MB else '#ff3b3f')
HANDLE = '@merabachcha_india' if MB else '@bharat_ai3110' if BA else '@marketingguru_vp'
if BA: import ba_text
def tr(s): return ba_text.tr(s) if BA else s
def _path(k): return os.path.join(ROOT, 'fonts', 'Poppins-Medium.ttf' if k == 'm' else 'Poppins-Bold.ttf')
def meas(s, k, size): return ba_text.shape(tr(s), _path(k), size)[2] if BA else font(k, size).measureText(s)
def dstr(c, s, x, y, k, size, p):
    if not BA: c.drawString(s, x, y, font(k, size), p); return
    g, pos, w = ba_text.shape(tr(s), _path(k), size); b = skia.TextBlobBuilder()
    if g: b.allocRunPos(font(k, size), g, [skia.Point(*q) for q in pos]); c.drawTextBlob(b.make(), x, y, p)
_text = text
def text(c, s, x, y, k='b', size=40, color='#ffffff', a=255, align='c', spacing=0, shadow=True):
    if not BA: return _text(c, s, x, y, k, size, color, a, align, spacing, shadow)
    w = meas(s, k, size); x0 = x - w / 2 if align == 'c' else x - w if align == 'r' else x
    if shadow: dstr(c, s, x0, y + 4, k, size, paint('#000000', a * .55, blur=6))
    dstr(c, s, x0, y, k, size, paint(color, a)); return w
_BL = None

def cam(c, x, y, z, sx=540, sy=1000): c.translate(sx, sy); c.scale(z, z); c.translate(-x, -y)
def vis(t, a, b, f=.18): return clamp((t - a) / f) * clamp((b - t) / f)
def big(c, t, a, b, lines, y, size=104, gap=1.16):
    """lines: list of [(text,color),...] centred"""
    v = vis(t, a, b)
    if v <= 0: return
    s = 1 + .12 * (1 - ease((t - a) / .22)); c.save(); c.translate(540, y); c.scale(s, s)
    yy = 0
    if BA: size *= .92
    for ln in lines:
        w = sum(meas(p[0], 'a', size) for p in ln); k = min(1, 900 / w); sz = size * k; x = -w * k / 2
        for tx, cl in ln:
            dstr(c, tx, x, yy + 5, 'a', sz, paint('#000000', 200 * v, stroke=14, blur=5)); dstr(c, tx, x, yy, 'a', sz, paint(cl, 255 * v)); x += meas(tx, 'a', sz)
        yy += size * gap
    c.restore()
def sky(c, a='#0a1226', b='#1d2b4d'):
    c.drawRect(skia.Rect.MakeWH(W, H), paint(shader=skia.GradientShader.MakeLinear([(0, 0), (0, H)], [col(a), col(b)])))
def brand(c):
    if MB:
        c.save(); c.translate(44, 146); c.scale(.8, .8); p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(22, 28, 82, 88), -34.5, 270); c.drawPath(p, paint(WHITE, stroke=12))
        c.drawCircle(36, 17, 11, paint(WHITE)); c.drawCircle(52, 58, 11, paint(GOLD)); c.restore(); text(c, 'mera bachcha', 134, 203, 'o', 40, WHITE, align='l', shadow=False); return
    if BA:
        global _BL
        if _BL is None: _BL = skia.Image.open(os.path.join(ROOT, 'assets', 'ba_header_transparent.png'))
        c.drawImageRect(_BL, skia.Rect.MakeXYWH(40, 138, 104 * 994 / 327, 104), skia.SamplingOptions(skia.FilterMode.kLinear)); text(c, 'FARK DEKHO', 1036, 205, 'b', 34, GOLD, 220, align='r'); return
    logo(c, 44, 150, 84, .92); text(c, 'FARK DEKHO', 1036, 205, 'a', 34, GOLD, 210, align='r')
def follow(c, t, a, line):
    u = ease((t - a) / .3)
    if u <= 0: return
    y = 1530 + 60 * (1 - u); hw = max(350, meas(line, 'b', 34) / 2 + 48); rrect(c, 540 - hw, y - 58, 540 + hw, y + 34, 46, paint(GOLD, 255 * u))
    text(c, line, 540, y + 3, 'b', 34, '#0b1530', 255 * u, shadow=False)
    text(c, HANDLE, 540, y + 84, 'm', 30, WHITE, 220 * u)

# ------------------------------------------------------------ PILOT 1: PAPA
PX = [170, 430, 690, 950]; PW = 200; GY = 252; CLB = 1085
WORDS = ['SCHOOL', 'COLLEGE', 'NAUKRI', 'GHAR']
HAIR = ['#15161c', '#3a3a40', '#8f929a', '#f2f2f2']
def slab(c, x0, x1, y0, y1, top='#6b7ba6', f='#33415f'):
    c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), paint(shader=skia.GradientShader.MakeLinear([(0, y0), (0, y0 + 260)], [col(f), col('#141b2e')])))
    c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y0 + 12), paint(top))
def papa(c, p, x, g, age, a=1., rot=0, face=1, yoff=0):
    J = place(p, x, g, face, rot, yoff); draw_fig(c, J, '#e2a63c', a)
    hx, hy = J['head']; A = 255 * a
    c.save(); c.translate(hx, hy); c.scale(face, 1); c.rotate(57 * (p['t'] + p['ht']) * .6)
    c.drawArc(skia.Rect.MakeLTRB(-22, -24, 22, 20), 165, 175, True, paint(HAIR[age], A))
    c.drawCircle(9, -1, 7, paint('#14161c', A, stroke=3)); c.drawLine(2, -2, -16, -4, paint('#14161c', A, stroke=3))
    c.drawLine(8, 11, 19, 10, paint(HAIR[age], A, stroke=5)); c.restore(); return J
def hold(age, t):
    k = age / 3; q = .035 * k * math.sin(t * 34)
    p = lift(); p.update(t=.34 * k + q, ht=.35 * k - .15, lt=-.18 - .05 * k, lk=.3 + .55 * k, rt=.3 + .25 * k, rk=.45 + .6 * k, ls=2.8 - .1 * k + q, le=.35, rs=2.95 - .1 * k - q, re=.25); return p
def son(c, p, x, g, s, face=1, yoff=0, rot=0):
    c.save(); c.translate(x, g); c.scale(s, s); draw_fig(c, place(p, 0, 0, face, rot, yoff), FIG['good'], glow=True); c.restore()
SK = [(0, -190), (1.0, 20), (1.45, PX[0]), (2.1, PX[0] + 50), (2.55, PX[1]), (3.2, PX[1] + 50), (3.65, PX[2]), (4.3, PX[2] + 50), (4.75, PX[3]), (5.4, PX[3] + 50), (5.85, 1130), (6.4, 1210)]
HOPS = [(1.0, 1.45), (2.1, 2.55), (3.2, 3.65), (4.3, 4.75), (5.4, 5.85)]
def papa_frame(c, t):
    sky(c)
    sx = kfl(t, SK) if t < 13.1 else kf(t, [(13.1, 1210), (13.7, 1100), (14.2, 1035)])
    grow = kf(t, [(0, .62), (1.4, .66), (2.5, .8), (3.6, .92), (4.7, 1)])
    cx = kf(t, [(0, -60), (6.2, 1190), (7.0, 1190), (7.9, 950), (8.7, 950), (11.0, 170), (11.3, 170), (12.3, 640), (13.0, 640), (14.0, 960), (15.19, 1010), (15.2, 1230), (18.6, 1420)])
    if t < 6.2: cx = sx + 40
    cy = kf(t, [(0, -60), (7.0, -60), (7.9, 110), (11.3, 110), (12.3, 70), (13, 70), (14, 130), (15.19, 130), (15.2, -70)])
    z = kf(t, [(0, 2.15), (5.8, 2.15), (7.0, 2.0), (7.9, 2.1), (11.3, 2.0), (12.3, .85), (13.1, .85), (14.1, 1.9), (15.19, 1.9), (15.2, 1.5), (18.6, 1.35)])
    c.save(); cam(c, cx, cy, z, 540, 1010)
    c.drawCircle(1690, -250, 90, paint('#ffe9b0', 60, blur=30)); c.drawCircle(1690, -250, 60, paint('#ffe9b0', 230))
    r = np.random.default_rng(4)
    for i in range(130): c.drawCircle(float(r.uniform(-900, 2300)), float(r.uniform(-1100, 60)), float(r.uniform(1, 2.6)), paint('#ffffff', float(r.uniform(50, 170))))
    slab(c, -1500, 3200, GY, GY + 1500, '#3e4a69', '#232d47')
    slab(c, -1500, 62, 0, GY); slab(c, CLB, 3200, 0, GY)
    fog = 1 - smooth((t - 7.0) / .9)
    solo = smooth((t - 12.7) / .5)  # younger papas fade, only today's papa stays
    drop = t > 13.2
    for i, x in enumerate(PX):
        up = ease((t - (HOPS[i][0] - .55)) / .4)
        if up <= 0: continue
        dy = (1 - up) * 160; press_ = 7 * math.exp(-max(0, t - HOPS[i][1]) * 6) * (t > HOPS[i][1])
        a = 1 - solo if i < 3 else 1
        if i == 3 and drop:
            continue
        if fog < .99 and t > 7: papa(c, hold(i, t), x, GY, i, a * (1 - fog))
        elif t <= 7:  # fingertips: the clue for the second watch
            for hx in (-34, 30): rrect(c, x + hx, -3 + dy + press_, x + hx + 22, 11 + dy + press_, 5, paint('#e2a63c', 255 * up))
        yy = dy + press_ + (2.2 * math.sin(t * 34) if i == 3 and t > 7 else 0)
        if a > .01:
            c.drawRect(skia.Rect.MakeLTRB(x - PW / 2, yy, x + PW / 2, yy + 17), paint('#8a5a2b', 255 * a)); c.drawRect(skia.Rect.MakeLTRB(x - PW / 2, yy, x + PW / 2, yy + 5), paint('#c98a4b', 255 * a))
            if t <= 7:
                for hx in (-34, 30): rrect(c, x + hx, 9 + yy, x + hx + 22, 22 + yy, 5, paint('#e2a63c', 255 * up))
    if fog > 0:  # darkness hiding what holds him up
        c.drawRect(skia.Rect.MakeLTRB(62, 19, CLB, GY + 1500), paint(shader=skia.GradientShader.MakeLinear([(0, 19), (0, 80)], [col('#060a16', 150 * fog), col('#060a16', 255 * fog)])))
        c.drawRect(skia.Rect.MakeLTRB(-1500, 100, 3200, GY + 1500), paint(shader=skia.GradientShader.MakeLinear([(0, 100), (0, 220)], [col('#060a16', 0), col('#060a16', 255 * fog)])))
    # labels
    for i, x in enumerate(PX):
        if t < 7: la = vis(t, HOPS[i][1] - .3, HOPS[i][1] + .95)
        else: la = vis(t, 7.5, 12.7) if t > 7 else 0
        if la > 0: text(c, WORDS[i], x, 52 if t < 7 else -20, 'b', 24 if t < 7 else 26, GOLD, 255 * la, spacing=2)
    # flag
    c.drawLine(1330, 0, 1330, -190, paint('#d8dbe4', stroke=7)); w = 6 * math.sin(t * 6)
    p = skia.Path(); p.moveTo(1330, -190); p.lineTo(1425, -165 + w); p.lineTo(1330, -135); p.close(); c.drawPath(p, paint(GOLD))
    # today's papa after the reveal: sits down exhausted, then is carried
    if t < 13.1:
        if t < 5.85: _, pz, _ = mover(t, SK)
        elif t < 6.4: pz = run(phase_of(sx))
        elif t < 7.6: pz = cheer(.0); pz['rs'] += .15 * math.sin(t * 14)
        else: pz = blend(cheer(), P(t=.3, ht=.7), smooth((t - 12.2) / .5))
        yo = sum(jump_y(t, a, b, 62) for a, b in HOPS)
        if yo > 0: pz = run(1.1)
        else: pz = run(phase_of(sx) * 1.2) if t < 6.4 else pz
        son(c, pz, sx, 0, grow, -1 if t > 12.2 else 1, yo)
        if drop: pass
    elif t < 15.2:
        g = 0 if t < 13.6 else GY; u = clamp((t - 13.45) / .4)
        yy = lerp(0, GY, u * u); pz = run(phase_of(sx)) if t < 14.1 else blend(stand(), P(t=1.0, ht=-.2, lt=.4, lk=1.1, rt=.6, rk=1.3, ls=1.0, le=.2, rs=1.1, re=.2), smooth((t - 14.1) / .4))
        if drop: papa(c, blend(hold(3, t), sit_sad(), smooth((t - 13.2) / .7)), 930, GY, 3)
        son(c, pz, sx, yy, 1, -1)
    if 13.1 <= t < 13.2: papa(c, hold(3, t), 950, GY, 3)
    if t >= 15.2:   # son carries papa on his shoulders; the cliff has a ramp of light, they walk on
        x = kf(t, [(15.2, 1140), (15.7, 1140), (18.6, 1440)], lambda u: u); lvl = 0
        pz = walk(phase_of(x) * 1.3, .8) if t > 15.7 else stand(); pz.update(ls=1.0, le=1.2, rs=1.15, re=1.1, t=.05)
        u = ease((t - 15.2) / .45)
        J = place(pz, x, lvl, 1); draw_fig(c, J, FIG['good'], glow=True)
        q = P(t=.02, ht=-.15, lt=1.15, lk=1.35, rt=1.3, rk=1.45, ls=2.5 if t > 16.2 else .9, le=.2, rs=2.7 if t > 16.2 else 1.0, re=.1)
        g = J['neck'][1] + 62; papa(c, q, x - 6, lerp(0, g, u), 3)
    c.restore()
    # flash into the carry shot
    f = max(0, 1 - abs(t - 15.2) / .16)
    if f > 0: c.drawRect(skia.Rect.MakeWH(W, H), paint('#fff3cf', 255 * f))
    # top shade for text
    c.drawRect(skia.Rect.MakeWH(W, 620), paint(shader=skia.GradientShader.MakeLinear([(0, 0), (0, 620)], [col('#050914', 235), col('#050914', 0)])))
    brand(c)
    big(c, t + .25, 0, 2.95, [[('"MAINE SAB', WHITE)], [('AKELE', GOLD), (' KIYA."', WHITE)]], 385, 122)
    big(c, t, 2.8, 5.7, [[('SACH MEIN ', WHITE), ('AKELE?', GOLD)]], 420, 108)
    big(c, t, 5.8, 7.2, [[('"SELF-MADE!"', GOLD)]], 420, 122)
    big(c, t, 7.35, 8.9, [[('RUKO.', RED)], [('NEECHE DEKHO.', WHITE)]], 385, 116)
    big(c, t, 9.0, 12.6, [[('HAR KADAM KE NEECHE', WHITE)], [('PAPA THE.', GOLD)]], 385, 112)
    big(c, t, 12.8, 15.1, [[('WOH THAK GAYE.', WHITE)], [('BATAYA NAHI.', GOLD)]], 385, 112)
    big(c, t, 15.35, 99, [[('AB ', WHITE), ('TUMHARI BAARI.', GOLD)]], 420, 118)
    follow(c, t, 16.6, 'PAPA KO BHEJO. ABHI.')

# ------------------------------------------------------------ PILOT 2: WHEEL
R = 330
def wheel_frame(c, t):
    sky(c, '#0c1326', '#0c1326')
    z = kf(t, [(0, 2.35), (5.6, 2.35), (7.0, .86)])
    spin = t * 4.6 if t < 8.6 else 8.6 * 4.6 + (1 - math.exp(-(t - 8.6) * .55)) / .55 * 4.6
    # --- top: red. The floor looks flat; as the camera pulls back it curls up into a wheel.
    c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 540, W, 1090)); c.drawRect(skia.Rect.MakeLTRB(0, 540, W, 1090), paint(shader=skia.GradientShader.MakeLinear([(0, 540), (0, 1090)], [col('#3a1420'), col('#1a0c16')])))
    q = smooth((t - 5.5) / 1.4); Rr = 1 / lerp(1 / 60000, 1 / R, q); cam(c, 0, lerp(-105, -R + 12, q), lerp(1.85, .72, q), 540, 825)
    if q > 0:
        A = 255 * clamp(q * 2 - .7)
        for sx in (-190, 190): c.drawLine(0, -Rr, sx, 60, paint('#59606f', A, stroke=16))
        c.drawLine(-260, 60, 260, 60, paint('#59606f', A, stroke=16)); c.drawCircle(0, -Rr, 16, paint('#b8c0cf', A))
        for i in range(6):
            a = -spin + i * PI / 3; c.drawLine(0, -Rr, math.cos(a) * Rr, -Rr + math.sin(a) * Rr, paint('#7a8394', .5 * A, stroke=6))
    if Rr > 20000: c.drawRect(skia.Rect.MakeLTRB(-900, 0, 900, 14), paint('#b8c0cf'))
    else: c.drawCircle(0, -Rr, Rr + 7, paint('#b8c0cf', stroke=14))
    st = 2 * PI * R / 36; off = (spin * R) % st
    for i in range(-18, 19):
        a = (i * st - off) / Rr
        if abs(a) <= PI + .01: c.drawLine(math.sin(a) * (Rr - 1), -Rr + math.cos(a) * (Rr - 1), math.sin(a) * (Rr + 14), -Rr + math.cos(a) * (Rr + 14), paint('#ffffff', stroke=7))
    if t < 8.6:
        J = place(run(t * 17), 0, 2, 1); draw_fig(c, J, FIG['bad'])
        for k in range(4):
            u = (t * 1.9 + k * .25) % 1; c.drawCircle(J['head'][0] - 22 - 75 * u, J['head'][1] - 14 - 40 * u + 90 * u * u, 5 * (1 - u) + 1.5, paint('#8fd3ff', 230 * (1 - u)))
    else:   # collapses and goes round with the wheel
        c.translate(0, -R); c.rotate((spin - 8.6 * 4.6) * 57.2958)
        u = smooth((t - 8.6) / .35); draw_fig(c, place(blend(run(8.6 * 17), P(t=0, ls=2.6, le=.2, rs=2.8, re=.1, lt=.25, rt=-.2), u), 10 + 70 * u, R - 10, 1, -PI / 2 * u), FIG['bad'])
    c.restore()
    # --- bottom: white on stairs
    c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 1106, W, 1656)); c.drawRect(skia.Rect.MakeLTRB(0, 1106, W, 1656), paint(shader=skia.GradientShader.MakeLinear([(0, 1106), (0, 1656)], [col('#1d3a63'), col('#12203d')])))
    SW, SH_, N = 92, 34, 11
    prog = kfl(t, [(0, 1.0), (5.6, 5.4), (8.3, 10.6), (14, 10.6)])
    i = math.floor(prog); fr = prog - i; x = prog * SW + 40; gy = -(i + smooth((fr - .55) / .4)) * SH_ if prog < 10.6 else -10 * SH_
    gy = max(gy, -10 * SH_)
    zz = kf(t, [(0, 1.7), (5.6, 1.7), (7, .74)])
    cam(c, kf(t, [(5.6, x), (7, 560)]) if t > 5.6 else x, kf(t, [(5.6, gy - 85), (7, -300)]) if t > 5.6 else gy - 85, zz, 540, 1405)
    c.drawCircle(1090, -470, 170, paint('#ffd98a', 60, blur=50))
    for k in range(-6, N + 9):
        kk = min(max(k, 0), 10); slab(c, k * SW, (k + 1) * SW + 1, -kk * SH_, 700, '#9fc0ee', '#3a5a8c')
    fx = 11.2 * SW; ft = -10 * SH_; raised = smooth((t - 8.4) / .5)
    c.drawLine(fx, ft, fx, ft - 210, paint('#eef2fb', stroke=8))
    fy = ft - 60 - 145 * raised; w = 6 * math.sin(t * 7); p = skia.Path(); p.moveTo(fx, fy); p.lineTo(fx + 105, fy + 27 + w); p.lineTo(fx, fy + 58); p.close(); c.drawPath(p, paint(GOLD))
    pz = walk(t * 5.2, .8) if t < 8.3 else cheer(0)
    if t > 8.6: pz['rs'] += .2 * math.sin(t * 12)
    draw_fig(c, place(pz, x, gy, 1), FIG['good'], glow=True)
    c.restore()
    c.drawRect(skia.Rect.MakeLTRB(0, 1090, W, 1106), paint(GOLD))
    # counters
    calls = int(min(100, t * 17)); good = int(min(10, 1 + t * 1.6))
    for y, bg, a_, b_ in ((592, '#d3222b', 'TEZ', '%d CALLS' % calls if t < 7.4 else 'WAHIN KA WAHIN'), (1158, '#2c5fa8', 'SAHI', '%d CALLS + FOLLOW-UP' % good if t < 7.4 else 'PAHUNCH GAYA')):
        w_ = meas(a_ + '   ' + b_, 'b', 32); rrect(c, 36, y - 36, 76 + w_, y + 18, 27, paint(bg)); text(c, a_ + '   ' + b_, 56, y + 3, 'b', 32, WHITE, align='l', shadow=False)
    brand(c)
    big(c, t + .25, 0, 3.2, [[('KAUN PEHLE', WHITE)], [('PAHUNCHEGA?', GOLD)]], 375, 122)
    big(c, t, 3.3, 5.7, [[('LAAL', RED), (' YA ', WHITE), ('SAFED?', WHITE)], [('3... 2... 1...', GOLD)]], 375, 116)
    big(c, t, 5.75, 6.95, [[('AB POORA DEKHO', GOLD)]], 425, 112)
    big(c, t, 7.0, 9.6, [[('BUSY THA.', RED)], [('BADHA NAHI.', WHITE)]], 375, 118)
    big(c, t, 9.75, 99, [[('BHAAGNA ', RED), ('AUR ', WHITE), ('BADHNA', GOLD)], [('EK BAAT NAHI HAI.', WHITE)]], 375, 108)
    follow(c, t, 10.6, 'US "BUSY" DOST KO BHEJO')

# ------------------------------------------------------------ audio
def audio(kind, dur):
    SR = m2.SR; N = int(dur * SR); rng = np.random.default_rng(5); mus = np.zeros(N); fx = np.zeros(N); T = np.arange(N) / SR
    def note(t0, n, d, v): m2.add(mus, t0 * SR, m2.piano_note(m2.midi(n), d, v))
    def pad(t0, t1, ch, v):
        m = (T >= t0) & (T < t1 + .6); q = T[m] - t0; e = np.clip(q / .5, 0, 1) * np.clip((t1 + .6 - q - t0) / .6, 0, 1)
        mus[m] += m2.lp(sum(m2.saw(m2.midi(n), q) for n in ch), 1900) * e * v
    def drum(t0, v, f0=48):
        q = np.arange(int(.8 * SR)) / SR; m2.add(mus, t0 * SR, np.sin(2 * np.pi * np.cumsum(f0 + 90 * np.exp(-q * 18)) / SR) * np.exp(-q * 6) * v)
    if kind == 'papa':
        F_ = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]; b = .46
        for i in range(15):   # upbeat run
            ch = F_[(i // 4) % 4]; note(i * b, ch[i % 3] + 12, 1.2, .5); note(i * b + b / 2, ch[(i + 1) % 3] + 24, .9, .3)
            drum(i * b, .55 if i % 2 == 0 else .3)
        for i in range(4): pad(i * 4 * b, min(7.0, (i + 1) * 4 * b), F_[i], .05)
        for i, n in enumerate([76, 74, 72, 69, 71, 72, 76, 74, 72, 67, 69]): note(7.9 + i * .66, n, 2.6, .62)   # reveal: piano alone
        for i, ch in enumerate([[45, 52, 57, 60], [41, 48, 53, 57], [48, 55, 60, 64], [43, 50, 55, 59]]): pad(8.6 + i * 1.65, 8.6 + (i + 1) * 1.65, ch, .035 + .012 * i)
        for i, ch in enumerate([[41, 53, 57, 60, 65], [43, 55, 59, 62, 67], [48, 55, 60, 64, 72]]):
            pad(15.2 + i * 1.1, 16.3 + i * 1.1 + (.6 if i == 2 else 0), ch, .075); drum(15.2 + i * 1.1, .9)
            for k, n in enumerate(ch[1:]): note(15.2 + i * 1.1 + k * .13, n + 12, 1.8, .5)
        ev = [('whoosh', a) for a, _ in HOPS] + [('thud', b_) for _, b_ in HOPS] + [('slam', 7.05), ('whoosh', 7.3), ('thud', 13.85), ('chime', 6.0), ('chime', 15.2)]
    else:
        b = .23
        for i in range(int(6.9 / b)):
            note(i * b, [57, 60, 64, 60, 58, 61, 65, 61][i % 8] + (12 if i > 15 else 0), .5, .5); drum(i * b, .7 if i % 4 == 0 else (.32 if i % 2 == 0 else 0))
        for i, (n, d) in enumerate([(72, .0), (71, .3), (70, .6), (69, .9)]): note(8.6 + d, n - 12, .9, .7)
        for i, ch in enumerate([[53, 57, 60], [55, 59, 62], [48, 60, 64, 67]]):
            pad(9.7 + i * .95, 10.65 + i * .95 + (.8 if i == 2 else 0), ch, .07); drum(9.7 + i * .95, .8)
            for k, n in enumerate(ch): note(9.7 + i * .95 + k * .1, n + 12, 1.6, .55)
        ev = [('ping', 3.4), ('ping', 4.1), ('ping', 4.8), ('whoosh', 5.7), ('slam', 7.0), ('thud', 8.7), ('chime', 8.5), ('chime', 9.8)]
    for k, a in ev: m2.add(fx, a * SR, fd.sfx(k, rng))
    n = int(SR * 2); ir = np.random.default_rng(3).standard_normal(n) * np.exp(-np.linspace(0, 6, n)); ir = m2.lp(ir, 5000); ir /= np.sqrt((ir ** 2).sum())
    L = 1 << (N + n).bit_length(); wet = np.fft.irfft(np.fft.rfft(mus, L) * np.fft.rfft(ir, L), L)[:N]
    o = mus + .3 * wet; o = np.tanh((o / np.abs(o).max() * 1.1 + fx * .4) * 1.2); o *= np.clip((dur - T) / .25, 0, 1)
    return np.stack([o, o], 1) * .9

CFG = dict(papa=(papa_frame, 18.6), wheel=(wheel_frame, 13.2))
def main():
    k = sys.argv[1]; fn, dur = CFG[k]; s = skia.Surface(W, H); c = s.getCanvas()
    def fr(t): c.save(); c.clear(col('#0a1226')); fn(c, t); c.restore(); return s.toarray(colorType=skia.kRGBA_8888_ColorType)
    out = 'out/%sfark-dekho-pilot-%s.mp4' % (PRE, k)
    if len(sys.argv) > 2:
        from PIL import Image
        ts = [float(x) for x in sys.argv[3].split(',')]; sh = Image.new('RGB', (360 * 5, 640 * -(-len(ts) // 5)))
        for i, t in enumerate(ts): sh.paste(Image.fromarray(fr(t)[..., :3]).resize((360, 640)), (360 * (i % 5), 640 * (i // 5)))
        sh.save('out/%s_sheet.jpg' % k, quality=88); return
    with wave.open('/tmp/%s.wav' % k, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(m2.SR); w.writeframes((np.clip(audio(k, dur), -1, 1) * 32767).astype('<i2').tobytes())
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', '%dx%d' % (W, H), '-r', '30', '-i', '-', '-i', '/tmp/%s.wav' % k, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-level', '4.1', '-af', 'loudnorm=I=-14:TP=-1.5', '-ar', '44100', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for i in range(int(dur * 30)): p.stdin.write(fr(i / 30).tobytes())
    p.stdin.close(); p.wait()
if __name__ == "__main__": main()
