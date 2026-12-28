#!/usr/bin/env python3
"""FARK DEKHO – wordless two-lane stick-figure comparison reels (Boss vs Leader style).

python3 farkdekho/fd.py <episode-number> [--preview] [--still T]
Episodes live in farkdekho/episodes.json. Output: reels/fd-NN-<slug>.mp4 and _cover.jpg
Top lane = the wrong way (red figure), bottom lane = the right way (white figure).
"""
import json, math, os, random, subprocess, sys
import numpy as np
import skia

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HERE = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = 1080, 1920, 30
LANES = [dict(F=800, C=300, bottom=930), dict(F=1420, C=930, bottom=H)]
TF = {k: skia.Typeface.MakeFromFile(os.path.join(ROOT, 'fonts', f)) for k, f in
      [('b', 'Poppins-Bold.ttf'), ('m', 'Poppins-Medium.ttf'), ('bb', 'bebas.ttf')]}
PI = math.pi

# ------------------------------------------------------------------ helpers
def clamp(x, a=0., b=1.): return max(a, min(b, x))
def smooth(x): x = clamp(x); return x * x * (3 - 2 * x)
def ease(x): x = clamp(x); return 1 - (1 - x) ** 3
def lerp(a, b, u): return a + (b - a) * u
def kf(t, keys, fn=smooth):
    """piecewise interpolation over [(time, value), ...]"""
    if t <= keys[0][0]: return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t <= t1: return lerp(v0, v1, fn((t - t0) / (t1 - t0)) if t1 > t0 else 1)
    return keys[-1][1]
def kfl(t, keys): return kf(t, keys, lambda u: clamp(u))
def col(h, a=255):
    h = h.lstrip('#'); return skia.Color(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), int(a))
def mix(h1, h2, u):
    a = [int(h1.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4)]; b = [int(h2.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4)]
    return '#%02x%02x%02x' % tuple(int(lerp(x, y, clamp(u))) for x, y in zip(a, b))
def paint(c='#ffffff', a=255, stroke=0, cap=True, blur=0, shader=None):
    p = skia.Paint(AntiAlias=True, Color=col(c, a))
    if stroke:
        p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(stroke)
        if cap: p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    if shader is not None: p.setShader(shader)
    return p
def font(k, s): f = skia.Font(TF[k], s); f.setEdging(skia.Font.Edging.kAntiAlias); return f
def text(c, s, x, y, k='b', size=40, color='#ffffff', a=255, align='c', spacing=0, shadow=True):
    f = font(k, size)
    if spacing: s2 = s; w = sum(f.measureText(ch) for ch in s2) + spacing * (len(s2) - 1)
    else: w = f.measureText(s)
    x0 = x - w / 2 if align == 'c' else (x - w if align == 'r' else x)
    def draw(p, dx=0, dy=0):
        if spacing:
            xx = x0
            for ch in s: c.drawString(ch, xx + dx, y + dy, f, p); xx += f.measureText(ch) + spacing
        else: c.drawString(s, x0 + dx, y + dy, f, p)
    if shadow: draw(paint('#000000', a * .55, blur=6), 0, 4)
    draw(paint(color, a)); return w
def rrect(c, l, t, r, b, rad, p): c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(l, t, r, b), rad, rad), p)

# ------------------------------------------------------------------ stick figure
L_TH, L_SH, L_TO, L_UA, L_FA, HR, LW = 50, 50, 68, 40, 38, 20, 13
def P(**k):
    b = dict(t=.04, ht=0, lt=.06, lk=.08, rt=-.06, rk=.08, ls=.12, le=.15, rs=-.12, re=.15); b.update(k); return b
def blend(a, b, u): return {k: lerp(a[k], b[k], u) for k in a}
def stand(): return P()
def walk(ph, amp=1.):
    s, c_ = math.sin(ph), math.cos(ph)
    return P(t=.1, lt=.42 * s * amp, lk=.12 + .7 * max(0, c_) * amp, rt=-.42 * s * amp, rk=.12 + .7 * max(0, -c_) * amp,
             ls=-.42 * s * amp, le=.35, rs=.42 * s * amp, re=.35)
def run(ph):
    s, c_ = math.sin(ph), math.cos(ph)
    return P(t=.32, lt=.75 * s, lk=.25 + 1.3 * max(0, c_), rt=-.75 * s, rk=.25 + 1.3 * max(0, -c_),
             ls=-.85 * s + .15, le=1.55, rs=.85 * s + .15, re=1.55)
def push(ph=0., k=1.):
    s = math.sin(ph) * k
    return P(t=.85, ht=-.35, lt=-.55 + .25 * s, lk=.15, rt=.15 - .25 * s, rk=.55, ls=1.75, le=.15, rs=1.65, re=.2)
def lift(): return P(t=0, ht=-.2, lt=-.18, lk=.35, rt=.25, rk=.45, ls=2.75, le=.45, rs=2.85, re=.35)
def cover(): return P(t=.25, ht=.25, lt=.1, lk=.4, rt=-.15, rk=.35, ls=2.4, le=1.9, rs=2.6, re=1.8)
def crouch(): return P(t=.55, ht=-.2, lt=1.0, lk=1.9, rt=1.25, rk=2.05, ls=1.0, le=.9, rs=1.2, re=.8)
def boost(): return P(t=.75, ht=-.5, lt=.55, lk=1.6, rt=1.1, rk=1.9, ls=.9, le=.5, rs=.8, re=.6)
def sit_sad(): return P(t=.6, ht=.55, lt=1.45, lk=2.5, rt=1.35, rk=2.4, ls=1.0, le=1.1, rs=1.15, re=1.0)
def sad(): return P(t=.22, ht=.5, ls=.05, le=.1, rs=-.05, re=.1)
def head_hands(): return P(t=.12, ht=.4, ls=2.3, le=2.2, rs=2.5, re=2.1)
def point(k=0.): return P(t=-.05, ht=-.15, rs=1.6 + .18 * math.sin(k * 30), re=0, ls=.6, le=-1.9)
def cheer(k=0.): return P(t=-.05, ht=-.3, ls=2.6, le=.1, rs=2.7, re=.1, lt=.15, lk=.3 * k, rt=-.1, rk=.3 * k)
def stagger(): return P(t=-.35, ht=-.3, lt=.45, lk=.2, rt=-.2, rk=.1, ls=.9, le=.6, rs=1.2, re=.5)
def knock(k): return P(t=.08, rs=1.5 + .25 * math.sin(k * 26), re=.7 + .4 * math.sin(k * 26), ls=.1, le=.2)
def reach(): return P(t=.6, ht=-.2, lt=.4, lk=.9, rt=.7, rk=1.2, rs=.9, re=.05, ls=.5, le=.4)
def look_down(): return P(t=.38, ht=.65, ls=.5, le=.3, rs=.3, re=.5)
def stretch(): return P(t=0, ht=-.1, lt=-.04, lk=0, rt=.04, rk=0, ls=3.05, le=0, rs=3.1, re=0)
def sit_top(k=0.): return P(t=-.1, ht=-.2, lt=1.35, lk=1.5, rt=1.5, rk=1.6, rs=1.55 + .2 * math.sin(k * 28), re=0, ls=.4, le=-1.8)
def climb(ph):
    s = math.sin(ph)
    return P(t=.25, lt=.9 + .5 * s, lk=1.5, rt=.9 - .5 * s, rk=1.5, ls=2.8 + .3 * s, le=.3, rs=2.8 - .3 * s, re=.3)
def press(u):  # 0 = bar at shoulders, 1 = bar overhead
    return P(t=0, ht=-.15, lt=-.15, lk=.35 - .25 * u, rt=.2, rk=.4 - .25 * u, ls=lerp(2.0, 2.95, u), le=lerp(1.6, .2, u),
             rs=lerp(2.1, 3.0, u), re=lerp(1.5, .15, u))
def phone_sit(): return P(t=.45, ht=.6, lt=1.45, lk=2.5, rt=1.35, rk=2.4, ls=1.3, le=1.3, rs=1.4, re=1.2)
def clap(k): return P(t=0, ls=1.5, le=.4 + .35 * math.sin(k * 30), rs=1.5, re=.4 - .35 * math.sin(k * 30))

def _v(a, l): return (math.sin(a) * l, math.cos(a) * l)
def joints(p):
    hip = (0., 0.)
    neck = (math.sin(p['t']) * L_TO, -math.cos(p['t']) * L_TO)
    sh = (neck[0] * .92, neck[1] * .92)
    ha = p['t'] + p['ht']
    head = (neck[0] + math.sin(ha) * (HR + 6), neck[1] - math.cos(ha) * (HR + 6))
    J = dict(hip=hip, neck=neck, sh=sh, head=head)
    for s in 'lr':
        a = p[s + 't']; k = _v(a, L_TH); J[s + 'kn'] = k
        f = _v(a - p[s + 'k'], L_SH); J[s + 'ft'] = (k[0] + f[0], k[1] + f[1])
        e = _v(p[s + 's'], L_UA); J[s + 'el'] = (sh[0] + e[0], sh[1] + e[1])
        h = _v(p[s + 's'] + p[s + 'e'], L_FA); J[s + 'hd'] = (J[s + 'el'][0] + h[0], J[s + 'el'][1] + h[1])
    return J

def place(p, x, ground, face=1, rot=0., yoff=0.):
    """world joints; lowest point rests on ground (y) unless yoff lifts it"""
    J = joints(p); cr, sr = math.cos(rot), math.sin(rot); out = {}
    for k, (jx, jy) in J.items():
        jx *= face; rx = jx * cr - jy * sr * face; ry = jx * sr * face + jy * cr
        out[k] = (rx, ry)
    low = max(v[1] for k, v in out.items() if k != 'head')
    low = max(low, out['head'][1] + HR - 2)
    dy = ground - low - LW / 2 - yoff
    return {k: (v[0] + x, v[1] + dy) for k, v in out.items()}

