# episodes 19-30, texts and render loop (loaded by fd4.py)
# 19 --- KUAAN: stopped three feet before the water
def kuaan(c, t):
    sky(c, '#3a6ea8', '#f0c48a'); d1 = kfl(t, [(0, 30), (4.7, 400)]); d = d1 if t < 8.2 else kfl(t, [(8.2, 400), (9.8, 462)])
    cy = kf(t, [(0, 0), (4.7, 330), (6.0, 330), (7.2, 330), (8.2, 330), (9.5, 330), (10.1, 30)]); view(c, 0, kf(t, [(0, 1.6), (5.8, 1.6), (7.0, 1.3), (9.9, 1.3), (11, 1.2)]), 1150, cy)
    slab(c, -900, 900, 0, 1700, '#c98a4b', '#7a5434'); rect(c, -900, 170, 900, 330, paint('#5f4230', 130)); rect(c, -900, 330, 900, 470, paint('#48342a', 150))
    r = np.random.default_rng(4)
    for i in range(40): x = float(r.uniform(-520, 520)); y = float(r.uniform(40, 440)); (c.drawCircle(x, y, float(r.uniform(5, 14)), paint('#a08468', 120)) if abs(x) > 90 else None)
    rv = smooth((t - 6.1) / .7); rect(c, -900, 470, 900, 1500, paint(mix('#48342a', '#2f8fd8', rv))); light_glow(c, 0, 500, 300, .5 * rv, '#8fd6ff')
    rect(c, -84, 0, 84, d, '#1d1512'); b = abs(math.sin(t * 7)); dig = P(t=.5 + .25 * b, ht=.2, lt=.35, lk=.6, rt=-.2, rk=.35, ls=1.5 - .5 * b, le=.4, rs=1.6 - .5 * b, re=.4)
    def shovel(J, x): hx, hy = J['rhd'][0] + x, J['rhd'][1]; c.drawLine(hx - 18, hy - 34, hx + 16, hy + 34, paint('#c98a4b', stroke=6)); rrect(c, hx + 6, hy + 26, hx + 32, hy + 56, 5, paint('#c7cedb'))
    if t < 7.4:
        if t < 4.7: J = man(c, dig, -52, d, 1); c.save(); c.translate(0, d); shovel(J, -58); c.restore()
        elif t < 6.0: man(c, sad(), -20, 400, 1); bub(c, 60, 130, '"Yahan paani nahi hai."', vis(t, 4.8, 6.3), 40, -50)
        else: c.saveLayerAlpha(None, int(255 * clamp((7.35 - t) / .4))); man(c, climb(t * 12), -34, 400 - 260 * clamp((t - 6.0) / 1.4), 1); c.restore()
    if t > 7.4:
        gy = kfl(t, [(7.4, 0), (8.2, 400)]) if t < 8.2 else d
        if t < 9.8: J = girl(c, dig if t > 8.2 else P(t=.1, ls=2.4, rs=2.6), -50, gy, 1); c.save(); c.translate(0, gy); shovel(J, -56); c.restore()
        else:
            u = ease((t - 9.8) / .7); rect(c, -84, lerp(462, -4, u), 84, 480, '#4fb4f0'); rr = np.random.default_rng(12)
            for k in range(70): f = (t * .9 + float(rr.uniform(0, 1))) % 1; a = float(rr.uniform(-1, 1)); c.drawCircle(a * 40 + a * 190 * f, -10 - (760 * f - 800 * f * f) * (1 - .35 * abs(a)) * u, float(rr.uniform(5, 11)), paint('#a9e0ff', 230 * (1 - f)))
            girl(c, cheer(abs(math.sin(t * 7))), 215, 0, -1)
    if rv and t < 9.8: c.drawLine(106, 402, 106, 470, paint(RED, 255 * rv, stroke=5)); w(c, 'BAS 3 FOOT', 200, 448, 30, WHITE, 255 * rv)
    c.restore()
# 20 --- JHUKNA: every door a little lower, self respect
JH = [(260, 232, 'CHHOTI BAAT HAI'), (520, 190, 'BURA MAT MAANO'), (780, 150, 'ADJUST KAR LO'), (1090, 96, 'AUR JHUKO')]
def jhukna(c, t):
    q = smooth((t - 8.7) / 1.0); sky(c, mix('#171327', '#2b6cb0', q), mix('#3a2f4a', '#f7b26a', q)); x = kfl(t, [(0, 60), (1.2, 250), (2.8, 520), (4.6, 780), (6.0, 1000), (8.7, 1000), (12.5, 1420)])
    view(c, x + 60, kf(t, [(0, 1.55), (6, 1.8), (9.5, 1.45)]), 1200); light_glow(c, 1560, -160, 480, .8 * q); slab(c, -900, 2800, 0, 1300, '#6b5d80', '#2b2440')
    b = kf(t, [(0, 0), (.8, .05), (1.2, .22), (2.8, .55), (4.6, .92), (6.0, 1.0), (7.4, 1.0), (8.0, 0)]); p = walk(phase_of(x) * 1.5, .7) if t < 6 or t > 8.7 else stand()
    p.update(t=.08 + 1.2 * b, ht=.1 - .1 * b); p['lt'] += .75 * b; p['rt'] += .75 * b; p['lk'] += 1.2 * b; p['rk'] += 1.2 * b
    if 8.0 < t < 8.75: p = P(t=.12, rs=1.6, re=0, ls=1.55, le=0, lt=.3, rt=-.35)
    for i, (dx, h, s_) in enumerate(JH):
        c.save()
        if i == 3 and t > 8.4: c.translate(dx + 50, 0); c.rotate(88 * ease((t - 8.4) / .5)); c.translate(-dx - 50, 0)
        rect(c, dx - 50, -330 if i < 3 else -330, dx - 32, 0, '#4d4263') if i < 3 else None; rect(c, dx + 32, -330, dx + 50, 0, '#4d4263'); rect(c, dx - 50, -330, dx + 50, -h, '#8d3a3f'); rect(c, dx - 50, -h - 8, dx + 50, -h, '#e0595f'); c.restore()
        if not (i == 3 and t > 8.4): tag(c, s_, dx, -352, 21, '#2a1a30', '#ffd9d9')
    man(c, p, x, 0, 1, glow=q > .4); c.restore()
# 21 --- CYCLE: who held whom
def wheel_(c, x, y, r, ph, cl='#20232c'):
    c.drawCircle(x, y, r, paint(cl, stroke=6)); [c.drawLine(x, y, x + r * math.cos(ph + k * PI / 4), y + r * math.sin(ph + k * PI / 4), paint('#9aa0ab', 150, stroke=1.5)) for k in range(8)]
