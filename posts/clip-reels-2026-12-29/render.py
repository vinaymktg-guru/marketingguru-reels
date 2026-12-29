"""Clip reels for @marketingguru_vp (29 Dec 2026 batch).
Usage: python3 render.py <id>   (ids in clips.json)
Layout 1080x1920: pill + VP logo, Hinglish hook, clip in the middle, credit,
SAVE line, footer; mid-video FOLLOW nudge; 5 s FOLLOW end card. yuv420p.
"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
F = lambda n, s: ImageFont.truetype(os.path.join(REPO, 'fonts', n), s)
NAVY = (11, 31, 58); NAVY2 = (5, 15, 30); GOLD = (245, 179, 1); WHITE = (255, 255, 255)
W, H = 1080, 1920
TMP = '/home/claude/work/render'


def gradient():
    im = Image.new('RGB', (W, H))
    d = ImageDraw.Draw(im)
    for y in range(H):
        t = y / H
        c = tuple(int(NAVY[i] * (1 - abs(t - 0.45) * 1.2) + NAVY2[i] * abs(t - 0.45) * 1.2) for i in range(3))
        d.line([(0, y), (W, y)], fill=c)
    return im


def rich_line(d, y, words, font, cx=W // 2, fill=WHITE, stroke=0):
    """words: list of (text, gold?)"""
    sp = font.getlength(' ')
    total = sum(font.getlength(t) for t, _ in words) + sp * (len(words) - 1)
    x = cx - total / 2
    for t, g in words:
        c = GOLD if g else fill
        if '\u20b9' in t:
            rf = ImageFont.truetype(os.path.join(REPO, 'fonts', 'anton-ext.ttf'), font.size)
            for ch in t:
                f2 = rf if ch == '\u20b9' else font
                d.text((x, y), ch, font=f2, fill=c, stroke_width=stroke, stroke_fill=(0, 0, 0)); x += f2.getlength(ch)
            x += sp
            continue
        d.text((x, y), t, font=font, fill=c, stroke_width=stroke, stroke_fill=(0, 0, 0))
        x += font.getlength(t) + sp


def parse(line):
    # *word* = gold
    out = []
    for w in line.split(' '):
        g = w.startswith('*')
        out.append((w.strip('*'), g))
    return out


def fit_font(lines, name, start, maxw):
    s = start
    while s > 40:
        f = F(name, s)
        if all(sum(f.getlength(t) for t, _ in parse(l)) + f.getlength(' ') * (len(parse(l)) - 1) <= maxw for l in lines):
            return f, s
        s -= 2
    return F(name, s), s


def logo(size_w):
    lg = Image.open(os.path.join(REPO, 'assets', 'vp_logo.png')).convert('RGBA')
    return lg.resize((size_w, int(lg.height * size_w / lg.width)), Image.LANCZOS)


def pill(d, x, y, text):
    f = F('Poppins-Bold.ttf', 30)
    tw = f.getlength(text)
    d.rounded_rectangle([x, y, x + tw + 44, y + 56], radius=28, fill=GOLD)
    d.text((x + 22, y + 9), text, font=f, fill=NAVY)


def overlay(cfg, box):
    """Static frame overlay (RGBA) + returns it. box = clip placement (x,y,w,h)."""
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    pill(d, 40, 48, cfg['pill'])
    lg = logo(170)
    im.alpha_composite(lg, (W - lg.width - 36, 30))
    # hook
    lines = cfg['hook']
    font, s = fit_font(lines, 'anton.ttf', 96, 1000)
    while int(s * 1.12) * len(lines) > box[1] - 150 - 24 and s > 50:
        s -= 2; font = F('anton.ttf', s)
    lh = int(s * 1.12)
    top = 150 + (box[1] - 150 - 30 - lh * len(lines)) // 2
    for i, l in enumerate(lines):
        rich_line(d, top + i * lh, parse(l), font)
    # credit + save line under the clip
    by = box[1] + box[3]
    fc = F('Poppins-Medium.ttf', 28)
    ct = cfg['credit']
    d.text(((W - fc.getlength(ct)) / 2, by + 18), ct, font=fc, fill=(255, 255, 255, 170))
    fs = F('anton.ttf', 58)
    rich_line(d, max(by + 70, 1700), parse('*SAVE* KARO. TEAMMATE KO *BHEJO.*'), fs)
    # footer
    d.rectangle([0, H - 86, W, H], fill=(5, 15, 30, 235))
    d.line([(0, H - 86), (W, H - 86)], fill=GOLD, width=3)
    ff = F('Poppins-Bold.ttf', 32)
    t = '@marketingguru_vp  |  THE MARKETING GURU'
    d.text(((W - ff.getlength(t)) / 2, H - 66), t, font=ff, fill=WHITE)
    # optional cover box over the source's own fixed text box
    if cfg.get('cover'):
        cx, cy, cw, ch, txt = cfg['cover']
        sc = box[2] / cfg['crop'][2]
        X = box[0] + (cx - cfg['crop'][0]) * sc; Y = box[1] + (cy - cfg['crop'][1]) * sc
        d.rounded_rectangle([X, Y, X + cw * sc, Y + ch * sc], radius=30, fill=(11, 31, 58, 255), outline=GOLD, width=5)
        f2, s2 = fit_font(txt, 'anton.ttf', 70, cw * sc - 60)
        lh2 = int(s2 * 1.15)
        ty = Y + (ch * sc - lh2 * len(txt)) / 2
        for i, l in enumerate(txt):
            rich_line(d, ty + i * lh2, parse(l), f2, cx=int(X + cw * sc / 2))
    return im


def nudge(box):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = F('Poppins-Bold.ttf', 34)
    t = 'Roz ek sabak  >>  FOLLOW @marketingguru_vp'
    tw = f.getlength(t)
    x = (W - tw) / 2 - 30; y = box[1] + 24
    d.rounded_rectangle([x, y, x + tw + 60, y + 70], radius=35, fill=GOLD)
    d.text((x + 30, y + 13), t, font=f, fill=NAVY)
    return im


PHOTO = '/home/claude/work/vinay_front.jpg'  # Drive "21_grey_blazer_smile_signature.jpg" (id 10nnbOXz9aChh2S6NfEDEvxn0sY5UpVVJ); kept out of the public repo


def endcard(path):
    """Full photo (no cutout, no circle crop), front facing, gold frame."""
    bg = gradient().convert('RGBA')
    lg = logo(200)
    bg.alpha_composite(lg, ((W - lg.width) // 2, 80))
    ph = Image.open(PHOTO).convert('RGB')
    pw = 860; phh = int(ph.height * pw / ph.width)
    ph = ph.resize((pw, phh), Image.LANCZOS)
    px, py = (W - pw) // 2, 265
    glow = Image.new('RGBA', (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(glow)
    gd.rounded_rectangle([px - 22, py - 22, px + pw + 22, py + phh + 22], radius=40, fill=(245, 179, 1, 110))
    bg.alpha_composite(glow.filter(ImageFilter.GaussianBlur(26)))
    d = ImageDraw.Draw(bg)
    d.rounded_rectangle([px - 9, py - 9, px + pw + 9, py + phh + 9], radius=28, fill=GOLD)
    m = Image.new('L', (pw, phh), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, pw - 1, phh - 1], radius=22, fill=255)
    bg.paste(ph, (px, py), m)
    d = ImageDraw.Draw(bg)
    f2 = F('Poppins-Bold.ttf', 44); f3 = F('Poppins-Medium.ttf', 38)
    y0 = py + phh + 40
    t = '25 saal ka field experience. Roz ek sabak.'
    d.text(((W - f3.getlength(t)) / 2, y0), t, font=f3, fill=WHITE)
    fb = F('anton.ttf', 76); t = 'FOLLOW KARO'
    bw = fb.getlength(t) + 120
    d.rounded_rectangle([(W - bw) / 2, y0 + 70, (W + bw) / 2, y0 + 195], radius=62, fill=GOLD)
    d.text(((W - fb.getlength(t)) / 2, y0 + 82), t, font=fb, fill=NAVY)
    t = '@marketingguru_vp'
    d.text(((W - f2.getlength(t)) / 2, y0 + 225), t, font=f2, fill=WHITE)
    bg.convert('RGB').save(path)


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-3000:]); sys.exit(1)


def main(cid):
    cfg = json.load(open(os.path.join(HERE, 'clips.json')))[cid]
    os.makedirs(TMP, exist_ok=True)
    src = cfg['src']
    x, y, w, h = cfg['crop']
    n = len(cfg['hook'])
    maxh = 1180 if n <= 2 else 1060
    s = min(1080 / w, maxh / h)
    bw, bh = int(w * s) // 2 * 2, int(h * s) // 2 * 2
    bx = (W - bw) // 2
    by = int((1035 if n <= 2 else 1090) - bh / 2)
    box = (bx, by, bw, bh)
    gradient().save(f'{TMP}/{cid}_bg.png')
    overlay(cfg, box).save(f'{TMP}/{cid}_ov.png')
    nudge(box).save(f'{TMP}/{cid}_nudge.png')
    endcard(f'{TMP}/endcard.png')
    segs = cfg.get('segments') or [[0, float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src]))]]
    dur = sum(b - a for a, b in segs)
    n0 = dur * 0.45
    # trims
    vparts = ''.join(f'[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS[a{i}];' for i, (a, b) in enumerate(segs))
    cat = ''.join(f'[v{i}][a{i}]' for i in range(len(segs))) + f'concat=n={len(segs)}:v=1:a=1[vc][ac];'
    fg = (vparts + cat +
          f'[vc]crop={w}:{h}:{x}:{y},scale={bw}:{bh}:flags=lanczos,unsharp=5:5:0.6,fps=30,setsar=1[clip];'
          f'[1:v][clip]overlay={bx}:{by}[b1];[b1][2:v]overlay=0:0[b2];'
          f"[b2][3:v]overlay=0:0:enable='between(t,{n0:.2f},{n0 + 3.5:.2f})',format=yuv420p,setsar=1[main];"
          f'[4:v]scale={W}:{H},fps=30,format=yuv420p,setsar=1,fade=t=in:st=0:d=0.4[end];'
          f'[ac]loudnorm=I=-16:TP=-1.5,aresample=44100,afade=t=out:st={dur - 0.6:.2f}:d=0.6[am];'
          f'[5:a]atrim=0:5,aresample=44100[ae];'
          f'[main][am][end][ae]concat=n=2:v=1:a=1[v][a]')
    out = os.path.join(HERE, 'out', f'{cid}.mp4')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    run(['ffmpeg', '-v', 'error', '-y', '-i', src,
         '-loop', '1', '-t', f'{dur:.2f}', '-i', f'{TMP}/{cid}_bg.png',
         '-loop', '1', '-t', f'{dur:.2f}', '-i', f'{TMP}/{cid}_ov.png',
         '-loop', '1', '-t', f'{dur:.2f}', '-i', f'{TMP}/{cid}_nudge.png',
         '-loop', '1', '-t', '5', '-i', f'{TMP}/endcard.png',
         '-f', 'lavfi', '-t', '5', '-i', 'anullsrc=r=44100:cl=stereo',
         '-filter_complex', fg, '-map', '[v]', '-map', '[a]',
         '-c:v', 'libx264', '-profile:v', 'high', '-level', '4.1', '-pix_fmt', 'yuv420p', '-preset', 'veryfast', '-crf', '22',
         '-c:a', 'aac', '-b:a', '128k', '-ar', '44100', '-movflags', '+faststart', out])
    run(['ffmpeg', '-v', 'error', '-y', '-ss', str(cfg.get('cover_t', 1.0)), '-i', out, '-frames:v', '1', '-q:v', '3', os.path.join(HERE, 'out', f'{cid}_cover.jpg')])
    print(cid, 'ok', round(dur + 5, 1), 's')


if __name__ == '__main__':
    for c in sys.argv[1:]:
        main(c)