FIG = dict(bad='#e0262f', good='#f6f4ee', team='#b9bec9')
def draw_fig(c, J, color, alpha=1., label=None, glow=False, label_col='#ffffff'):
    if alpha <= 0.01: return
    if alpha < .99: c.saveLayerAlpha(None, int(alpha * 255))
    dark = mix(color, '#000000', .28)
    def limb(pts, p):
        path = skia.Path(); path.moveTo(*pts[0])
        for q in pts[1:]: path.lineTo(*q)
        c.drawPath(path, p)
    segs_far = [[J['hip'], J['lkn'], J['lft']], [J['sh'], J['lel'], J['lhd']]]
    segs_near = [[J['hip'], J['rkn'], J['rft']], [J['sh'], J['rel'], J['rhd']]]
    if glow:
        g = paint('#fff6d8', 70, stroke=LW + 26, blur=16)
        for s in segs_far + segs_near + [[J['hip'], J['neck']]]: limb(s, g)
        c.drawCircle(*J['head'], HR + 14, paint('#fff6d8', 80, blur=16))
    ol = paint('#14161c', 255, stroke=LW + 6)
    for s in segs_far: limb(s, ol)
    for s in segs_far: limb(s, paint(dark, 255, stroke=LW))
    limb([J['hip'], J['neck']], paint('#14161c', 255, stroke=LW + 8))
    limb([J['hip'], J['neck']], paint(color, 255, stroke=LW + 2))
    for s in segs_near: limb(s, ol)
    for s in segs_near: limb(s, paint(color, 255, stroke=LW))
    c.drawCircle(*J['head'], HR + 3, paint('#14161c'))
    c.drawCircle(*J['head'], HR, paint(color))
    c.drawCircle(J['head'][0] - 6, J['head'][1] - 7, HR * .45, paint('#ffffff', 45))
    if alpha < .99: c.restore()
    if label:
        ly = min(J['head'][1] - HR - 22, min(J['lhd'][1], J['rhd'][1]) - 40)
        text(c, label, J['head'][0], ly, 'b', 30, label_col, 255 * alpha, spacing=3)

# ------------------------------------------------------------------ world props
class Theme:
    def __init__(s, pal):
        P_ = dict(slate=('#1b1f29', '#262b37', '#3b4150', '#555c6d'), teal=('#14211f', '#1d2e2c', '#33474a', '#4d6366'),
                  plum=('#1f1825', '#2a2131', '#41364b', '#5b4f66'), navy=('#121a2b', '#1a2439', '#2f3b55', '#475572'),
                  brown=('#211a15', '#2d241e', '#463a31', '#62544a'))[pal]
        s.bg, s.panel, s.face, s.top = P_

def draw_background(c, th, t):
    c.clear(col(th.bg))
    for i in range(14):  # vertical panels
        x = i * 80 - 20
        sh = skia.GradientShader.MakeLinear([(x, 0), (x + 80, 0)], [col(th.panel), col(mix(th.panel, '#000000', .45)), col(th.panel)])
        c.drawRect(skia.Rect.MakeXYWH(x, 0, 80, H), paint(shader=sh))
    c.drawRect(skia.Rect.MakeXYWH(0, 0, W, H), paint(shader=skia.GradientShader.MakeRadial(
        (W / 2, 1000), 1150, [col('#000000', 0), col('#000000', 200)])))

def draw_lane_floor(c, th, lane, gaps=(), ledge=None, xoff=0.):
    F, B = lane['F'], lane['bottom']
    def seg(x0, x1, top):
        r = skia.Rect.MakeLTRB(x0, top, x1, B)
        c.drawRect(r, paint(shader=skia.GradientShader.MakeLinear([(0, top), (0, top + 260)], [col(th.face), col(mix(th.face, '#000000', .5))])))
        for row in range(int((B - top) / 46) + 1):  # bricks
            y = top + 18 + row * 46
            c.drawLine(x0, y, x1, y, paint('#000000', 70, stroke=3, cap=False))
            off = 0 if row % 2 else 60
            xx = x0 - ((x0 - off + 2000) % 120)
            while xx < x1:
                if xx > x0: c.drawLine(xx, y, xx, y + 46, paint('#000000', 60, stroke=3, cap=False))
                xx += 120
        c.drawRect(skia.Rect.MakeLTRB(x0, top - 14, x1, top), paint(th.top))
        c.drawLine(x0, top - 14, x1, top - 14, paint('#ffffff', 50, stroke=2, cap=False))
        c.drawRect(skia.Rect.MakeLTRB(x0, top, x1, top + 6), paint('#000000', 90))
    edges = [(-200, W + 200)]
    for g0, g1 in gaps:
        new = []
        for a, b in edges:
            if g1 <= a or g0 >= b: new.append((a, b)); continue
            if g0 > a: new.append((a, g0))
            if g1 < b: new.append((g1, b))
        edges = new
    for a, b in edges:
        if ledge and b > ledge[0]:
            if a < ledge[0]: seg(a + xoff, ledge[0] + xoff, F)
            seg(max(a, ledge[0]) + xoff, b + xoff, F - ledge[1])
        else: seg(a + xoff, b + xoff, F)
    for g0, g1 in gaps:
        c.drawRect(skia.Rect.MakeLTRB(g0 + xoff, F - 14, g1 + xoff, B), paint('#07080b'))
        for gx in (g0, g1 - 34):
            for k in range(3):
                c.drawRect(skia.Rect.MakeXYWH(gx + xoff + k * 12, F - 14, 6, 14), paint('#e8b923', 200))

def hazard_bar(c, l, t, r, b):
    c.save(); c.clipRect(skia.Rect.MakeLTRB(l, t, r, b)); c.drawRect(skia.Rect.MakeLTRB(l, t, r, b), paint('#e8b923'))
    x = l - (b - t)
    while x < r:
        p = skia.Path(); p.moveTo(x, b); p.lineTo(x + (b - t), t); p.lineTo(x + (b - t) + 12, t); p.lineTo(x + 12, b); p.close()
        c.drawPath(p, paint('#15161a')); x += 26
    c.restore()

def sign(c, x, lane, word, a=1., color='#f2b632'):
    if not word or a <= 0: return
    y = lane['C'] + 70
    f = font('b', 30); w = sum(f.measureText(ch) for ch in word) + 3 * (len(word) - 1)
    c.drawLine(x - w / 2, lane['C'], x - w / 2, y - 24, paint('#0c0d10', 255 * a, stroke=3))
    c.drawLine(x + w / 2, lane['C'], x + w / 2, y - 24, paint('#0c0d10', 255 * a, stroke=3))
    rrect(c, x - w / 2 - 22, y - 42, x + w / 2 + 22, y + 14, 8, paint('#0e0f13', 235 * a))
    rrect(c, x - w / 2 - 22, y - 42, x + w / 2 + 22, y + 14, 8, paint(color, 200 * a, stroke=3))
    text(c, word, x, y, 'b', 30, color, 255 * a, spacing=3, shadow=False)

def rock_path(seed, r):
    rnd = random.Random(seed); p = skia.Path(); n = 7
    for i in range(n):
        a = i / n * 2 * PI; rr = r * (.75 + .3 * rnd.random()); q = (math.cos(a) * rr, math.sin(a) * rr)
        p.moveTo(*q) if i == 0 else p.lineTo(*q)
    p.close(); return p
def draw_rock(c, x, y, r, ang, seed, a=1.):
    c.save(); c.translate(x, y); c.rotate(ang * 57.3); pth = rock_path(seed, r)
    c.drawPath(pth, paint('#101115', 255 * a, stroke=6)); c.drawPath(pth, paint('#6d717c', 255 * a))
    c.drawCircle(-r * .25, -r * .3, r * .35, paint('#ffffff', 30 * a)); c.restore()

def light_glow(c, x, y, r, a, color='#ffd98a'):
    c.drawCircle(x, y, r, paint(shader=skia.GradientShader.MakeRadial((x, y), r, [col(color, int(200 * a)), col(color, 0)])))

def draw_door(c, x, F, open_u, light_u, w=130, h=290, word=None):
    l, r, t = x - w / 2, x + w / 2, F - 14 - h
    if light_u > 0:
        light_glow(c, x, F - h / 2, 330 + 120 * light_u, .55 * light_u)
        c.drawRect(skia.Rect.MakeLTRB(l, t, r, F - 14), paint('#fff3cf', 255 * light_u))
    else: c.drawRect(skia.Rect.MakeLTRB(l, t, r, F - 14), paint('#07080a'))
    c.drawRect(skia.Rect.MakeLTRB(l - 14, t - 14, r + 14, F - 14), paint('#0c0d10', stroke=14, cap=False))
    pw = w * (1 - .85 * open_u)  # door panel (opening inward to the right)
    c.drawRect(skia.Rect.MakeLTRB(r - pw, t, r, F - 14), paint('#3a3f4b'))
    c.drawRect(skia.Rect.MakeLTRB(r - pw, t, r, F - 14), paint('#101115', stroke=5, cap=False))
    if pw > 40: c.drawCircle(r - pw + 18, F - 14 - h * .48, 7, paint('#e8b923'))
    if word: text(c, word, x, t - 34, 'b', 30, '#f2b632', 255, spacing=3)

# ------------------------------------------------------------------ actors helpers
def phase_of(x): return x * .042
def mover(t, keys, key_pose=None):
    """x position + automatic run/walk/stand pose"""
    x = kf(t, keys); dx = (kf(t + .03, keys) - kf(t - .03, keys)) / .06
    if abs(dx) > 260: p = run(phase_of(x))
    elif abs(dx) > 25: p = walk(phase_of(x), clamp(abs(dx) / 200, .5, 1))
    else: p = stand()
    face = 1 if dx >= -25 else -1
    return x, p, face

def jump_y(t, t0, t1, hgt):
    if t <= t0 or t >= t1: return 0.
    u = (t - t0) / (t1 - t0); return 4 * hgt * u * (1 - u)

def rocks_fall(c, t, lane, rocks, stop_fn):
    """rocks: list of (t0, x, r, seed). stop_fn(x, t)->y of first surface. bounce + fade"""
    for t0, x, r, sd in rocks:
        if t < t0: continue
        y0 = lane['C'] + 10; g = 2600.; ystop = stop_fn(x, t0) - r * .8
        th_ = math.sqrt(max(0, 2 * (ystop - y0) / g)); dt = t - t0
        if dt < th_: draw_rock(c, x, y0 + .5 * g * dt * dt, r, dt * 4, sd); continue
        b = dt - th_; side = 1 if (sd % 2) else -1
        bx = x + side * 260 * b; by = ystop - 520 * b + .5 * g * b * b
        a = clamp(1 - b / .9)
        if a > 0: draw_rock(c, bx, min(by, lane['F'] - r * .7), r, th_ * 4 + b * 9 * side, sd, a)
        for k in range(6):  # dust
            if b < .5:
                ang = k / 6 * PI + PI; d = 30 + 160 * b
                c.drawCircle(x + math.cos(ang) * d, ystop + math.sin(ang) * d * .35 + r * .5, 10 * (1 - b * 2),
                             paint('#9aa0ab', 140 * (1 - b * 2)))

# ------------------------------------------------------------------ team beats
TEAM_N = 3
def team_x(xm, k): return xm - 78 * (k + 1)