def cycle(c, t):
    B = t < 6.3; sky(c, *(('#4f9bd0', '#ffe0a0') if B else ('#5a3b63', '#f6a35f'))); X = kfl(t, [(0, 0), (4.4, 900), (6.3, 1450)]) if B else kf(t, [(6.3, 0), (13.5, 520)], lambda u: clamp(u)); view(c, X + 20 if B else X + 40, 1.6, 1200)
    for i in range(-3, 16): x = i * 230; c.drawLine(x, 0, x, -120, paint('#7a5a3a', stroke=14)); c.drawCircle(x, -190, 74, paint('#5fae6a' if B else '#8a6a3a', 150))
    slab(c, -1200, 4000, 0, 1300, '#c9a26a' if B else '#8a6a7a', '#7a5a3a' if B else '#3d2f45')
    if B:
        wb = 3 * math.sin(t * 9) * (1 - smooth((t - 3.6) / .8)); ph = X / 26; c.save(); c.translate(X + 60, 0); c.rotate(wb)
        wheel_(c, -34, -27, 27, ph); wheel_(c, 40, -27, 27, ph); [c.drawLine(*a, *b, paint('#e0262f', stroke=6)) for a, b in (((-34, -27), (-10, -66)), ((-10, -66), (28, -70)), ((28, -70), (40, -27)), ((-10, -66), (4, -27)), ((4, -27), (28, -70)), ((28, -70), (26, -84)))]
        s = math.sin(ph); man(c, P(t=.35, ht=-.25, lt=1.25 + .3 * s, lk=1.3 + .3 * s, rt=1.25 - .3 * s, rk=1.3 - .3 * s, ls=1.25, le=.1, rs=1.3, re=.1), -8, -34, 1, '#ffc23d', s=.62); c.restore()
        xp = X - 42 if t < 4.0 else kfl(t, [(4.0, X if t < 4 else 776), (5.0, 900), (6.3, 930)]); pr = run(phase_of(xp)); pr.update(rs=1.25, re=.1, ls=1.1, le=.3)
        man(c, pr if t < 4.0 else mover(t, [(4.0, 776), (5.0, 900), (6.3, 930)])[1] if t < 4.9 else cheer(0), xp, 0, 1)
        bub(c, X + 60, -245, '"Papa, chhodna mat!"', vis(t, 1.0, 3.7), 42, 0)
    else:
        ph = X / 34; c.drawLine(X + 30, -120, X + 34, -52, paint('#20232c', stroke=8)); rrect(c, X + 32, -58, X + 88, -48, 4, paint('#3a4a7a')); c.drawLine(X + 88, -50, X + 106, -10, paint('#20232c', stroke=6))
        man(c, P(t=-.02, ht=-.1 + .15 * math.sin(t), lt=1.45, lk=1.35, rt=1.5, rk=1.4, ls=.6, le=.9, rs=.7, re=.8), X + 50, -8, 1, MAN, '#f2f2f2'); wheel_(c, X + 48, -34, 34, ph); wheel_(c, X + 102, -13, 13, ph)
        pw = walk(phase_of(X) * 1.5, .7); pw.update(rs=1.2, re=.2, ls=1.15, le=.25, t=.16); man(c, pw, X - 52, 0, 1, '#ffc23d'); bub(c, X + 10, -280, '"Papa, main hoon na."', vis(t, 9.4, 11.8), 42, -40)
    c.restore(); f = max(0, 1 - abs(t - 6.3) / .25)
    if f: rect(c, 0, 0, W, H, paint('#fff3d6', 255 * f))
# 22 --- PARDA: spotlight finds the partner behind the curtain
def parda(c, t):
    sky(c, '#07060f', '#1c1230'); lx = kf(t, [(0, -140), (4.6, -140), (6.0, 190), (8.2, 190), (9.4, 140)]); view(c, kf(t, [(0, -110), (4.6, -110), (6.2, 150), (8.4, 130), (9.5, 40)]), kf(t, [(0, 1.5), (6, 1.7), (9.5, 1.65)]), 1200); slab(c, -900, 900, 0, 1300, '#5a3b34', '#1d1220')
    poly(c, [(lx - 20, -760), (lx + 20, -760), (lx + 125, 8), (lx - 125, 8)], paint('#fff0b8', 60)); c.drawOval(skia.Rect.MakeLTRB(lx - 125, -14, lx + 125, 16), paint('#fff0b8', 120)); lit = lambda x: clamp(1.25 - abs(x - lx) / 200, .12, 1)
    xm = kf(t, [(0, -140), (7.6, -140), (9.0, 65)]); L = lit(200); lw = lady(c, P(t=.18, ht=.25, ls=.9, le=1.2, rs=1.0, re=1.1) if t < 9.2 else P(t=-.02, ht=-.15, ls=2.0, le=.6, rs=2.1, re=.6), 200, 0, -1, SAREE)
    if t < 9.1: 
        for k, (s_, cl) in enumerate((('GHAR', '#5a6fae'), ('BACHCHE', '#c9688a'), ('TUMHARI CHINTA', '#4f8f6a'))): tag(c, s_, 200, -208 - k * 38, 24, cl, WHITE, 255 * L)
    rect(c, -420, -600, 500, 6, paint('#07060f', 0)); 
    if L < 1: rect(c, 135, -330, 330, 0, paint('#120b20', 235 * (1 - L)))
    cx = kf(t, [(0, 0), (5.0, 0), (6.0, 280)]); [poly(c, [(80 + cx + i * 42, -600), (122 + cx + i * 42, -600), (118 + cx + i * 42, 2), (84 + cx + i * 42, 2)], paint('#8c1d2f' if i % 2 else '#a82a3f')) for i in range(9)]
    _, pm, fc = mover(t, [(0, -140), (7.6, -140), (9.0, 65)]); pm = cheer(.3 * abs(math.sin(t * 6))) if t < 4.8 else pm if t < 9.0 else P(t=.12, rs=1.5, re=.1, ls=1.4, le=.2); J = man(c, pm, xm, 0, 1)
    tr_ = smooth((t - 9.1) / .5); hx, hy = xm + J['rhd'][0], J['rhd'][1]; trophy(c, lerp(hx, 200, tr_), lerp(hy, -238, tr_), .75, .7)
    for i in range(12): crowd(c, clap(t + i * .13) if t < 5 or t > 9.8 else stand(), -330 + i * 66, 140, 1, 1, '#1c1730')
    for i in range(30):
        if t < 4.8 or t > 9.8: f = (t * .5 + i * .37) % 1; c.drawRect(skia.Rect.MakeXYWH(lx - 160 + (i * 53) % 320, -560 + 560 * f, 9, 14), paint([GOLD, '#e0595f', '#7cc4ff'][i % 3], 220))
    c.restore()
# 23 --- KARVAAN: one walks alone, then the whole road walks
def karvaan(c, t):
    q = smooth((t - 6.0) / 3); sky(c, mix('#14182c', '#2d6db3', q), mix('#38405e', '#f7a862', q)); X = t * 120; z = kf(t, [(0, 1.75), (5.4, 1.6), (9.2, .74)]); view(c, X - kf(t, [(0, 0), (5.4, 20), (9.2, 330)]), z, 1230)
    light_glow(c, X + 420, -330, 520, .75 * q); c.drawCircle(X + 420, -330, 70, paint('#ffe6a8', 255 * q)); slab(c, -3000, 5000, 0, 1900, '#6d6a80', '#2a2b40'); J = []
    for i in range(-4, 12): x = i * 260; rect(c, x, -46, x + 10, 0, '#4a4a60')
    r = np.random.default_rng(2)
    for i in range(int(40 * (1 - q))): x = X + 700 - (float(r.uniform(0, 1400)) + t * 700) % 1400; y = float(r.uniform(-420, -10)); c.drawLine(x, y, x + 60, y, paint('#aeb8d6', 70, stroke=3))
    for row in range(3):
        for i in range(12):
            a = 5.0 + i * .33 + row * .4; u = smooth((t - a) / .7)
            if u > 0: cl = ['#c9d3e6', PINK, '#ffc23d', '#8fd0a0'][(i + row) % 4]; x = X - 85 - i * 72 - row * 30; crowd(c, walk(phase_of(x) * 1.5 + i, .8), x, -26 + row * 34, 1, u, cl)
    if t > 3.4: x = kf(t, [(3.4, X - 400), (4.8, X - 85)]); girl(c, walk(phase_of(x) * 1.5, .9), x, 0, 1)
    pw = walk(phase_of(X) * 1.5, .8); pw.update(t=.24 - .2 * q, rs=1.9, re=.7); J = man(c, pw, X, 0, 1, glow=True); hx, hy = X + J['rhd'][0], J['rhd'][1]; c.drawLine(hx, hy + 40, hx, hy - 150, paint('#dfe5f0', stroke=6)); s = 7 * math.sin(t * 8); poly(c, [(hx, hy - 150), (hx - 96, hy - 132 + s), (hx, hy - 88)], paint(GOLD))
    if t < 3.6:
        for k in (0, 1): x = 150 + 110 * k; crowd(c, point(t + k), x, 0, -1 if X < x else 1)
        bub(c, 240, -262, '"Akela kya kar lega?"', vis(t, .9, 3.3), 42, -20)
    c.restore()