def beat_rocks(c, t, lane, role, ep, D, xoff):
    F = lane['F']; good = role == 'good'; M = ep[role]
    sign(c, 560, lane, ep['_sign'])
    if good:
        xm, pm, fm = mover(t, [(0, 300), (1.4, 560), (4.5, 560), (6, 1150)])
        team_tx = [470, 640, 400]
        tx = [kf(t, [(0, team_x(300, k)), (1.7, team_tx[k]), (4.5, team_tx[k]), (6, team_tx[k] + 560 - 50 * k)]) for k in range(3)]
        lifted = 1.3 < t < 4.55
        pmain = lift() if lifted else pm
        J = place(pmain, xm, F, 1)
        beam_y = (J['lhd'][1] + J['rhd'][1]) / 2 - 4 if lifted else F - 22
        beam_x = xm if t > 1.3 else 520
        if t > 4.55: beam_y = min(F - 22, beam_y + (t - 4.55) * 2000)
        for k in range(3):
            x, p, f = mover(t, [(0, team_x(300, k)), (1.7, team_tx[k]), (4.5, team_tx[k]), (6, team_tx[k] + 560 - 50 * k)])
            if 1.75 < t < 4.5: p = crouch()
            draw_fig(c, place(p, x, F, f), FIG['team'])
        draw_fig(c, J, FIG['good'], label=M, glow=True)
        c.drawRect(skia.Rect.MakeLTRB(beam_x - 190, beam_y - 13, beam_x + 190, beam_y + 13), paint('#101115'))
        c.drawRect(skia.Rect.MakeLTRB(beam_x - 186, beam_y - 9, beam_x + 186, beam_y + 9), paint('#8b919d'))
        hazard_bar(c, beam_x - 186, beam_y - 9, beam_x - 150, beam_y + 9); hazard_bar(c, beam_x + 150, beam_y - 9, beam_x + 186, beam_y + 9)
        rocks = [(2.0, 520, 30, 3), (2.3, 610, 26, 4), (2.7, 470, 34, 5), (3.0, 660, 24, 6), (3.3, 560, 32, 7), (3.7, 500, 26, 8)]
        rocks_fall(c, t, lane, rocks, lambda x, tt: F - 236)
    else:
        xm, pm, fm = mover(t, [(0, 300), (1.4, 700), (4.4, 700), (5.6, 1200)])
        dragged = [kf(t, [(0, team_x(300, 0)), (1.5, 600), (1.9, 655), (6, 655)]),
                   kf(t, [(0, team_x(300, 1)), (1.6, 520), (6, 520)]), kf(t, [(0, team_x(300, 2)), (1.7, 440), (6, 440)])]
        hits = [3.05, 2.45, 2.85]
        for k in range(3):
            x = dragged[k]; _, p, f = mover(t, [(0, team_x(300, k)), (1.6 + .1 * k, dragged[k] if t > 1.9 else x), (6, x)])
            rot = 0
            if t > hits[k]:
                u = smooth((t - hits[k]) / .4)
                if k == 0: p = blend(stagger(), sit_sad(), smooth((t - hits[k] - .5) / .6))
                else: p = stand(); rot = -PI / 2 * u
            draw_fig(c, place(p, x, F, f, rot), FIG['team'])
        if 1.5 < t < 4.4: pm = cover(); fm = -1 if t < 1.9 else 1
        draw_fig(c, place(pm, xm, F, fm), FIG['bad'], label=M)
        rocks = [(2.0, 520, 30, 3), (2.3, 610, 26, 4), (2.6, 440, 34, 5), (2.8, 655, 24, 6), (3.3, 560, 32, 7), (3.7, 480, 26, 8)]
        rocks_fall(c, t, lane, rocks, lambda x, tt: F - 205)

def beat_gap(c, t, lane, role, ep, D, xoff):
    F = lane['F']; M = ep[role]; g0, g1 = 575, 715
    sign(c, (g0 + g1) / 2, lane, ep['_sign'])
    if role == 'bad':
        xm, pm, fm = mover(t, [(0, 300), (1.1, 560), (1.7, 790), (3.3, 1250)])
        yj = jump_y(t, 1.1, 1.7, 130)
        if 1.1 < t < 1.7: pm = run(1.2)
        draw_fig(c, place(pm, xm, F, fm, 0, yj), FIG['bad'], label=M)
        # T0 falls in
        if t < 1.55: x, p, f = mover(t, [(0, team_x(300, 0)), (1.55, g0 + 5)]); y = 0; a = 1; rot = 0
        else:
            dt = t - 1.55; x = g0 + 5 + 120 * dt; y = -.5 * 2400 * dt * dt; p = cover(); f = 1; rot = dt * 3; a = clamp(1 - dt / .7)
        draw_fig(c, place(p, x, F, f, rot, y), FIG['team'], a)
        for k in (1, 2):
            x, p, f = mover(t, [(0, team_x(300, k)), (1.8, g0 - 60 - 75 * (k - 1)), (6, g0 - 60 - 75 * (k - 1))])
            if t > 2.1: p = blend(head_hands(), sad(), smooth((t - 3.6) / .6))
            draw_fig(c, place(p, x, F, f), FIG['team'])
    else:
        bridge = 1.15 < t < 4.6
        if t < 1.15: xm, pm, fm = mover(t, [(0, 300), (1.15, 548)]); rot = 0; yo = 0
        elif t < 3.9: xm = 548; pm = stretch(); fm = 1; rot = PI / 2 * smooth((t - 1.15) / .45); yo = 0
        else:
            u = smooth((t - 3.9) / .7); xm = lerp(548, 770, u); pm = stretch() if u < .5 else run(phase_of(xm)); rot = PI / 2 * (1 - u); fm = 1
            yo = jump_y(t, 3.9, 4.6, 90)
            if t > 4.6: xm, pm, fm = mover(t, [(4.6, 770), (6, 1250)])
        # leader drawn first (team walks on him)
        Jl = place(pm, xm, F, fm, rot, yo) if not (1.15 < t < 3.9) else None
        if Jl is None:
            Jl = place(pm, xm, F, 1, rot); dx = g0 - 30 - min(Jl['lft'][0], Jl['rft'][0])
            if rot > 1.2: Jl = {k: (v[0] + dx * smooth((t - 1.15) / .45), v[1] + (F - 8) - max(q[1] for q in Jl.values()) + 4) for k, v in Jl.items()}
        draw_fig(c, Jl, FIG['good'], label=M, glow=True)
        for k in range(3):
            st = 1.75 + .55 * k
            x, p, f = mover(t, [(0, team_x(300, k)), (1.6, team_x(560, k) + 20), (st, team_x(560, k) + 20), (st + 1.3, 860 - 75 * k), (4.4, 860 - 75 * k), (6, 1300 - 75 * k)])
            yo2 = 18 if (g0 - 90 < x < g1 + 10 and 1.6 < t < 4.0) else 0
            if 3.7 < t < 4.4 and k == 0: p = reach(); f = -1
            draw_fig(c, place(p, x, F, f, 0, yo2), FIG['team'])

def beat_gate(c, t, lane, role, ep, D, xoff):
    F = lane['F']; M = ep[role]; gx = 640
    sign(c, gx, lane, ep['_sign'])
    if role == 'bad': gb = kf(t, [(0, 310), (1.2, 310), (2.0, 0)], lambda u: u * u)
    else: gb = kf(t, [(0, 310), (1.0, 310), (1.35, 228), (4.05, 228), (4.3, 0)], lambda u: u * u)
    def gate():
        top = F - 360
        c.drawRect(skia.Rect.MakeLTRB(gx - 70, top - 30, gx + 70, top + 10), paint('#2a2e37'))
        hazard_bar(c, gx - 70, top + 2, gx + 70, top + 12)
        c.save(); c.clipRect(skia.Rect.MakeLTRB(gx - 40, top + 10, gx + 40, F - 14))
        by = F - 14 - gb
        c.drawRect(skia.Rect.MakeLTRB(gx - 34, top - 300 + (F - 14 - gb - top), gx + 34, by), paint('#0f1014', 180))
        for i in range(5): c.drawLine(gx - 30 + i * 15, top - 400, gx - 30 + i * 15, by, paint('#a7adb8', stroke=7, cap=False))
        for j in range(12): c.drawLine(gx - 34, by - 12 - j * 48, gx + 34, by - 12 - j * 48, paint('#a7adb8', stroke=7, cap=False))
        c.restore()
        c.drawRect(skia.Rect.MakeLTRB(gx - 56, top + 10, gx - 40, F - 14), paint('#1d2027'))
    gate()
    if role == 'bad':
        xm, pm, fm = mover(t, [(0, 300), (1.45, 640), (1.75, 770), (3.3, 1250)])
        if 1.25 < t < 1.8: pm = blend(run(phase_of(xm)), crouch(), .7)
        draw_fig(c, place(pm, xm, F, fm), FIG['bad'], label=M)
        for k in range(3):
            stop = gx - 75 - 72 * k
            x, p, f = mover(t, [(0, team_x(300, k)), (2.0 + .1 * k, stop), (6, stop)])
            if t > 2.15 and k == 0: p = blend(P(t=.15, ls=2.1, le=.4, rs=2.0, re=.5), sad(), smooth((t - 3.8) / .5))
            elif t > 2.4: p = blend(stand(), head_hands(), smooth((t - 2.4) / .4))
            draw_fig(c, place(p, x, F, f), FIG['team'])
    else:
        if t < 4.0: xm, pm, fm = mover(t, [(0, 300), (1.0, 640)]); pm = lift() if t > 1.0 else pm
        else:
            xm, pm, fm = mover(t, [(4.0, 640), (4.4, 790), (4.8, 830), (6, 1250)])
            if t < 4.4: pm = blend(run(phase_of(xm)), crouch(), .7)
        for k in range(3):
            st = 1.2 + .45 * k
            x, p, f = mover(t, [(0, team_x(300, k)), (st, team_x(560, k)), (st + 1.0, 950 - 80 * k), (4.4, 950 - 80 * k), (6, 1350 - 80 * k)])
            if 3.7 < t < 4.4 and k == 2: p = cheer(.0)
            draw_fig(c, place(p, x, F, f), FIG['team'])
        draw_fig(c, place(pm, xm, F, fm), FIG['good'], label=M, glow=True)
    # front post
    c.drawRect(skia.Rect.MakeLTRB(gx + 40, F - 370, gx + 58, F - 14), paint('#1d2027'))
    hazard_bar(c, gx + 40, F - 120, gx + 58, F - 14)

def boulder(c, x, F, r, ang):
    y = F - 14 - r
    c.drawCircle(x, y + r - 4, r * .9, paint('#000000', 110, blur=12))
    c.drawCircle(x, y, r + 4, paint('#101115')); c.drawCircle(x, y, r, paint('#5f6470'))
    for i, (a, d, rr) in enumerate([(0, .5, .2), (1.7, .6, .14), (3.1, .35, .17), (4.4, .65, .12), (5.4, .2, .1)]):
        aa = a + ang; c.drawCircle(x + math.cos(aa) * r * d, y + math.sin(aa) * r * d, r * rr, paint('#464a54'))
    c.drawCircle(x - r * .3, y - r * .35, r * .5, paint('#ffffff', 22))