# 24 --- PANKH: chalk wings, National Girl Child Day
def wing(c, sx, u, flap, cl, a=255):
    n = 6
    for k in range(n):
        v = clamp(u * n - k)
        if v <= 0: continue
        an = -.95 + k * .32 + flap; L = (190 - k * 17) * v; p = skia.Path(); p.moveTo(0, k * 5); p.quadTo(sx * L * .55 * math.cos(an) , L * .8 * math.sin(an) - 26, sx * L * math.cos(an), L * math.sin(an) + k * 6); c.drawPath(p, paint(cl, a, stroke=13 if a == 255 and cl != WHITE else 7))
def pankh(c, t):
    q = smooth((t - 6.6) / 1.4); fly = kf(t, [(6.8, 0), (10.2, 330)]); sky(c, '#2d72bd', '#ffd9a0'); view(c, 0, kf(t, [(0, 1.7), (6.6, 1.6), (10, 1.3)]), 1200, -fly * .62)
    for k, (x, y) in enumerate(((-300, -520), (260, -620), (60, -800), (-160, -900))): [c.drawCircle(x + d, y + e, rr, paint('#ffffff', 200)) for d, e, rr in ((0, 0, 40), (45, 8, 32), (-45, 8, 30))]
    slab(c, -900, 900, 0, 1300, '#b98a6a', '#5c4034'); wl = 720 * q; c.save(); c.translate(0, wl); rect(c, -900, -760, 900, 0, '#6b5a68'); r = np.random.default_rng(5)
    for j in range(16): [c.drawLine(-900 + i * 90 + (j % 2) * 45, -760 + j * 48, -900 + i * 90 + (j % 2) * 45, -712 + j * 48, paint('#5b4b58', stroke=4)) for i in range(21)]; c.drawLine(-900, -760 + j * 48, 900, -760 + j * 48, paint('#5b4b58', stroke=4))
    for i, (s_, x, y) in enumerate((('GHAR BAITHO', -170, -330), ('LADKI HO', 175, -345), ('SAPNE CHHOTE RAKHO', 0, -400))): tag(c, s_, x, y, 24, '#3a2f3a', '#e9dbe6', 255 * vis(t, .15 + i * .5, 5.4 if i < 2 else 1.95))
    c.restore()
    if t > 6.6: slab(c, -900, 900, 0, 1300, '#b98a6a', '#5c4034')
    u = clamp((t - 1.9) / 3.0); on = smooth((t - 6.0) / .5); fl = .28 * math.sin(t * 9) * smooth((t - 6.8) / .5); c.save(); c.translate(0, -104 - fly)
    if on: light_glow(c, 0, -20, 280, .7 * on)
    for sx, uu in ((-1, clamp(u * 2)), (1, clamp(u * 2 - 1))): wing(c, sx, uu, fl, mix(WHITE, GOLD, on), 230 if on < 1 else 255)
    c.restore(); s = math.sin(t * 11)
    if t < 5.0: x = kf(t, [(0, 0), (1.4, 0), (1.9, -96), (3.3, -96), (3.6, 96), (4.9, 96)]); p = P(t=0, ht=.45) if t < 1.4 else P(t=.05, ht=-.3, rs=2.2 + .4 * s, re=.2)
    else: x = kf(t, [(5.0, 96), (5.6, 0)]); p = walk(phase_of(x)) if t < 5.6 else P(t=0, ht=-.25, ls=-1.0, le=0, rs=1.0, re=0) if t > 6 else stand()
    girl(c, p, x, -fly, -1 if 3.3 > t > 1.4 and False else 1, glow=on > .5); c.restore()
# 25 --- MASK: the smile he wears outside
def smile(c, x, y, a=0., k=1.):
    c.save(); c.translate(x, y); c.rotate(a); c.scale(k, k); c.drawCircle(0, 0, 27, paint('#ffd23d')); c.drawCircle(-9, -6, 4, paint('#20232c')); c.drawCircle(10, -6, 4, paint('#20232c')); c.drawArc(skia.Rect.MakeLTRB(-15, -10, 15, 15), 15, 150, False, paint('#20232c', stroke=4)); c.restore()
def mask(c, t):
    A = t < 4.3; q = smooth((t - 8.8) / 1.2); sky(c, *(('#3b2f6b', '#e08a5a') if A else (mix('#0a0f20', '#33241c', q), mix('#1a2340', '#a8683c', q)))); view(c, 0, 1.65, 1200); slab(c, -900, 900, 0, 1300, '#7a6a8a' if A else mix('#3a4664', '#8a644a', q), '#2b2440')
    if A:
        for i in range(12): c.drawCircle(-330 + i * 60, -400 + 14 * math.sin(i), 8, paint([GOLD, PINK, '#7cc4ff'][i % 3], 200 + 50 * math.sin(t * 6 + i)))
        for k, x in enumerate((-190, 110, 200)): crowd(c, cheer(abs(math.sin(t * 6 + k))) if k else point(t), x, 0, 1 if x < 0 else -1, 1, ['#c9d3e6', PINK, '#8fd0a0'][k])
        J = man(c, P(t=-.05, rs=2.3 + .2 * math.sin(t * 9), re=.4, ls=.5, le=.5), -40, 0, 1); smile(c, -40 + J['head'][0], J['head'][1]); bub(c, -40, -262, '"Main ekdum mast hoon!"', vis(t, .9, 3.9), 42, 0)
    else:
        rrect(c, -230, -360, -110, -200, 6, paint('#26365c')); c.drawCircle(-150, -310, 17, paint('#e9f0ff')); f = clamp((t - 4.9) / .6); open_ = smooth((t - 8.3) / .5); draw_door(c, 285, 14, open_, open_, 110, 250); p = blend(stand(), P(t=.5, ht=.6, lt=1.45, lk=2.5, rt=1.35, rk=2.4, ls=1.0, le=1.1, rs=1.15, re=1.0), smooth((t - 5.0) / .7))
        if t > 9.8: p = blend(p, P(t=.25, ht=.05, lt=1.45, lk=2.5, rt=1.35, rk=2.4, ls=1.0, le=1.1, rs=1.15, re=1.0), smooth((t - 9.8) / .6))
        J = man(c, p, -50, 0, 1); smile(c, lerp(-50 + J['head'][0], 24, f), lerp(J['head'][1], -26, f * f), 160 * f)
        if t > 8.4: x = kf(t, [(8.4, 285), (9.5, 60)]); pp = mover(t, [(8.4, 285), (9.5, 60)])[1]; pf = pp if t < 9.5 else blend(stand(), P(t=.2, ht=.05, lt=1.4, lk=2.4, rt=1.3, rk=2.3, rs=1.5, re=.2, ls=.8, le=.9), smooth((t - 9.5) / .5)); man(c, pf, x, 0, -1, '#5fae6a')
        bub(c, 40, -285, '"Sach bata. Theek hai na?"', vis(t, 9.9, 12.0), 40, 10)
        if 6.4 < t < 8.3: light_glow(c, -110, -14, 80, .5 + .4 * math.sin(t * 20), '#7cc4ff'); phone(c, -110, -14, 1.57)
    c.restore()
# 26 --- TIRANGA: caught before it touches the ground
def tiranga(c, t):
    q = smooth((t - 8.2) / 1.0); sky(c, '#3f86c8', '#ffe3b8'); fx = kf(t, [(0, -300), (5.6, 560)], lambda u: clamp(u)); fy = kf(t, [(0, -470), (1.6, -400), (2.6, -440), (5.6, -178)]); gx = kf(t, [(1.4, -420), (5.2, 520), (5.6, 556), (8.2, 556)], lambda u: clamp(u)); hop = jump_y(t, 5.1, 6.05, 95)
    view(c, kf(t, [(0, -140), (5.6, 470), (8, 556)]), kf(t, [(0, 1.3), (5.6, 1.5), (9.4, 1.55)]), 1210); 
    for i in range(12): x = -900 + i * 210; h = 190 + 70 * (i * 5 % 3); rect(c, x, -h, x + 180, 0, paint(mix('#c78f7a', '#8fa6c7', (i % 4) / 3), 150))
    slab(c, -1500, 2500, 0, 1300, '#8f8a86', '#45413f')
    for k, (x0, v, cl) in enumerate(((60, 40, '#5a6a8a'), (250, -34, '#7a5a6a'), (400, 6, '#5a7a6a'), (740, -6, '#6a6a7a'), (840, 16, '#7a6a5a'))):
        stop = t > 6.2; x = x0 + v * min(t, 6.2); p = P(t=.15, ht=.6, rs=1.2, re=1.3, ls=.3) if not stop else blend(P(t=.15, ht=.6, rs=1.2, re=1.3, ls=.3), P(t=0, ht=-.12, ls=.05, le=.05, rs=-.05, re=.05), smooth((t - 6.2 - k * .2) / .4))
        if not stop: wv = walk(phase_of(x) * 3, .6); wv.update(ht=.6, rs=1.2, re=1.3); p = wv
        crowd(c, p, x, 0, (1 if v > 0 else -1) if not stop else (1 if x < 556 else -1), 1, cl)
        if not stop: phone(c, x + (30 if v > 0 else -30), -122, 0, .3)
    caught = t > 5.55; J = girl(c, run(phase_of(gx)) if t < 5.1 else P(t=.05, ht=-.4, rs=2.75, re=.05, ls=.6, lt=.4, rt=-.3, rk=.6) if t < 6.05 else P(t=-.03, ht=-.2, rs=2.6, re=.1, ls=.1, le=.1), gx, -hop, 1, .8, glow=caught)
    if caught: hx, hy = gx + J['rhd'][0] * .8, -hop + J['rhd'][1] * .8; c.drawLine(hx, hy + 14, hx, hy - 112, paint('#d8b98a', stroke=5)); light_glow(c, hx + 40, hy - 75, 190, .45); flag(c, hx + 2, hy - 112, 104, t)
    else: c.save(); c.translate(fx, fy); c.rotate(14 * math.sin(t * 4)); c.drawLine(-2, -6, -2, 106, paint('#d8b98a', stroke=5)); flag(c, 0, -6, 100, t * 2); c.restore()
    c.restore()
# 27 --- GIRNA: the child who fell a hundred times
def girna(c, t):
    A = t < 5.0; q = smooth((t - 9.2) / 1); sky(c, *(('#e79a6a', '#ffe0b0') if A else (mix('#121a30', '#2f6fb0', q), mix('#33405f', '#f5b070', q)))); 
    if A:
        T0 = [.7, 1.5, 2.2, 2.8, 3.3, 3.7]; n = sum(t > a for a in T0); x = -125 + 42 * t; view(c, 40, 2.0, 1190); slab(c, -900, 900, 0, 1300, '#d8a57a', '#8a5a44'); rot = 0
        for a in T0:
            if a < t < a + .42: rot = 1.35 * math.sin(PI * (t - a) / .42)
        man(c, P(t=.12, lt=.35 * math.sin(t * 11), rt=-.35 * math.sin(t * 11), ls=1.5, le=.1, rs=1.7, re=.1), x, 0, 1, '#ffc23d', s=.55, rot=rot); lady(c, P(t=.45, ht=0, lt=.9, lk=1.7, rt=1.1, rk=1.9, ls=1.3, le=.1, rs=1.4, re=.1), 200, 0, -1); c.restore(); tag(c, 'GIRA: %d BAAR' % [0, 1, 7, 19, 38, 64, 100][n], 540, 640, 44, '#7a3a2a', WHITE); return
    view(c, 20, kf(t, [(5, 1.55), (8, 1.75), (13, 1.5)]), 1200); slab(c, -900, 900, 0, 1300, '#5f6f94', '#222c48'); light_glow(c, 330, -200, 420, .7 * q); x = kfl(t, [(5.0, -260), (6.0, -20), (9.6, -20), (12.8, 190)]); draw_rock(c, 18, -12, 22, 0, 4)
    d = smooth((t - 6.0) / .35) * (1 - smooth((t - 8.9) / .6)); p = run(phase_of(x)) if t < 6 else blend(stand(), P(t=.7, ht=.6, lt=1.45, lk=2.5, rt=1.35, rk=2.4, ls=1.0, le=1.1, rs=1.15 if t < 8.5 else 1.5, re=1.0 if t < 8.5 else .1), d) if t < 9.6 else walk(phase_of(x) * 1.4, .8); man(c, p, x, 0, 1)
    v = smooth((t - 7.2) / .6)
    if v: xk = 108 if t < 9.6 else lerp(108, x + 66, smooth((t - 9.6) / .8)); light_glow(c, xk, -60, 130, .5 * v); man(c, P(t=.12, rs=1.35, re=.1, ls=.3) if t < 9.6 else walk(phase_of(xk) * 2, .9), xk, 0, -1 if t < 9.6 else 1, '#ffc23d', s=.55)
    if 6 < t < 9: tag(c, 'GIRA: 1 BAAR', -20, 52, 28, '#1a2340', '#ffb0b0')
    c.restore()
# 28 --- KAL: the snowball of tomorrow
def kal(c, t):
    q = smooth((t - 8.6) / .6); sky(c, mix('#16243f', '#2d74b8', q), mix('#5a7aa6', '#ffcf94', q)); X = kfl(t, [(0, 0), (3.6, 260), (5.6, 760), (7.7, 1480), (13, 1480)]); R = kf(t, [(0, 16), (3.6, 62), (7.7, 178)], lambda u: clamp(u)); gap = kf(t, [(0, 95), (3.6, 150), (7.0, 240), (7.9, 250)]); view(c, X - 70, kf(t, [(0, 1.75), (3.6, 1.6), (7, 1.2), (9.5, 1.5)]), 1215)
    for i in range(-3, 14): x = i * 190; poly(c, [(x, 0), (x + 45, -170), (x + 90, 0)], paint('#dfeaf7', 110))
    slab(c, -1200, 4000, 0, 1300, '#f0f6ff', '#8fa8c9'); bx = X - gap; hit = t > 8.55
    if not hit:
        c.save(); c.translate(bx, -R + 3); c.rotate((bx / R) * 57.3); c.drawCircle(0, 0, R, paint('#ffffff')); c.drawCircle(-R * .2, R * .15, R * .72, paint('#d5e3f5', 150)); [tag(c, s_, 0, y * R, R * .2, '#31507f', WHITE) for s_, y in (() if R < 34 else (('KAL', -.45), ('KAL', .12), ('KAL', .68)))]; c.restore()
    else:
        e = t - 8.55
        for i in range(26): a = i * 2.4; dd = (120 + 26 * i) * e * 1.6; y = -178 - math.sin(a) * dd * .8 + 520 * e * e; (c.drawCircle(bx - abs(math.cos(a)) * dd, min(y, -8), 26 - i * .6, paint('#ffffff', 255 * clamp(1.6 - e))) if e < 1.6 else None)
    p = walk(phase_of(X) * 1.6, .8) if t < 3.6 else run(phase_of(X)) if t < 7.7 else P(t=.15, ht=0, rs=.6, re=1.9, ls=1.0, le=1.2) if t < 8.4 else P(t=.35, rs=1.6, re=0, ls=.3, le=1.2, lt=.5, rt=-.5) if t < 9.2 else cheer(abs(math.sin(t * 7))); man(c, p, X, 0, 1 if t < 7.7 or t > 9.2 else -1, glow=q > .4)
    for a, s_ in ((.6, '"Kal se gym."'), (1.8, '"Kal call karunga."'), (3.0, '"Kal pakka."')): bub(c, X + 20, -258, s_, vis(t, a, a + 1.1, .1), 42, -10)
    c.restore()