def beat_boulder(c, t, lane, role, ep, D, xoff):
    F = lane['F']; M = ep[role]; R = 105
    sign(c, 560, lane, ep['_sign'])
    if role == 'bad':
        bx = kf(t, [(0, 470), (.8, 470), (6, 640)], lambda u: u)
        boulder(c, bx, F, R, (bx - 470) / R)
        k_ = t
        Jb = place(sit_top(k_), bx + 5, F - 2 * R + 18, 1)
        for k in range(3):
            x = bx - R - 32 - 62 * k if t > .8 else kf(t, [(0, team_x(300, k) - 100), (.8, 470 - R - 32 - 62 * k)])
            p = push(t * 3 + k, 1) if t > .8 else run(phase_of(x))
            if k: p = blend(p, P(t=.9, ht=-.3, lt=-.6, lk=.2, rt=.1, rk=.5, ls=1.7, le=.1, rs=1.6, re=.2), .3)
            draw_fig(c, place(p, x, F, 1), FIG['team'])
        draw_fig(c, Jb, FIG['bad'], label=M)
        for i in range(3):  # shouting marks
            a = .5 + .5 * math.sin(t * 9 + i)
            c.drawLine(bx + 95 + i * 6, F - 2 * R - 120 + i * 26, bx + 130 + i * 10, F - 2 * R - 130 + i * 30, paint('#e0262f', 200 * a, stroke=5))
    else:
        bx = kf(t, [(0, 470), (.8, 470), (6, 900)], lambda u: u)
        boulder(c, bx, F, R, (bx - 470) / R)
        order = ['L', 0, 1, 2]
        for i, who in enumerate(order):
            x = bx - R - 32 - 62 * i if t > .8 else kf(t, [(0, 300 - 78 * i), (.8, 470 - R - 32 - 62 * i)])
            p = push(t * 5 + i, 1) if t > .8 else run(phase_of(x))
            if who == 'L': Jl = place(p, x, F, 1)
            else: draw_fig(c, place(p, x, F, 1), FIG['team'])
        draw_fig(c, Jl, FIG['good'], label=M, glow=True)

def beat_wall(c, t, lane, role, ep, D, xoff):
    F = lane['F']; M = ep[role]; LX, LH = 640, 220
    sign(c, LX + 140, lane, ep['_sign'])
    top = F - LH
    if role == 'bad':
        t0x, t0p, t0f = mover(t, [(0, team_x(300, 0)), (1.3, LX - 50), (6, LX - 50)])
        if 1.3 < t < 2.7: t0p = boost()
        elif t >= 2.7: t0p = blend(stand(), head_hands(), smooth((t - 3.2) / .5))
        if t < 1.5: xm, pm, fm = mover(t, [(0, 300), (1.0, LX - 140), (1.5, LX - 140)]); yo = 0; g = F
        elif t < 2.4:
            u = (t - 1.5) / .9; xm = lerp(LX - 140, LX + 80, smooth(u)); g = F if u < .5 else top
            yo = (jump_y(t, 1.5, 1.95, 120) if u < .5 else jump_y(t, 1.95, 2.4, 110)) + (95 if .3 < u < .55 else 0)
            pm = run(1.0)
            if u >= .5: yo = max(0, yo - LH * 0) ; g = top
        else: xm, pm, fm = mover(t, [(2.4, LX + 80), (3.8, 1250)]); g = top; yo = 0
        fm = 1
        for k in (1, 2):
            x, p, f = mover(t, [(0, team_x(300, k)), (1.9, LX - 60 - 80 * k), (6, LX - 60 - 80 * k)])
            if t > 2.6: p = blend(stand(), sad(), smooth((t - 3.6) / .5))
            draw_fig(c, place(p, x, F, f), FIG['team'])
        draw_fig(c, place(t0p, t0x, F, t0f), FIG['team'])
        draw_fig(c, place(pm, xm, g, fm, 0, yo), FIG['bad'], label=M)
    else:
        if t < 4.0:
            lx, lp, lf = mover(t, [(0, 300), (1.1, LX - 50), (4.0, LX - 50)]); lg = F; lyo = 0
            if t > 1.1: lp = boost()
        else:
            u = (t - 4.0) / .6; lx = lerp(LX - 50, LX + 60, smooth(u)); lp = climb(t * 12) if u < 1 else stand()
            lg = top if u > .55 else F; lyo = jump_y(t, 4.0, 4.6, 260) if u < .55 else 0
            if t > 4.6: lx, lp, lf = mover(t, [(4.6, LX + 60), (6, 1200)]); lyo = 0
        for k in range(3):
            j0 = 1.4 + .8 * k; dest = LX + 200 - 70 * k
            if t < j0: x, p, f = mover(t, [(0, team_x(300, k)), (j0, LX - 140)]); g = F; yo = 0
            elif t < j0 + .8:
                u = (t - j0) / .8; x = lerp(LX - 140, dest, smooth(u)); p = run(1.0); f = 1
                g = F if u < .45 else top; yo = (jump_y(t, j0, j0 + .36, 140) + (90 if .2 < u < .45 else 0)) if u < .45 else jump_y(t, j0 + .36, j0 + .8, 60)
            else:
                x, p, f = mover(t, [(j0 + .8, dest), (4.7, dest), (6, dest + 420)]); g = top; yo = 0
                if k == 2 and 3.4 < t < 4.6: p = reach(); f = -1
            draw_fig(c, place(p, x, g, f, 0, yo), FIG['team'])
        draw_fig(c, place(lp, lx, lg, 1, 0, lyo), FIG['good'], label=M, glow=True)

def beat_mistake(c, t, lane, role, ep, D, xoff):
    F = lane['F']; M = ep[role]
    sign(c, 520, lane, ep['_sign'])
    trip = 1.25
    # T1 (the one who trips) and the box
    if t < trip: x1, p1, f1 = mover(t, [(0, 150), (trip, 470)]); rot1 = 0
    else: x1 = 470 + 50 * smooth((t - trip) / .4); p1 = stand(); f1 = 1; rot1 = PI / 2 * smooth((t - trip) / .35)
    bxp = x1 + 40 if t < trip else 520 + 150 * smooth((t - trip) / .6)
    bang = 0 if t < trip else 2.4 * smooth((t - trip) / .6)
    def box(x, y, a):
        c.save(); c.translate(x, y); c.rotate(a * 57.3)
        c.drawRect(skia.Rect.MakeLTRB(-34, -30, 34, 30), paint('#101115')); c.drawRect(skia.Rect.MakeLTRB(-30, -26, 30, 26), paint('#b8894f'))
        c.drawLine(-30, 0, 30, 0, paint('#8a6435', stroke=5)); c.restore()
    if role == 'bad':
        xm, pm, fm = mover(t, [(0, 380), (1.2, 700), (4.4, 700), (6, 1200)])
        if 1.6 < t < 4.4: pm = point(t); fm = -1
        if t > 3.6: p1 = blend(stand(), sad(), 1.); rot1 = PI / 2 * (1 - smooth((t - 3.6) / .6)); x1 = 520 + (0 if t < 4.4 else (t - 4.4) * 220); p1 = walk(phase_of(x1)) if t > 4.4 else p1; p1['ht'] = .5; p1['t'] = .25
        for i in range(3):
            if 1.7 < t < 4.3:
                a = .5 + .5 * math.sin(t * 12 + i * 2)
                text(c, '!', 640 - 40 * i, F - 260 - 20 * (i % 2), 'b', 54, '#e0262f', 255 * a)
        x0, p0, f0 = mover(t, [(0, 300), (1.2, 610), (4.5, 610), (6, 1100)])
        draw_fig(c, place(p0, x0, F, f0), FIG['team'])
        x2, p2, f2 = mover(t, [(0, 70), (1.2, 380), (4.5, 380), (6, 900)])
        draw_fig(c, place(p2, x2, F, f2), FIG['team'])
        draw_fig(c, place(p1, x1, F, f1, rot1), FIG['team'])
        box(bxp, F - 44 if t > trip + .5 else F - 120 + 76 * smooth((t - trip) / .5) if t > trip else F - 125, bang)
        draw_fig(c, place(pm, xm, F, fm), FIG['bad'], label=M)
    else:
        if t < 1.6: xm, pm, fm = mover(t, [(0, 380), (1.2, 700), (1.6, 700)])
        elif t < 2.4: xm, pm, fm = mover(t, [(1.6, 700), (2.4, 590)]); fm = -1
        elif t < 4.4:
            xm = 590; fm = -1; pm = reach() if t < 3.2 else blend(reach(), P(t=0, rs=2.2, re=.4), smooth((t - 3.2) / .4))
        else: xm, pm, fm = mover(t, [(4.4, 590), (6, 1100)])
        if t > 2.9:
            u = smooth((t - 2.9) / .6); rot1 = PI / 2 * (1 - u); x1 = 520
            if t > 4.4: x1, p1, f1 = mover(t, [(4.4, 520), (6, 1000)]); rot1 = 0
        x0, p0, f0 = mover(t, [(0, 300), (1.2, 640), (4.5, 640), (6, 1180)])
        draw_fig(c, place(p0, x0, F, f0), FIG['team'])
        x2, p2, f2 = mover(t, [(0, 70), (1.2, 380), (4.5, 380), (6, 900)])
        draw_fig(c, place(p2, x2, F, f2), FIG['team'])
        draw_fig(c, place(p1, x1, F, f1, rot1), FIG['team'])
        by = F - 125 if t < trip else (F - 120 + 76 * smooth((t - trip) / .5) if t < trip + .5 else F - 44)
        if t > 4.0: bxp = kf(t, [(4.0, 670), (4.4, x1 + 40 if t > 4.4 else 560)]); by = kf(t, [(4.0, F - 44), (4.4, F - 125)]); bang = 0
        if t > 4.4: bxp = x1 + 40
        box(bxp, by, bang)
        draw_fig(c, place(pm, xm, F, fm), FIG['good'], label=M, glow=True)

def trophy(c, x, y, s=1., glow=0.):
    if glow: light_glow(c, x, y - 40 * s, 160 * s, glow, '#ffd34d')
    g = '#f2b632'; d = '#9c6c10'
    p = skia.Path(); p.moveTo(x - 34 * s, y - 92 * s); p.lineTo(x + 34 * s, y - 92 * s); p.lineTo(x + 24 * s, y - 50 * s)
    p.quadTo(x, y - 30 * s, x - 24 * s, y - 50 * s); p.close()
    c.drawPath(p, paint('#14161c', stroke=8)); c.drawPath(p, paint(g))
    c.drawRect(skia.Rect.MakeLTRB(x - 6 * s, y - 40 * s, x + 6 * s, y - 14 * s), paint(d))
    c.drawRect(skia.Rect.MakeLTRB(x - 24 * s, y - 16 * s, x + 24 * s, y), paint(d))
    for sx in (-1, 1):
        c.drawCircle(x + sx * 38 * s, y - 76 * s, 13 * s, paint(g, stroke=6 * s))