# 29 --- KURSI: who holds the chair
def kursi(c, t):
    sky(c, '#1c1a30', '#5a4460'); view(c, 0, kf(t, [(0, 1.45), (5.6, 1.5), (12, 1.6)]), 1210); slab(c, -900, 900, 0, 1300, '#8a7086', '#352a42'); L = [(-150, 4.3), (-52, 3.4), (52, 5.1), (150, 2.6)]; Fd = 5.6; e = t - Fd
    tilt = kf(t, [(2.6, 0), (3.4, 2), (4.3, -3), (5.1, 5), (5.6, 16)]) if t < Fd else 16 + 30 * ease(e / .35); py = -178 if t < Fd else -178 + 178 * min(1, (e / .35) ** 2)
    back = smooth((t - 7.6) / 1.0)
    for i, (x, a) in enumerate(L):
        xx = x if t < a else kf(t, [(a, x), (a + 1.0, x + (260 if x > 0 else -260))]) if t < 7.6 else kf(t, [(7.6, x + (260 if x > 0 else -260)), (8.6 + .1 * i, [-190, -110, 110, 190][i])]); f = 1 if x < 0 else -1; hold_ = P(t=.05, ht=.2, lt=.15, lk=.35, rt=-.15, rk=.35, ls=2.75, le=.35, rs=2.9, re=.25)
        p = hold_ if t < a else walk(phase_of(xx), .9) if (t < a + 1 or 7.6 < t < 8.7 + .1 * i) else stand(); fc = f if t < a or t > 7.6 else -f
        if t > 9.2: p = P(t=.2, rs=1.4, re=.1) if i == 1 else clap(t + i) if t > 10.3 else stand()
        (girl if i == 1 else man)(c, p, xx, 0, fc, **({} if i == 1 else dict(body=['#c9d3e6', 0, '#8fd0a0', '#ffc23d'][i])))
    c.save(); c.translate(0, min(py, -8)); c.rotate(tilt if t < Fd + .35 else 3)
    if t < 7.4: rrect(c, -190, -10, 190, 8, 5, paint('#c98a4b')); rrect(c, -44, -66, 30, -8, 6, paint('#7a1f2b')); rrect(c, -56, -170, -34, -8, 8, paint('#a82a3f')); [c.drawCircle(-45, -170, 13, paint(GOLD))]
    if t < Fd: 
        c.save(); man(c, P(t=0, ht=-.1, lt=1.5, lk=1.4, rt=1.45, rk=1.5, rs=1.5 + .25 * math.sin(t * 12), re=.1, ls=.5, le=.9), -10, -10, 1, '#e0262f'); c.restore()
    c.restore()
    if t >= Fd: u = smooth((t - 9.4) / .7); man(c, blend(P(t=.7, ht=.4, lt=1.45, lk=2.5, rt=1.35, rk=2.4, ls=1.2, le=.8, rs=1.0, re=.8), P(t=.05, rs=-.9, re=0, ls=.2), u), 10, -120 * max(0, 1 - e / .35), 1, mix('#e0262f', '#f6f4ee', u))
    bub(c, 110, -440, '"Main hoon toh company hai!"', vis(t, .7, 2.6), 38, -60); c.restore()
# 30 --- DIYA: one lamp lights a thousand
def lamp(c, x, y, k, t, on=1.):
    c.save(); c.translate(x, y); c.scale(k, k); 
    if on: light_glow(c, 0, -14, 120, .6 * on, '#ffb14a')
    p = skia.Path(); p.moveTo(-24, -6); p.lineTo(24, -6); p.quadTo(16, 14, 0, 14); p.quadTo(-16, 14, -24, -6); c.drawPath(p, paint('#b0582a'))
    if on: c.drawOval(skia.Rect.MakeLTRB(-7, -34 - 3 * math.sin(t * 13 + x), 7, -6), paint('#ffc23d', 255 * on)); c.drawOval(skia.Rect.MakeLTRB(-3, -22, 3, -7), paint('#fff6d8', 255 * on))
    c.restore()
def diya(c, t):
    sky(c, '#04060e', '#0d1226'); z = kf(t, [(0, 1.8), (5.8, 1.7), (9.4, .72)]); view(c, 0, z, 1200, kf(t, [(5.8, 0), (9.4, -20)])); stars(c, 3, 120, -200, smooth((t - 6) / 2)); slab(c, -1800, 1800, 0, 2000, mix('#1a2138', '#5a3a2c', smooth((t - 6) / 3)), '#0b0f1e')
    R_ = []
    for row in range(5):
        for i in range(-9, 10):
            if row == 0 and abs(i) < 2: continue
            x = i * 105 + (row % 2) * 50; y = [0, 70, 150, 240, 340][row]; a = 5.4 + (abs(x) + y * 1.6) / 330; R_.append((x, y, smooth((t - a) / .4), i, row))
    for x, y, on, i, row in R_:
        cl = mix('#141a2c', ['#ffc23d', '#8fd0a0', PINK, MAN, '#e6e9f2'][(i * 3 + row) % 5], .25 + .75 * on if on else .0)
        if row == 0 or on > 0 or t > 5.4: crowd(c, P(t=0, ht=-.1, rs=1.2, re=.5), x, y, 1 if x < 0 else -1, 1, cl); lamp(c, x + (52 if x < 0 else -52), y - 128, .8, t, on)
    u = smooth((t - 3.6) / .5) * (1 - smooth((t - 4.9) / .4)); on2 = smooth((t - 4.2) / .3); ld = lerp(.25, 1, on2)
    J = girl(c, P(t=.02 + .12 * u, ht=.05, rs=1.2, re=.35 - .2 * u), -75, 0, 1, glow=True); lamp(c, -75 + J['rhd'][0] + 8, J['rhd'][1] - 14, 1, t)
    K = man(c, P(t=.02 + .12 * u, ht=.1, rs=1.2, re=.35 - .2 * u), 75, 0, -1, mix('#27314d', MAN, ld)); lamp(c, 75 + K['rhd'][0] - 8, K['rhd'][1] - 14, 1, t, on2)
    bub(c, 40, -250, '"Tera kam nahi hoga?"', vis(t, 1.6, 3.5), 42, 30); c.restore()