def beat_credit(c, t, lane, role, ep, D, xoff):
    F = lane['F']; M = ep[role]
    sign(c, 640, lane, ep['_sign'])
    ty = kf(t, [(0, lane['C'] - 60), (1.0, lane['C'] - 60), (1.7, F - 14)], lambda u: u * u)
    if role == 'bad':
        xm, pm, fm = mover(t, [(0, 300), (1.4, 600)])
        for k in range(3):
            x, p, f = mover(t, [(0, team_x(300, k)), (1.4, team_x(600, k))])
            if t > 2.6: p = blend(stand(), sad(), smooth((t - 2.6) / .6))
            draw_fig(c, place(p, x, F, f), FIG['team'], 1 - .45 * smooth((t - 2.2) / .6))
        if t > 2.0:
            pm = cheer(); J = place(pm, 640, F, 1); hx = (J['lhd'][0] + J['rhd'][0]) / 2; hy = (J['lhd'][1] + J['rhd'][1]) / 2
            c.drawPath(skia.Path.Polygon([(640, lane['C']), (520, F), (760, F)], True), paint('#fff2c0', 40 * smooth((t - 2.0) / .4)))
            if t < 2.3: J = place(blend(crouch(), cheer(), smooth((t - 2.0) / .3)), lerp(600, 640, smooth((t - 2.0) / .3)), F, 1)
            draw_fig(c, J, FIG['bad'], label=M)
            trophy(c, hx, hy + 8, 1.0, .6)
        else:
            trophy(c, 660, ty, 1.0, .3); draw_fig(c, place(pm, xm, F, fm), FIG['bad'], label=M)
    else:
        xm, pm, fm = mover(t, [(0, 300), (1.4, 600), (2.3, 600), (2.7, 700)])
        tpos = None
        for k in range(3):
            x, p, f = mover(t, [(0, team_x(300, k)), (1.4, team_x(600, k)), (2.4, team_x(600, k)), (2.9, team_x(600, k) + 40)])
            if t >= 3.0:
                p = cheer(abs(math.sin(t * 6 + k))); yo = 30 * abs(math.sin(t * 6 + k))
                Jt = place(p, x, F, 1, 0, yo)
                if k == 0: tpos = ((Jt['lhd'][0] + Jt['rhd'][0]) / 2, (Jt['lhd'][1] + Jt['rhd'][1]) / 2 + 8)
                draw_fig(c, Jt, FIG['team'])
            else: draw_fig(c, place(p, x, F, f), FIG['team'])
        if t < 2.0: trophy(c, 660, ty, 1.0, .3)
        elif t < 3.0:
            u = smooth((t - 2.0) / 1.0); hx = lerp(660, team_x(600, 0) + 70, u); trophy(c, hx, lerp(F - 14, F - 120, u), 1.0, .4)
            pm = reach() if t < 2.3 else P(t=.1, rs=1.6, re=.1); fm = 1 if t < 2.3 else -1
        else:
            trophy(c, tpos[0], tpos[1], 1.0, .7); pm = clap(t); fm = -1
            for i in range(26):  # confetti
                rnd = random.Random(i); px = 250 + rnd.random() * 600; py = lane['C'] + ((t - 3.0) * (160 + rnd.random() * 120) + rnd.random() * 200) % (F - lane['C'])
                c.drawRect(skia.Rect.MakeXYWH(px, py, 10, 16), paint(['#f2b632', '#ffffff', '#e8b923', '#9ad3ff'][i % 4], 220))
        if t > 2.7: xm = 700
        draw_fig(c, place(pm, xm, F, fm), FIG['good'], label=M, glow=True)

def beat_door(c, t, lane, role, ep, D, xoff):
    F = lane['F']; M = ep[role]; dx = 820
    if role == 'bad':
        op = kf(t, [(0, 0), (1.5, 0), (1.8, 1), (2.3, 1), (2.5, 0)]); lt_ = kf(t, [(0, 0), (1.5, 0), (1.8, 1), (2.3, 1), (2.5, 0)])
        draw_door(c, dx, F, op, lt_, word=ep['_sign'])
        for k in range(3):
            x, p, f = mover(t, [(0, team_x(300, k)), (1.5, team_x(700, k))])
            if t > 2.6: p = blend(stand(), sit_sad(), smooth((t - 3.2) / .8))
            draw_fig(c, place(p, x, F, f), FIG['team'])
        xm, pm, fm = mover(t, [(0, 300), (1.4, 730), (1.6, 730), (2.3, 830)])
        draw_fig(c, place(pm, xm, F, fm), FIG['bad'], clamp((2.3 - t) / .4), label=M)
        if t > 2.5:  # darkness falls on the team
            c.drawRect(skia.Rect.MakeLTRB(0, lane['C'], W, F + 2), paint('#000000', 130 * smooth((t - 2.5) / .8)))
            light_glow(c, dx, F - 20, 120, .25)
    else:
        op = kf(t, [(0, 0), (1.4, 0), (1.8, 1)]); lt_ = kf(t, [(0, 0), (1.4, 0), (1.9, 1), (4.8, 1.6)])
        draw_door(c, dx, F, op, min(1, lt_), word=ep['_sign'])
        if t < 1.4: xm, pm, fm = mover(t, [(0, 300), (1.3, 700)])
        elif t < 3.9: xm = 700; pm = P(t=0, rs=1.55, re=.05, ls=.2) if t < 2.0 else P(t=0, rs=1.5, re=0, ls=-.6 + .3 * math.sin(t * 6), le=.6); fm = 1
        else: xm, pm, fm = mover(t, [(3.9, 700), (4.6, 830)])
        for k in range(3):
            st = 1.8 + .5 * k
            x, p, f = mover(t, [(0, team_x(300, k)), (1.4, team_x(620, k)), (st, team_x(620, k)), (st + .8, 840)])
            a = clamp((st + .8 - t) / .35) if t > st + .45 else 1
            draw_fig(c, place(p, x, F, f), FIG['team'], a)
        draw_fig(c, place(pm, xm, F, fm), FIG['good'], clamp((4.6 - t) / .4) if t > 4.2 else 1, label=M, glow=True)
        if lt_ > 1: c.drawRect(skia.Rect.MakeLTRB(0, lane['C'], W, lane['F']), paint('#fff1c8', 60 * (lt_ - 1)))

# ------------------------------------------------------------------ solo beats
def solo_fig(c, J, role, ep, a=1.):
    draw_fig(c, J, FIG[role], a, label=ep[role], glow=role == 'good')

def beat_s_wall(c, t, lane, role, ep, D, xoff):
    F = lane['F']; WX, WH = 630, 250
    c.drawRect(skia.Rect.MakeLTRB(WX - 34, F - 14 - WH, WX + 34, F - 14), paint('#101115'))
    c.drawRect(skia.Rect.MakeLTRB(WX - 30, F - 10 - WH, WX + 30, F - 14), paint('#4a505d'))
    for j in range(5): c.drawLine(WX - 30, F - 14 - j * 50, WX + 30, F - 14 - j * 50, paint('#000000', 80, stroke=3))
    text(c, ep['_sign'], WX, F - WH - 40, 'b', 30, '#f2b632', spacing=3)
    if t < 1.5: x, p, f = mover(t, [(0, 220), (1.5, 560)]); yo = 0
    elif t < 1.9: x = lerp(560, 515, ease((t - 1.5) / .4)); p = stagger(); f = 1; yo = 0
    elif role == 'bad':
        x = 515; f = 1; yo = 0; p = blend(stagger(), sit_sad(), smooth((t - 2.1) / .7))
    else:
        if t < 2.7: x, p, f = mover(t, [(1.9, 515), (2.7, 380)]); f = 1; yo = 0
        elif t < 3.2: x, p, f = mover(t, [(2.7, 380), (3.2, 560)]); yo = 0
        elif t < 4.0:
            u = (t - 3.2) / .8; x = lerp(560, 740, smooth(u)); p = climb(t * 14) if u < .5 else run(2.0); f = 1
            yo = jump_y(t, 3.2, 4.0, WH + 50)
        else: x, p, f = mover(t, [(4.0, 740), (5.8, 1250)]); yo = 0
    solo_fig(c, place(p, x, F, f, 0, yo), role, ep)

def beat_s_gap(c, t, lane, role, ep, D, xoff):
    F = lane['F']; g0, g1 = 560, 720
    sign(c, 640, lane, ep['_sign'])
    if t < 1.6: x, p, f = mover(t, [(0, 220), (1.6, 520)]); yo = 0
    elif t < 2.4: x = 520; p = look_down(); f = 1; yo = 0
    elif role == 'bad':
        if t < 4.0: x, p, f = mover(t, [(2.4, 520), (4.0, 330)]); f = -1; yo = 0
        else: x = 330; p = blend(stand(), sit_sad(), smooth((t - 4.0) / .7)); f = -1; yo = 0
    else:
        if t < 3.0: x, p, f = mover(t, [(2.4, 520), (3.0, 330)]); f = 1; yo = 0
        elif t < 3.5: x, p, f = mover(t, [(3.0, 330), (3.5, 545)]); yo = 0
        elif t < 4.1: x = lerp(545, 760, (t - 3.5) / .6); p = run(1.3); f = 1; yo = jump_y(t, 3.5, 4.1, 150)
        else: x, p, f = mover(t, [(4.1, 760), (5.8, 1250)]); yo = 0
    solo_fig(c, place(p, x, F, f, 0, yo), role, ep)

def beat_s_rocks(c, t, lane, role, ep, D, xoff):
    F = lane['F']
    sign(c, 560, lane, ep['_sign'])
    rocks = [(1.4, 470, 30, 11), (1.8, 600, 26, 12), (2.2, 520, 34, 13), (2.6, 680, 24, 14), (3.0, 560, 30, 15), (3.4, 640, 28, 16), (3.8, 720, 26, 17), (4.2, 800, 30, 18)]
    if role == 'bad':
        if t < 1.5: x, p, f = mover(t, [(0, 220), (1.5, 430)])
        elif t < 2.6: x, p, f = mover(t, [(1.5, 430), (1.8, 430), (2.6, 170)]); p = stagger() if t < 1.8 else p
        else: x = 170; f = -1; p = blend(cover(), crouch(), .6)
        rocks_fall(c, t, lane, rocks, lambda xx, tt: F - 14)
    else:
        x = kfl(t, [(0, 220), (5.8, 1150)]); f = 1; p = walk(phase_of(x), .7)
        if t > 1.3: p = blend(p, cover(), .8); p['lt'], p['rt'] = walk(phase_of(x), .6)['lt'], walk(phase_of(x), .6)['rt']
        def stop(xx, tt):
            fx = kfl(tt + .3, [(0, 220), (5.8, 1150)])
            return F - 232 if abs(xx - fx) < 70 else F - 14
        rocks = [(t0, kfl(t0 + .3, [(0, 220), (5.8, 1150)]) + d, r, s) for (t0, xx, r, s), d in zip(rocks, [-20, 10, 0, 25, -15, 5, 20, -10])]
        rocks_fall(c, t, lane, rocks, stop)
    solo_fig(c, place(p, x, F, f), role, ep)