G_, R1, W1 = GOLD, RED, WHITE
def L(*a): return [[(s, k) for s, k in ln] for ln in a]
# name: n, fn, dur, cta time, cta, [(from, to, lines)], music, sound effects, key
EPS = dict(
 beej=(7, beej, 13.6, 10.9, 'JO SABAR KAR RAHA HAI, USE BHEJO', [(0, 2.8, L([('ROZ PAANI DIYA.', W1)], [('KUCH NAHI', R1), (' UGA.', W1)])), (2.9, 5.9, L([('LOG HASNE LAGE.', R1)])), (6.8, 8.7, L([('ANDAR ', W1), ('JADEIN', G_)], [('BAN RAHI THI.', W1)])), (9.6, 20, L([('MEHNAT DIKHTI NAHI,', W1)], [('PHIR ACHANAK ', W1), ('DIKHTI HAI.', G_)]))], [(0, 6, 'soft'), (6.1, 8.7, 'soft'), (8.8, 13.6, 'lift')], [('ping', 2.9), ('whoosh', 6), ('rumble', 8.7), ('chime', 9.4)], 0),
 chhata=(8, chhata, 13.0, 10.2, 'APNE BEST LEADER KO BHEJO', [(0, 2.9, L([('BAARISH SAB PE THI.', W1)], [('CHHATA', R1), (' EK KE PAAS.', W1)])), (3.0, 5.7, L([('BOSS', R1), (' NE KHUD KO', W1)], [('BACHAYA.', W1)])), (6.3, 8.9, L([('LEADER', G_), (' NE TEAM KO', W1)], [('BACHAYA.', W1)])), (9.0, 20, L([('CHHATA BADA NAHI,', W1)], [('DIL BADA', G_), (' CHAHIYE.', W1)]))], [(0, 5.8, 'tense'), (6, 13, 'lift')], [('rumble', 0), ('slam', 5.85), ('chime', 6.6), ('ping', 9.0)], 2),
 phone=(9, phonetable, 13.4, 11.0, 'FAMILY GROUP MEIN BHEJO', [(0, 2.9, L([('EK TABLE.', W1)], [('CHAAR AKELE', R1), (' LOG.', W1)])), (3.0, 5.9, L([('SAB ONLINE THE.', W1)], [('SAATH KOI NAHI.', R1)])), (6.1, 8.7, L([('PHIR EK NE', W1)], [('PHONE RAKHA.', G_)])), (9.0, 20, L([('ROZ BAS ', W1), ('20 MINUTE.', G_)], [('BINA PHONE.', W1)]))], [(0, 6, 'soft'), (6.2, 8.8, 'soft'), (8.9, 13.4, 'lift')], [('ping', a) for a in (.8, 1.7, 2.4, 3.6, 4.4)] + [('thud', a) for a in (6.8, 7.6, 8.2, 8.8)] + [('chime', 9.1)], -1),
 bojh=(10, bojh, 13.6, 10.9, 'JISE HALKA HONA HAI, USE BHEJO', [(0, 2.6, L([('PAHAAD BHAARI', W1)], [('NAHI THA.', W1)])), (2.7, 4.8, L([('BOJH', R1), (' BHAARI THA.', W1)])), (5.0, 8.4, L([('EK EK KARKE', W1)], [('CHHOD DIYA.', G_)])), (9.2, 20, L([('UPAR WAHI JAATA HAI', W1)], [('JO ', W1), ('CHHODNA', G_), (' JAANTA HAI.', W1)]))], [(0, 4.8, 'tense'), (5, 13.6, 'lift')], [('thud', a + .3) for a in BT] + [('rumble', .4), ('chime', 9.6)], 1),
 sheesha=(11, sheesha, 13.4, 10.9, 'JO KHUD KO KAM SAMAJHTA HAI, USE BHEJO', [(0, 2.8, L([('LOGON NE JO KAHA,', W1)], [('USNE ', W1), ('MAAN LIYA.', R1)])), (2.9, 5.6, L([('AUR CHHOTI', R1)], [('HOTI GAYI.', W1)])), (6.2, 8.7, L([('PHIR SHEESHE MEIN', W1)], [('KHUD KO DEKHA.', G_)])), (9.1, 20, L([('LOGON KI NAHI,', W1)], [('APNI NAZAR', G_), (' SE DEKHO.', W1)]))], [(0, 5.8, 'soft'), (6.1, 13.4, 'lift')], [('no', .5), ('no', 1.6), ('no', 2.8), ('chime', 6.2), ('whoosh', 8.6)], 3),
 mashaal=(12, mashaal, 13.2, 10.6, 'APNE GURU KO BHEJO', [(0, 2.5, L([('UNKE KADAM ', W1), ('THAKNE', R1)], [('LAGE THE.', W1)])), (2.7, 5.5, L([('MASHAAL', G_), (' NAHI BUJHNE DI.', W1)])), (6.2, 8.7, L([('BAS HAATH ', W1), ('BADLA.', G_)])), (8.9, 20, L([('GURU WOH JO', W1)], [('AAGE BADHA DE.', G_)]))], [(0, 5.5, 'soft'), (5.7, 13.2, 'lift')], [('whoosh', 5.1), ('chime', 5.6)] + [('ping', 6.5 + .45 * k) for k in range(7)], -3),
 barf=(13, barf, 13.4, 10.9, 'MEHNAT KARNE WAALE KO BHEJO', [(0, 2.8, L([('LOGON NE SIRF', W1)], [('YEH ', W1), ('DEKHA.', R1)])), (2.9, 5.5, L([('"', W1), ('KISMAT', R1), (' HAI ISKI."', W1)])), (6.2, 9.0, L([('YEH ', W1), ('NAHI', R1), (' DEKHA.', W1)])), (9.1, 20, L([('KISMAT UPAR,', W1)], [('MEHNAT NEECHE.', G_)]))], [(0, 5.5, 'tense'), (5.8, 13.4, 'lift')], [('whoosh', 5.7)] + [('thud', 6.7 + .33 * k) for k in range(6)] + [('chime', 9.2)], 0),
 patang=(14, patang, 13.6, 11.0, 'APNI DOR KO BHEJO', [(0, 2.1, L([('PATANG KO ', W1), ('DOR', G_)], [('BURI LAGTI THI.', W1)])), (2.2, 4.8, L([('"AZAAD', R1), (' HONA HAI."', W1)])), (5.1, 7.3, L([('DOR KATI.', R1)])), (7.4, 9.0, L([('AUR GIR GAYI.', W1)])), (9.2, 20, L([('DOR ROKTI NAHI,', W1)], [('UDAATI', G_), (' HAI.', W1)]))], [(0, 4.8, 'soft'), (5, 7.2, 'tense'), (8.4, 13.6, 'lift')], [('slam', 4.95), ('fall', 5.2), ('thud', 7.2), ('chime', 9.0), ('whoosh', 8.5)], 2),
 jawan=(15, jawan, 13.8, 11.4, 'HAR FAUJI KO SALAAM BHEJO', [(0, 3.0, L([('RAAT KE ', W1), ('2 BAJE.', G_)], [('SAB SO RAHE HAIN.', W1)])), (3.4, 5.7, L([('KYUNKI KOI', W1)], [('JAAG RAHA HAI.', G_)])), (6.0, 8.7, L([('USKI BHI ', W1), ('MAA', G_), (' HAI.', W1)], [('USKA BHI ', W1), ('GHAR', G_), (' HAI.', W1)])), (9.0, 20, L([('ARMY DAY', G_)], [('JAI HIND', W1)]))], [(0, 5.6, 'soft'), (5.8, 8.8, 'soft'), (8.9, 13.8, 'lift')], [('whoosh', 3.3), ('rumble', 5), ('thud', 9.4), ('chime', 9.5)], -2),
 dukaan=(16, dukaan, 13.6, 11.1, 'JISNE KHUD KA KAAM SHURU KIYA, USE BHEJO', [(0, 2.7, L([('DUKAAN KHULI.', W1)], [('KOI NAHI AAYA.', R1)])), (2.8, 5.3, L([('MAHEENA BEET GAYA.', W1)])), (5.4, 7.4, L([('SABNE KAHA,', W1)], [('"', W1), ('CHHOD DE.', R1), ('"', W1)])), (7.7, 9.6, L([('USNE BAS', W1)], [('EK DIN AUR', G_), (' KHOLI.', W1)])), (9.8, 20, L([('PEHLA CUSTOMER', W1)], [('SABAR', G_), (' DEKH KE AATA HAI.', W1)]))], [(0, 7.4, 'soft'), (7.6, 13.6, 'lift')], [('thud', 2.8), ('thud', 5.4), ('chime', 7.6), ('ping', 9.4), ('ping', 9.7)], 1),
 suno=(17, suno, 13.6, 11.3, 'APNI SALES TEAM KO BHEJO', [(0, 2.7, L([('WOH BOLTA RAHA...', W1)], [('BOLTA RAHA...', R1)])), (2.8, 5.3, L([('CUSTOMER', G_), (' DOOR HOTA GAYA.', W1)])), (5.9, 8.0, L([('PHIR EK ', W1), ('SAWAAL', G_)], [('POOCHHA.', W1)])), (8.1, 9.8, L([('AUR ', W1), ('SUNA.', G_)])), (10.0, 20, L([('BOLNE SE NAHI,', W1)], [('SUNNE SE', G_), (' BIKTA HAI.', W1)]))], [(0, 5.3, 'tense'), (5.9, 9.7, 'soft'), (9.8, 13.6, 'lift')], [('ping', .3 + k) for k in range(5)] + [('slam', 5.4), ('chime', 9.9)], 0),
 maaghadi=(18, maaghadi, 13.6, 11.2, 'MAA KO BHEJO. AUR PHONE KARO.', [(0, 2.4, L([('GHADI RUK SAKTI HAI,', W1)], [('MAA', G_), (' NAHI.', W1)])), (2.5, 4.7, L([('KOI CHHUTTI NAHI.', R1)])), (4.8, 7.3, L([('KOI SALARY NAHI.', R1)])), (7.7, 9.6, L([('AAJ EK CUP CHAI', W1)], [('TUM', G_), (' BANAO.', W1)])), (9.8, 20, L([('USKA SUNDAY', W1)], [('TUM', G_), (' BAN JAO.', W1)]))], [(0, 7.3, 'soft'), (7.7, 13.6, 'lift')], [('ping', .5 * k + .2) for k in range(14)] + [('chime', 8.6)], -2),
 kuaan=(19, kuaan, 13.6, 11.2, 'JO CHHODNE WAALA HAI, USE BHEJO', [(0, 2.4, L([('MAHEENE KHODA.', W1)], [('PAANI ', W1), ('NAHI', R1), (' MILA.', W1)])), (2.6, 5.9, L([('THAK GAYA.', W1)], [('CHHOD DIYA.', R1)])), (6.4, 8.1, L([('BAS ', W1), ('3 FOOT', G_)], [('BAAKI THA.', W1)])), (8.3, 9.7, L([('KISI NE THODA', W1)], [('AUR KHODA.', G_)])), (9.9, 20, L([('RUKNE SE PEHLE', W1)], [('EK BAAR AUR.', G_)]))], [(0, 4.7, 'tense'), (4.9, 8, 'soft'), (9.7, 13.6, 'lift')], [('thud', .45 * k + .2) for k in range(10)] + [('chime', 6.3), ('thud', 8.4), ('thud', 8.85), ('thud', 9.3), ('rumble', 9.7), ('whoosh', 9.8)], 1),
 jhukna=(20, jhukna, 13.4, 10.9, 'JO HAMESHA JHUKTA HAI, USE BHEJO', [(0, 2.7, L([('HAR BAAR', W1)], [('THODA ', W1), ('JHUKA.', R1)])), (2.8, 5.8, L([('PHIR ', W1), ('THODA AUR.', R1)])), (6.0, 7.8, L([('"AUR KITNA?"', G_)])), (7.9, 9.3, L([('IS BAAR', W1)], [('KHADA HO GAYA.', G_)])), (9.5, 20, L([('DUSRON SE PEHLE', W1)], [('APNI IZZAT', G_), (' KARO.', W1)]))], [(0, 5.8, 'tense'), (6, 7.8, 'soft'), (8.2, 13.4, 'lift')], [('no', a) for a in (1.3, 2.9, 4.7, 6.1)] + [('slam', 8.4), ('chime', 9.2)], 0),
 cycle=(21, cycle, 14.0, 11.6, 'PAPA KO BHEJO. AAJ HI.', [(0, 3.7, L([('PEECHHE SE', W1)], [('PAPA', G_), (' NE PAKDA THA.', W1)])), (4.1, 6.1, L([('KAB CHHODA,', W1)], [('PATA NAHI CHALA.', G_)])), (6.7, 9.2, L([('SAALON BAAD...', G_)])), (9.4, 20, L([('AB PAKADNE KI BAARI', W1)], [('TUMHARI', G_), (' HAI.', W1)]))], [(0, 6.1, 'soft'), (6.5, 9.2, 'soft'), (9.3, 14, 'lift')], [('ping', .6), ('ping', .9), ('chime', 4.1), ('whoosh', 6.1), ('chime', 9.4)], -1),
 parda=(22, parda, 13.6, 11.2, 'APNE LIFE PARTNER KO BHEJO', [(0, 2.6, L([('TAALIYAN ', W1), ('USKE', G_), (' LIYE.', W1)])), (2.7, 5.2, L([('TROPHY BHI ', W1), ('USKI.', G_)])), (5.8, 8.6, L([('PAR PARDE KE', W1)], [('PEECHHE', R1), (' KAUN THA?', W1)])), (9.2, 20, L([('AADHI TROPHY', W1)], [('USKI', G_), (' BHI HAI.', W1)]))], [(0, 4.6, 'lift'), (5, 8.9, 'soft'), (9.1, 13.6, 'lift')], [('slam', .1), ('no', 4.7), ('whoosh', 5.0), ('chime', 9.5)], 2),
 karvaan=(23, karvaan, 13.4, 10.9, 'JISNE AKELE SHURU KIYA, USE BHEJO', [(0, 2.9, L([('WOH ', W1), ('AKELA', R1), (' CHALA.', W1)])), (3.4, 5.6, L([('PHIR ', W1), ('EK', G_), (' AUR AAYA.', W1)])), (6.0, 8.8, L([('PHIR RAASTA HI', W1)], [('BHAR GAYA.', G_)])), (9.0, 20, L([('BHEED KA INTEZAAR NAHI,', W1)], [('PEHLA KADAM.', G_)]))], [(0, 5.0, 'soft'), (5.1, 13.4, 'lift')], [('whoosh', .2), ('whoosh', 2.2), ('chime', 4.6), ('rumble', 5.4), ('rumble', 7), ('chime', 9.1)], 3),
 pankh=(24, pankh, 13.2, 10.8, 'APNI BETI KO BHEJO', [(0, 1.8, L([('USE ', W1), ('DEEWAR', R1), (' DI GAYI.', W1)])), (1.9, 5.3, L([('USNE USPE', W1)], [('PANKH', G_), (' BANA LIYE.', W1)])), (6.3, 8.7, L([('AUR ', W1), ('UD', G_), (' GAYI.', W1)])), (8.9, 20, L([('BETIYON KO DEEWAR NAHI,', W1)], [('AASMAAN', G_), (' DO.', W1)]))], [(0, 5.4, 'soft'), (6.0, 13.2, 'lift')], [('no', .2), ('no', .7), ('no', 1.2)] + [('ping', 2.0 + .42 * k) for k in range(7)] + [('chime', 6.1), ('whoosh', 6.9)], 1),
 mask=(25, mask, 13.8, 11.7, 'EK DOST KO AAJ PHONE KARO', [(0, 2.2, L([('SABSE ZYADA', W1)], [('HASNE WAALA DOST.', G_)])), (2.3, 4.2, L([('HAR PARTY KI ', W1), ('JAAN.', G_)])), (4.8, 6.9, L([('GHAR AAKE', W1)], [('CHUP', R1), (' HO JAATA HAI.', W1)])), (7.0, 9.6, L([('PHIR EK DOST', W1)], [('AA GAYA.', G_)])), (9.8, 20, L([('"THEEK HOON" PE', W1)], [('EK BAAR ', W1), ('AUR POOCHHO.', G_)]))], [(0, 4.2, 'lift'), (4.6, 8.8, 'soft'), (9, 13.8, 'soft')], [('thud', 5.5), ('ping', 6.5), ('ping', 7.0), ('ping', 7.5), ('chime', 8.6)], -3),
 tiranga=(26, tiranga, 13.6, 11.2, 'HAR INDIAN KO BHEJO', [(0, 2.8, L([('HAWA MEIN ', W1), ('TIRANGA', G_), (' THA.', W1)])), (2.9, 5.0, L([('SAB ', W1), ('PHONE', R1), (' MEIN THE.', W1)])), (5.4, 8.0, L([('USNE ', W1), ('GIRNE NAHI', G_), (' DIYA.', W1)])), (8.2, 20, L([('SIRF 26 JANUARY KO NAHI,', W1)], [('HAR DIN.', G_)]))], [(0, 5.0, 'tense'), (5.5, 13.6, 'lift')], [('whoosh', .1), ('whoosh', 2), ('whoosh', 5.0), ('chime', 5.6), ('chime', 8.3)], 2),
 girna=(27, girna, 13.4, 11.0, 'JO GIR KE BAITHA HAI, USE BHEJO', [(0, 2.4, L([('CHALNA SEEKHA,', W1)], [('100 BAAR', G_), (' GIRE.', W1)])), (2.5, 4.9, L([('EK BAAR BHI', W1)], [('RUKE ', W1), ('NAHI.', G_)])), (5.9, 7.4, L([('BADE HUE.', W1)], [('EK BAAR', R1), (' MEIN BAITH GAYE?', W1)])), (7.6, 9.6, L([('US BACHCHE KO', W1)], [('YAAD KARO.', G_)])), (9.8, 20, L([('TUM ', W1), ('UTHNA', G_), (' JAANTE HO.', W1)]))], [(0, 4.9, 'soft'), (5, 7.2, 'tense'), (7.4, 9.5, 'soft'), (9.6, 13.4, 'lift')], [('thud', a + .2) for a in (.7, 1.5, 2.2, 2.8, 3.3, 3.7)] + [('slam', 6.05), ('chime', 7.3), ('chime', 9.7)], 0),
 kal=(28, kal, 13.2, 10.8, '"KAL SE" WAALE DOST KO BHEJO', [(0, 2.8, L([('BAS EK ', W1), ('"KAL"', R1), (' THA.', W1)])), (2.9, 5.2, L([('PHIR EK AUR ', W1), ('"KAL".', R1)])), (5.3, 7.7, L([('AB WOH ', W1), ('PEECHHE', R1), (' PADA HAI.', W1)])), (8.4, 9.9, L([('ISKA EK HI ILAAJ:', W1)], [('AAJ.', G_)])), (10.0, 20, L([('5 MINUTE KA KAAM.', W1)], [('ABHI', G_), (' KARO.', W1)]))], [(0, 3.6, 'soft'), (3.7, 7.7, 'tense'), (8.5, 13.2, 'lift')], [('ping', .7), ('ping', 1.9), ('ping', 3.1), ('rumble', 3.7), ('rumble', 5.4), ('rumble', 6.8), ('slam', 8.5), ('chime', 9.2)], 1),
 kursi=(29, kursi, 13.6, 11.2, 'APNE BOSS KO BHEJO. HIMMAT HAI?', [(0, 2.5, L([('KURSI ', W1), ('OONCHI', R1), (' THI.', W1)])), (2.6, 5.4, L([('PAKADNE WAALE', W1)], [('JAATE GAYE.', R1)])), (6.0, 7.8, L([('KURSI GAYI.', R1)])), (7.9, 9.9, L([('TEAM ', G_), ('PHIR BHI AAYI.', W1)])), (10.0, 20, L([('KURSI SE NAHI,', W1)], [('LOGON SE', G_), (' BOSS HAI.', W1)]))], [(0, 5.5, 'tense'), (6.2, 9.6, 'soft'), (9.8, 13.6, 'lift')], [('no', 2.6), ('no', 3.4), ('no', 4.3), ('no', 5.1), ('slam', 5.95), ('chime', 9.8)], 0),
 diya=(30, diya, 13.6, 11.2, 'JISNE TUMHE RAASTA DIKHAYA, USE BHEJO', [(0, 3.3, L([('ANDHERA THA.', W1)], [('EK ', W1), ('DIYA', G_), (' THA.', W1)])), (3.6, 5.5, L([('USNE ', W1), ('BAANT', G_), (' DIYA.', W1)])), (5.9, 8.9, L([('USKA ', W1), ('KAM NAHI', G_), (' HUA.', W1)])), (9.1, 20, L([('GYAAN BAANTO.', W1)], [('ROSHNI', G_), (' BADHTI HAI.', W1)]))], [(0, 5.3, 'soft'), (5.5, 13.6, 'lift')], [('ping', 1.6), ('chime', 4.2)] + [('ping', 5.6 + .35 * k) for k in range(9)] + [('chime', 9.2)], -2))