def beat_s_doors(c, t, lane, role, ep, D, xoff):
    F = lane['F']; DX = [330, 600, 870]
    knocks = [1.0, 2.9, 4.7]
    for i, dx in enumerate(DX):
        opened = role == 'good' and i == 2 and t > 5.3
        draw_door(c, dx, F, smooth((t - 5.3) / .4) if opened else 0, smooth((t - 5.3) / .5) if opened else 0, w=110, h=240)
        no = t > knocks[i] + .7 and (role == 'good' and i < 2 or role == 'bad' and i == 0)
        if no:
            u = ease((t - knocks[i] - .7) / .25)
            c.save(); c.translate(dx, F - 300); c.rotate(-8); c.scale(.6 + .4 * u, .6 + .4 * u)
            rrect(c, -62, -36, 62, 30, 8, paint('#e0262f', 230 * u)); text(c, 'NO', 0, 16, 'b', 46, '#ffffff', 255 * u, shadow=False); c.restore()
        if role == 'good' and i == 2 and t > 5.4:
            u = ease((t - 5.4) / .3); text(c, ep['_sign'] or 'YES', dx, F - 300, 'b', 54, '#f2b632', 255 * u)
    if role == 'bad':
        if t < 1.0: x, p, f = mover(t, [(0, 120), (.9, 265), (1.0, 265)])
        elif t < 1.7: x = 265; f = 1; p = knock(t)
        else: x = 265; f = 1; p = blend(sad(), sit_sad(), smooth((t - 2.3) / .7))
        solo_fig(c, place(p, x, F, f), role, ep)
    else:
        a = 1
        if t < 1.0: x, p, f = mover(t, [(0, 120), (.9, 265), (1.0, 265)])
        elif t < 1.9: x = 265; f = 1; p = knock(t) if t < 1.6 else sad()
        elif t < 2.9: x, p, f = mover(t, [(1.9, 265), (2.8, 535), (2.9, 535)])
        elif t < 3.8: x = 535; f = 1; p = knock(t) if t < 3.5 else sad()
        elif t < 4.7: x, p, f = mover(t, [(3.8, 535), (4.6, 805), (4.7, 805)])
        elif t < 5.6: x = 805; f = 1; p = knock(t) if t < 5.3 else stand()
        else: x, p, f = mover(t, [(5.6, 805), (6.4, 880)]); a = clamp((6.5 - t) / .5)
        solo_fig(c, place(p, x, F, f), role, ep, a)

STEP_W, STEP_H, STEP_X, NSTEP = 92, 38, 300, 7
def stairs(c, F):
    for i in range(NSTEP):
        x0 = STEP_X + i * STEP_W; top = F - 14 - (i + 1) * STEP_H
        c.drawRect(skia.Rect.MakeLTRB(x0, top, W + 40, F - 14), paint('#3f4552'))
        c.drawRect(skia.Rect.MakeLTRB(x0, top, W + 40, top + 8), paint('#6b7282'))
        c.drawLine(x0, top, x0, F - 14, paint('#101115', stroke=4))