def frame_(c, k, t):
    n, fn, dur, ct, cta, tx, *_ = EPS[k]; fn(c, t); shade(c, 720); brand(c)
    for a, b, ln in tx: big(c, t if a else t + .3, a, b + (.3 if not a else 0), ln, 385 if len(ln) > 1 else 420)
    if n in (7, 13, 19):
        v = clamp((t - ct) / .3); c.drawRect(skia.Rect.MakeLTRB(0, 1380, W, H), paint(a=255, shader=skia.GradientShader.MakeLinear([(0, 1380), (0, 1560)], [col('#070d1c', 0), col('#070d1c', int(225 * v))])))
    follow(c, t, ct, cta)
def render(k, still):
    from PIL import Image
    n, fn, dur, ct, cta, tx, secs, ev, key = EPS[k]; s = skia.Surface(W, H); c = s.getCanvas()
    def fr(t): c.save(); c.clear(col('#0a1226')); frame_(c, k, t); c.restore(); return s.toarray(colorType=skia.kRGBA_8888_ColorType)
    if still:
        ts = [dur * (i + .35) / 12 for i in range(12)]; sh = Image.new('RGB', (270 * 6, 480 * 2))
        for i, t in enumerate(ts): sh.paste(Image.fromarray(fr(t)[..., :3]).resize((270, 480)), (270 * (i % 6), 480 * (i // 6)))
        sh.save('out/s_%02d_%s.jpg' % (n, k), quality=86); return
    wv = '/tmp/%s.wav' % k
    with wave.open(wv, 'wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(m2.SR); f.writeframes((np.clip(fd3.audio(dur, secs, sorted(ev, key=lambda e: e[1]), key, n), -1, 1) * 32767).astype('<i2').tobytes())
    out = 'out/fark-dekho-ep%02d-%s.mp4' % (n, k)
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', '%dx%d' % (W, H), '-r', '30', '-i', '-', '-i', wv, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-level', '4.1', '-af', 'loudnorm=I=-14:TP=-1.5', '-ar', '44100', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for i in range(int(dur * 30)): p.stdin.write(fr(i / 30).tobytes())
    p.stdin.close(); assert p.wait() == 0; print(out, flush=True)
if __name__ == '__main__':
    ks = list(EPS) if sys.argv[1] == 'all' else sys.argv[1].split(',')
    for k in ks:
        try: render(k, '--still' in sys.argv)
        except Exception as e: import traceback; print('FAIL', k); traceback.print_exc(limit=-2)