def stair_ground(x, F):
    i = int((x - STEP_X + 25) // STEP_W) + 1
    return F - clamp(i, 0, NSTEP) * STEP_H

def beat_s_stairs(c, t, lane, role, ep, D, xoff):
    F = lane['F']; stairs(c, F)
    word = ep['_sign'] or 'DAY'
    if role == 'bad':
        x = kf(t, [(0, 150), (1.0, 300), (2.2, 300 + STEP_W * 2.3)])
        n = int(kf(t, [(0, 1), (2.2, max(3, ep.get('count_to', 100) // 12))], lambda u: u))
        if t < 2.2: _, p, f = mover(t, [(0, 150), (1.0, 300), (2.2, 300 + STEP_W * 2.3)]); p = walk(phase_of(x), 1.)
        else: p = blend(stand(), sit_sad(), smooth((t - 2.4) / .7)); f = 1
        g = stair_ground(x, F)
        solo_fig(c, place(p, x, g, 1), role, ep)
    else:
        x = kf(t, [(0, 150), (1.0, 300), (4.8, STEP_X + STEP_W * (NSTEP - .4))], lambda u: u)
        n = int(kf(t, [(0, 1), (4.8, ep.get('count_to', 100))], lambda u: u ** 1.4))
        g = stair_ground(x, F)
        p = walk(phase_of(x), 1.) if t < 4.8 else cheer(abs(math.sin(t * 7)))
        yo = 25 * abs(math.sin(t * 7)) if t > 4.8 else 0
        if t > 4.8: light_glow(c, x, g - 120, 240, .6)
        solo_fig(c, place(p, x, g, 1, 0, yo), role, ep)
    text(c, '%s %d' % (word, n), 70, lane['C'] + 80, 'bb', 64, '#f2b632' if role == 'good' else '#e0262f', align='l', spacing=2)

def barbell(c, x, y):
    c.drawLine(x - 110, y, x + 110, y, paint('#101115', stroke=12)); c.drawLine(x - 110, y, x + 110, y, paint('#9aa0ab', stroke=6))
    for s in (-1, 1):
        for k, (hh, ww) in enumerate([(70, 14), (54, 12)]):
            xx = x + s * (86 - k * 16)
            rrect(c, xx - ww / 2, y - hh / 2, xx + ww / 2, y + hh / 2, 4, paint('#101115')); rrect(c, xx - ww / 2 + 3, y - hh / 2 + 3, xx + ww / 2 - 3, y + hh / 2 - 3, 3, paint('#2f333c'))

def beat_s_weight(c, t, lane, role, ep, D, xoff):
    F = lane['F']; BX = 560; word = ep['_sign'] or 'REPS'
    sign(c, BX, lane, word)
    if t < 1.1:
        x, p, f = mover(t, [(0, 200), (1.1, BX)]); solo_fig(c, place(p, x, F, f), role, ep); barbell(c, BX + 0, F - 50); reps = 0
    else:
        if role == 'bad':
            if t < 2.3: u = smooth((t - 1.1) / .5) * (1 - smooth((t - 1.9) / .4)); p = press(u)
            else: p = blend(stand(), sit_sad(), smooth((t - 2.6) / .7))
            reps = 1 if t > 1.6 else 0
        else:
            k = (t - 1.1) / .75; reps = min(int(k + .5), 6); u = .5 - .5 * math.cos(min(k, 5.5) * 2 * PI) if t < 5.4 else 1
            p = press(u) if t < 5.4 else press(1)
        J = place(p, BX, F, 1)
        if role == 'bad' and t > 2.3:
            by = kf(t, [(2.3, (J['lhd'][1] + J['rhd'][1]) / 2), (2.6, F - 50)], lambda u: u * u); barbell(c, BX + 60, min(by, F - 50))
            solo_fig(c, J, role, ep)
        else:
            solo_fig(c, J, role, ep); barbell(c, BX + 8, (J['lhd'][1] + J['rhd'][1]) / 2)
        if role == 'good' and t > 5.4: light_glow(c, BX, F - 200, 240, .5)
    text(c, '%d' % reps, W - 70, lane['C'] + 80, 'bb', 80, '#f2b632' if role == 'good' else '#e0262f', align='r')

def phone(c, x, y, a, glow=0.):
    if glow: light_glow(c, x, y, 120, glow, '#7cc4ff')
    c.save(); c.translate(x, y); c.rotate(a * 57.3)
    rrect(c, -16, -28, 16, 28, 6, paint('#101115')); rrect(c, -12, -23, 12, 23, 4, paint('#9ad3ff')); c.restore()

def beat_s_phone(c, t, lane, role, ep, D, xoff):
    F = lane['F']; PX = 520
    sign(c, PX, lane, ep['_sign'])
    if t < 1.2:
        x, p, f = mover(t, [(0, 180), (1.2, PX - 40)])
        phone(c, PX + 10, F - 20, 1.57, .5 + .5 * math.sin(t * 10)); solo_fig(c, place(p, x, F, f), role, ep); return
    if role == 'bad':
        p = blend(crouch(), phone_sit(), smooth((t - 1.4) / .6)); J = place(p, PX - 40, F, 1)
        hx = (J['lhd'][0] + J['rhd'][0]) / 2; hy = (J['lhd'][1] + J['rhd'][1]) / 2
        solo_fig(c, J, role, ep); phone(c, hx + 4, hy - 6, -.3, .7)
        hrs = int(kf(t, [(1.6, 0), (5.8, 5)], lambda u: u))
        if t > 1.8: text(c, '%d HRS' % max(1, hrs), PX - 40, lane['C'] + 150, 'bb', 64, '#7cc4ff')
    else:
        if t < 2.2:
            p = blend(crouch(), P(t=.05, ht=.4, rs=1.3, re=1.4, ls=.2), smooth((t - 1.3) / .5)); J = place(p, PX - 40, F, 1)
            hx = (J['rhd'][0]); hy = J['rhd'][1]; solo_fig(c, J, role, ep); phone(c, hx + 6, hy - 10, -.3, .6)
        else:
            dt = t - 2.2
            if dt < .3: p = P(t=-.1, rs=2.9, re=.2); x = PX - 40
            else: x, p, f = mover(t, [(2.5, PX - 40), (5.8, 1250)])
            solo_fig(c, place(p, x, F, 1), role, ep)
            phone(c, PX - 30 - 500 * dt, F - 230 - 900 * dt + 1200 * dt * dt, dt * 12, .2)

def beat_s_goal(c, t, lane, role, ep, D, xoff):
    F = lane['F']; dx = 820
    if role == 'bad':
        draw_door(c, dx, F, 0, 0, word=ep['_sign'])
        x = 260; p = sit_sad() if t > .0 else stand()
        solo_fig(c, place(p, x, F, 1), role, ep)
        c.drawRect(skia.Rect.MakeLTRB(0, lane['C'], W, F + 2), paint('#000000', 90 + 40 * smooth(t / 3)))
    else:
        op = kf(t, [(0, 0), (1.6, 0), (2.0, 1)]); lt_ = kf(t, [(0, 0), (1.6, 0), (2.1, 1), (5, 1.7)])
        draw_door(c, dx, F, op, min(1, lt_), word=ep['_sign'])
        if t < 1.6: x, p, f = mover(t, [(0, 200), (1.5, 740)]); a = 1
        elif t < 2.6: x = 740; p = P(t=0, rs=1.55, re=0) if t < 2.1 else cheer(); f = 1; a = 1
        else: x, p, f = mover(t, [(2.6, 740), (3.6, 840)]); a = clamp((3.6 - t) / .5)
        solo_fig(c, place(p, x, F, f), role, ep, a)
        if lt_ > 1: c.drawRect(skia.Rect.MakeLTRB(0, lane['C'], W, F), paint('#fff1c8', 70 * (lt_ - 1)))

BEATS = dict(rocks=(beat_rocks, 6.0), gap=(beat_gap, 6.0), gate=(beat_gate, 6.0), boulder=(beat_boulder, 5.5), wall=(beat_wall, 6.0),
             mistake=(beat_mistake, 6.0), credit=(beat_credit, 6.0), door=(beat_door, 6.0),
             s_wall=(beat_s_wall, 6.0), s_gap=(beat_s_gap, 6.0), s_rocks=(beat_s_rocks, 6.0), s_doors=(beat_s_doors, 7.0),
             s_stairs=(beat_s_stairs, 6.0), s_weight=(beat_s_weight, 6.0), s_phone=(beat_s_phone, 6.0), s_goal=(beat_s_goal, 5.5))
FLOORS = dict(gap=lambda: dict(gaps=[(575, 715)]), s_gap=lambda: dict(gaps=[(560, 720)]), wall=lambda: dict(ledge=(640, 220)))

# ------------------------------------------------------------------ overlays
def parse_marked(s):
    out = []; on = False
    for i, part in enumerate(s.split('*')):
        if part: out.append((part, on))
        on = not on
    return out
def draw_marked(c, s, y, size, base, accent, a, k='b'):
    parts = parse_marked(s); f = font(k, size); w = sum(f.measureText(p) for p, _ in parts)
    while w > 960 and size > 36:
        size -= 2; f = font(k, size); w = sum(f.measureText(p) for p, _ in parts)
    x = W / 2 - w / 2
    for ptxt, acc in parts:
        text(c, ptxt, x, y, k, size, accent if acc else base, a, align='l'); x += f.measureText(ptxt)

def title(c, ep, t):
    a = 1.0
    u = ease((t + .3) / .5)
    y = 230 - 30 * (1 - u)
    f = font('b', 84); bad, good = ep['bad'], ep['good']
    wb, wv, wg = f.measureText(bad), font('b', 60).measureText(' vs '), f.measureText(good)
    tot = wb + wv + wg; scale = min(1, 980 / tot)
    c.save(); c.translate(W / 2, y); c.scale(scale, scale)
    x = -tot / 2
    text(c, bad, x, 0, 'b', 84, '#ff3b44', 255 * u, align='l'); x += wb
    text(c, ' vs ', x, -6, 'b', 60, '#f2b632', 255 * u, align='l'); x += wv
    text(c, good, x, 0, 'b', 84, '#ffffff', 255 * u, align='l')
    c.restore()
    lt = ep.get('_lastt0', 1e9)
    if t > lt + 1.0 and ep.get('_next'):
        k = ease((t - lt - 1.0) / .4)
        rrect(c, W / 2 - 330, 252, W / 2 + 330, 300, 24, paint('#0095f6', 235 * k))
        nxs = ('+ FOLLOW  •  KAL: %s' % ep['_next'][2]) if ep['_next'][3] else ('+ FOLLOW  •  KAL EP %02d: %s' % (ep['_next'][0], ep['_next'][2]))
        text(c, nxs, W / 2, 286, 'b', 26, '#ffffff', 255 * k, spacing=1, shadow=False)
    else:
        text(c, ep.get('label') or ('FARK DEKHO  •  EP %02d/30  •  ROZ 7:30 PM' % ep['n']), W / 2, 285, 'm', 28, '#c9ccd4', 220 * u, spacing=4)

_LOGO = None
def logo(c, x, y, h, a=1.):
    global _LOGO
    if _LOGO is None:
        _LOGO = skia.Image.open(os.path.join(ROOT, 'assets', 'vp_logo.png'))
    w = _LOGO.width() * h / _LOGO.height()
    p = skia.Paint(AntiAlias=True); p.setAlphaf(a)
    c.drawImageRect(_LOGO, skia.Rect.MakeXYWH(x, y, w, h), skia.SamplingOptions(skia.FilterMode.kLinear), p)
    return w

_AV = None
def avatar(c, cx, cy, r, a):
    global _AV
    if _AV is None: _AV = skia.Image.open(os.path.join(ROOT, 'assets', 'vinay_avatar.png'))
    c.drawCircle(cx, cy, r + 16, paint('#f2b632', 60 * a, blur=14))
    p = skia.Paint(AntiAlias=True); p.setAlphaf(a)
    c.drawImageRect(_AV, skia.Rect.MakeXYWH(cx - r, cy - r, 2 * r, 2 * r), skia.SamplingOptions(skia.FilterMode.kLinear), p)
    c.drawCircle(cx, cy, r + 3, paint('#f2b632', 255 * a, stroke=7))

def end_card(c, ep, u, t):
    c.drawRect(skia.Rect.MakeWH(W, H), paint('#07080b', 238 * u))
    a1 = ease((t - .2) / .45) * u; a2 = ease((t - .9) / .45) * u; a3 = ease((t - 1.5) / .4) * u
    a4 = ease((t - 1.9) / .45) * u; a5 = ease((t - 2.4) / .35) * u; a6 = ease((t - 3.5) / .4) * u
    y = 430
    for i, line in enumerate(ep['end'][0]): draw_marked(c, line, y + i * 86, 62, '#ffffff', '#ff3b44', 255 * a1)
    y2 = y + 86 * (len(ep['end'][0]) - 1) + 120
    for i, line in enumerate(ep['end'][1]): draw_marked(c, line, y2 + i * 86, 62, '#ffffff', '#f2b632', 255 * a2)
    yb = y2 + 86 * (len(ep['end'][1]) - 1) + 95
    text(c, ep['share'], W / 2, yb, 'm', 34, '#c9ccd4', 255 * a3)
    # follow block (person + button)
    rise = 40 * (1 - a4)
    cy = 1030 + rise
    avatar(c, W / 2, cy, 118, a4)
    text(c, 'Vinay Pandey', W / 2, cy + 178, 'b', 46, '#ffffff', 255 * a4)
    text(c, '@marketingguru_vp  •  25 saal field ka sach', W / 2, cy + 226, 'm', 30, '#c9ccd4', 255 * a4)
    if a5 > 0:
        followed = t > 3.05
        pulse = 1 + (.045 * math.sin(t * 9) if not followed else 0)
        bw, bh, by = 470, 104, cy + 262
        c.save(); c.translate(W / 2, by + bh / 2); c.scale(pulse * (.85 + .15 * a5), pulse * (.85 + .15 * a5))
        rrect(c, -bw / 2, -bh / 2, bw / 2, bh / 2, 22, paint('#000000', 120 * a5, blur=10))
        rrect(c, -bw / 2, -bh / 2, bw / 2, bh / 2, 22, paint('#3a3d45' if followed else '#0095f6', 255 * a5))
        if followed:
            text(c, 'FOLLOWING', -24, 17, 'b', 46, '#ffffff', 255 * a5, shadow=False, spacing=2)
            ck = skia.Path(); ck.moveTo(150, 0); ck.lineTo(166, 16); ck.lineTo(194, -16)
            c.drawPath(ck, paint('#ffffff', 255 * a5, stroke=8))
        else:
            text(c, '+  FOLLOW', 0, 17, 'b', 46, '#ffffff', 255 * a5, shadow=False, spacing=2)
        c.restore()
        # tap ripple
        if 2.75 < t < 3.5:
            k = (t - 2.75) / .75; tx, ty = W / 2 + 150, by + 70
            c.drawCircle(tx, ty, 20 + 90 * k, paint('#ffffff', 200 * (1 - k), stroke=6))
            c.drawCircle(tx, ty, 18, paint('#ffffff', 230 * (1 - k)))
    # tomorrow teaser
    nx = ep.get('_next')
    ty = cy + 470
    if nx: 
        lbl = 'KAL SHAAM 7:30  •  NEW YEAR SPECIAL' if nx[3] else ('KAL SHAAM 7:30  •  EP %02d' % nx[0]) if not ep.get('special') else '1 JAN SE ROZ 7:30  •  EP %02d/30' % nx[0]
        text(c, lbl, W / 2, ty, 'm', 30, '#f2b632', 255 * a6, spacing=4)
        text(c, nx[1], W / 2, ty + 58, 'b', 48, '#ffffff', 255 * a6)
    else:
        text(c, 'SEASON 2  •  FEBRUARY', W / 2, ty, 'm', 30, '#f2b632', 255 * a6, spacing=4)
        text(c, 'Follow karo, miss mat karna', W / 2, ty + 58, 'b', 48, '#ffffff', 255 * a6)

# ------------------------------------------------------------------ timeline
def timeline(ep):
    seq = []; t = 1.0  # 1 s establishing before first beat action? -> first beat starts at 0
    t = 0.0
    for kind, word in ep['beats']:
        fn, d = BEATS[kind]; seq.append(dict(kind=kind, word=word, fn=fn, t0=t, d=d)); t += d
    return seq, t

TRANS = .55
def render_scene(c, th, b, t_local, xoff, ep):
    """draws one beat (both lanes) shifted by xoff"""
    c.save(); c.translate(xoff, 0)
    fl = FLOORS.get(b['kind'], dict)()
    for li, role in ((0, 'bad'), (1, 'good')):
        lane = LANES[li]
        c.save(); c.clipRect(skia.Rect.MakeLTRB(-xoff, lane['C'], -xoff + W, lane['bottom']))
        draw_lane_floor(c, th, lane, **fl)
        for i, lx in enumerate((150, 930)):  # red warning lights
            light_glow(c, lx, lane['C'] + 160 + 40 * i, 46, .5 + .25 * math.sin(t_local * 3 + i), '#ff3030')
            c.drawCircle(lx, lane['C'] + 160 + 40 * i, 6, paint('#ff4040'))
        e2 = dict(ep); e2['_sign'] = b['word']
        b['fn'](c, t_local, lane, role, e2, b['d'], xoff)
        c.restore()
    c.restore()

def frame(c, ep, th, seq, total, t):
    draw_background(c, th, t)
    # active beat
    end_t = total
    if t >= end_t:
        render_scene(c, th, seq[-1], seq[-1]['d'], 0, ep)
    else:
        i = max(k for k, b in enumerate(seq) if b['t0'] <= t); b = seq[i]; tl = t - b['t0']
        if i + 1 < len(seq) and tl > b['d'] - TRANS:
            u = smooth((tl - (b['d'] - TRANS)) / TRANS); s = u * W
            render_scene(c, th, b, tl, -s, ep); render_scene(c, th, seq[i + 1], 0, W - s, ep)
        else: render_scene(c, th, b, tl, 0, ep)
    # lane separator shade (ceiling lip) + title zone
    for lane in LANES:
        c.drawRect(skia.Rect.MakeLTRB(0, lane['C'], W, lane['C'] + 30), paint(shader=skia.GradientShader.MakeLinear(
            [(0, lane['C']), (0, lane['C'] + 30)], [col('#000000', 150), col('#000000', 0)])))
    c.drawRect(skia.Rect.MakeLTRB(0, 0, W, LANES[0]['C']), paint(shader=skia.GradientShader.MakeLinear(
        [(0, 0), (0, LANES[0]['C'])], [col('#05060a', 255), col('#05060a', 200)])))
    title(c, ep, t)
    logo(c, 40, 36, 74, .9)
    ec = t - total
    if ec > 0: end_card(c, ep, smooth(ec / .5), ec)

# ------------------------------------------------------------------ audio
SR = 44100
SFX = dict(rocks=[('thud', 2.15), ('thud', 2.5), ('thud', 2.85), ('thud', 3.15), ('thud', 3.5)],
           gap=[('whoosh', 1.15), ('fall', 1.6), ('thud', 1.6)], gate=[('rumble', 1.0), ('clank', 2.0), ('clank', 1.35), ('clank', 4.3)],
           boulder=[('rumble', .8)], wall=[('whoosh', 1.5), ('whoosh', 1.95), ('whoosh', 4.0)],
           mistake=[('thud', 1.4), ('thud', 1.85)], credit=[('chime', 1.7), ('chime', 3.1)], door=[('chime', 1.6), ('slam', 2.45)],
           s_wall=[('thud', 1.5), ('whoosh', 3.2)], s_gap=[('whoosh', 3.5)], s_rocks=[('thud', 1.7), ('thud', 2.1), ('thud', 2.6), ('thud', 3.0)],
           s_doors=[('knock', 1.05), ('knock', 1.3), ('no', 1.7), ('knock', 2.95), ('knock', 3.2), ('no', 3.6), ('knock', 4.75), ('knock', 5.0), ('chime', 5.35)],
           s_stairs=[('chime', 4.85)], s_weight=[('clank', 2.55), ('chime', 5.4)], s_phone=[('ping', .3), ('ping', 1.0), ('whoosh', 2.3)],
           s_goal=[('chime', 1.7)])
def midi(n): return 440 * 2 ** ((n - 69) / 12)
def sfx(kind, rng):
    n = int(SR * 1.2); t = np.arange(n) / SR
    if kind == 'thud':
        f = 55 + 90 * np.exp(-t * 30); y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 11) * .9
        y += rng.standard_normal(n) * np.exp(-t * 40) * .25
    elif kind == 'whoosh':
        y = rng.standard_normal(n); from scipy.signal import lfilter; y = lfilter([.06], [1, -.94], y) * np.sin(np.pi * np.clip(t / .45, 0, 1)) * .9
    elif kind == 'fall':
        f = 700 * np.exp(-t * 2.5) + 120; y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.5) * .25
    elif kind in ('clank', 'slam'):
        y = sum(np.sin(2 * np.pi * fr * t) * np.exp(-t * d) for fr, d in [(310, 9), (523, 12), (977, 16), (1480, 22)]) * .3
        y += rng.standard_normal(n) * np.exp(-t * 35) * .5
        if kind == 'slam': y += np.sin(2 * np.pi * 60 * t) * np.exp(-t * 8) * .8
    elif kind == 'rumble':
        from scipy.signal import lfilter; y = lfilter([.02], [1, -.98], rng.standard_normal(n)) * np.clip(t / .3, 0, 1) * np.exp(-t * 1.2) * 2.5
    elif kind == 'chime':
        y = sum(np.sin(2 * np.pi * midi(m) * t) * np.exp(-t * 3) for m in (76, 79, 83, 88)) * .16
    elif kind == 'knock':
        f = 180 + 120 * np.exp(-t * 60); y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 28) * .8
    elif kind == 'no':
        y = (np.sin(2 * np.pi * 196 * t) + .5 * np.sin(2 * np.pi * 185 * t)) * np.exp(-t * 5) * .35 * (t < .45)
    elif kind == 'ping':
        y = np.sin(2 * np.pi * 1318 * t) * np.exp(-t * 9) * .25
    else: y = np.zeros(n)
    return y

def soundtrack(ep, seq, total, dur):
    from scipy.signal import lfilter
    rng = np.random.default_rng(ep['n'])
    t = np.arange(int(dur * SR)) / SR; out = np.zeros_like(t)
    key = [0, 2, -3, 5, -2][ep['n'] % 5]; bpm = 84 + (ep['n'] % 4) * 4; spb = 60 / bpm; bar = spb * 4
    prog = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]  # Am F C G (emotional)
    fin = seq[-1]['t0']
    nbar = int(dur / bar) + 1
    for i in range(nbar):
        s0 = i * bar; ch = [n + key for n in prog[i % 4]]
        if s0 >= total + .3: break
        seg = (t >= s0) & (t < s0 + bar + 1.0); tt = t[seg] - s0; idx = np.where(seg)[0]
        inten = clamp(s0 / max(1, fin)) * .8 + (.35 if s0 >= fin - .1 else 0)
        # pad (strings)
        env = np.clip(tt / .8, 0, 1) * np.clip((bar + 1.0 - tt) / 1.0, 0, 1); pad = np.zeros_like(tt)
        for n in ch + [ch[0] + 12]:
            for de in (-.07, .07): pad += 2 * ((midi(n + de) * tt) % 1) - 1
        out[idx] += lfilter([.03], [1, -.97], pad) * env * (.035 + .05 * inten)
        out[idx] += np.sin(2 * np.pi * midi(ch[0] - 12) * tt) * env * (.10 + .08 * inten)
        # piano arpeggio
        pat = [0, 1, 2, 3, 2, 1, 2, 3]
        for j in range(8):
            ps = j * spb / 2; m = (tt >= ps) & (tt < ps + 1.6); p = tt[m] - ps
            notes = ch + [ch[0] + 12]; f = midi(notes[pat[j]] + 12)
            out[idx[m]] += (np.sin(2 * np.pi * f * p) + .3 * np.sin(4 * np.pi * f * p) + .1 * np.sin(6 * np.pi * f * p)) * np.exp(-p * 3.5) * .07
        # drums build from beat 2
        if s0 > seq[1]['t0'] - .1 if len(seq) > 1 else False:
            for j in range(4):
                b0 = s0 + j * spb; m = (t >= b0) & (t < b0 + .5); p = t[m] - b0
                if j in (0, 2) or inten > .7:
                    f = 48 + 70 * np.exp(-p * 22); out[m] += np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-p * 7) * (.22 + .2 * inten)
            if inten > .5:
                for j in range(8):
                    b0 = s0 + j * spb / 2; m = (t >= b0) & (t < b0 + .08); p = t[m] - b0
                    out[m] += rng.standard_normal(m.sum()) * np.exp(-p * 60) * .05
    # end card: soft sustained chord
    m = t >= total; p = t[m] - total
    for n in (57, 60, 64, 69):
        out[m] += np.sin(2 * np.pi * midi(n + key) * p) * np.exp(-p * .5) * .05
    # reverb
    n = int(SR * 2.4); ir = np.random.default_rng(3).standard_normal(n) * np.exp(-np.linspace(0, 6.5, n)); ir /= np.abs(ir).sum() / 5
    N = 1 << (len(out) + n - 1).bit_length(); wet = np.fft.irfft(np.fft.rfft(out, N) * np.fft.rfft(ir, N), N)[:len(out)]
    out = out * .72 + wet * .28
    # sfx
    fx = np.zeros_like(out)
    for b in seq:
        for kind, tt in SFX.get(b['kind'], []):
            y = sfx(kind, rng); s = int((b['t0'] + tt) * SR)
            if s < len(fx): e = min(len(fx), s + len(y)); fx[s:e] += y[:e - s]
    for b in seq[1:]:
        y = sfx('whoosh', rng) * .5; s = int((b['t0'] - TRANS) * SR); e = min(len(fx), s + len(y)); fx[s:e] += y[:e - s]
    out = out / (np.abs(out).max() + 1e-9) * .55 + fx * .45
    out *= np.clip(t / .4, 0, 1) * np.clip((dur - t) / 1.2, 0, 1)
    out = np.tanh(out * 1.3) / np.tanh(1.3)
    return np.stack([out, out], 1)

# ------------------------------------------------------------------ main
END_DUR = 5.6
def load_ep(n):
    eps = json.load(open(os.path.join(HERE, 'episodes.json')))
    ep = next(e for e in eps if e['n'] == n)
    nx = next((e for e in eps if e['n'] == ep.get('next_n', n + 1)), None)
    if nx:
        nm = '%s vs %s' % (nx['bad'].title(), nx['good'].title())
        ep['_next'] = (nx['n'], nm, nm.upper() if len(nm) < 24 else nx['good'].upper(), nx.get('special'))
    seq, total = timeline(ep); ep['_lastt0'] = seq[-1]['t0']
    return ep

def main():
    n = int(sys.argv[1]); preview = '--preview' in sys.argv
    ep = load_ep(n); th = Theme(ep.get('palette', 'slate'))
    seq, total = timeline(ep); dur = total + END_DUR
    surf = skia.Surface(W, H); c = surf.getCanvas()
    outdir = os.path.join(ROOT, 'reels'); os.makedirs(outdir, exist_ok=True)
    slug = 'fd-%02d-%s' % (n, ep['slug'])
    if '--still' in sys.argv:
        ts = [float(x) for x in sys.argv[sys.argv.index('--still') + 1].split(',')]
        for tt in ts:
            frame(c, ep, th, seq, total, tt); img = surf.makeImageSnapshot()
            img.save(os.path.join(HERE, 'stills', '%s_%05.2f.png' % (slug, tt)), skia.kPNG) if os.makedirs(os.path.join(HERE, 'stills'), exist_ok=True) is None else None
        return
    import wave
    tmp = os.path.join('/tmp', 'fd_%02d' % n); os.makedirs(tmp, exist_ok=True)
    au = soundtrack(ep, seq, total, dur); a16 = (np.clip(au, -1, 1) * 32767).astype('<i2')
    with wave.open(os.path.join(tmp, 'a.wav'), 'wb') as wf:
        wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(SR); wf.writeframes(a16.tobytes())
    out = os.path.join(outdir, slug + ('_preview' if preview else '') + '.mp4')
    ow, oh = (540, 960) if preview else (W, H)
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
           '-i', os.path.join(tmp, 'a.wav'), '-vf', 'scale=%d:%d' % (ow, oh), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20',
           '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', out]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    nf = int(dur * FPS)
    for i in range(nf):
        frame(c, ep, th, seq, total, i / FPS)
        pr.stdin.write(surf.makeImageSnapshot().tobytes())
    pr.stdin.close(); pr.wait()
    # cover: first beat action + title
    frame(c, ep, th, seq, total, ep.get('cover_t', 3.2))
    surf.makeImageSnapshot().save(os.path.join(outdir, slug + '_cover.png'), skia.kPNG)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', os.path.join(outdir, slug + '_cover.png'), '-q:v', '3',
                    os.path.join(outdir, slug + '_cover.jpg')]); os.remove(os.path.join(outdir, slug + '_cover.png'))
    print(out, '%.1fs' % dur)

if __name__ == '__main__':
    main()
