"""Style D 'Bold Story' carousel renderer (B&W photo left, condensed italic caps right, brush highlights).
Usage: python3 style_d.py  -> renders sample slides into ./out
"""
import random, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
ANTON = '/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
SIGN = os.path.join(HERE, 'MrDafoe.ttf')
LOGO = '/home/claude/marketingguru-reels/assets/vp_logo.png'
W, H = 1080, 1350
COL_X0, COL_X1 = 500, 1045
SHEAR = 0.17

THEMES = {
    'red':  dict(accent=(226, 16, 16), on_accent=(10, 10, 10), bg=(8, 8, 8)),
    'gold': dict(accent=(214, 166, 62), on_accent=(10, 14, 30), bg=(6, 9, 20)),
}

def placeholder_photo():
    """Neutral stand-in until Vinay's real photo is dropped in."""
    im = Image.new('L', (W, H), 18)
    d = ImageDraw.Draw(im)
    # soft studio light
    glow = Image.new('L', (W, H), 0)
    ImageDraw.Draw(glow).ellipse((-200, 100, 700, 1100), fill=70)
    im = ImageChops.add(im, glow.filter(ImageFilter.GaussianBlur(160)))
    fig = Image.new('L', (W, H), 0)
    fd = ImageDraw.Draw(fig)
    fd.ellipse((170, 330, 450, 690), fill=120)                 # head
    fd.rectangle((265, 660, 355, 760), fill=110)               # neck
    fd.polygon([(20, 1350), (60, 900), (200, 760), (420, 760), (560, 900), (600, 1350)], fill=95)
    fig = fig.filter(ImageFilter.GaussianBlur(6))
    im = ImageChops.lighter(im, fig)
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(ANTON, 26)
    d.text((310, 1040), 'VINAY KA B&W PHOTO', font=f, fill=170, anchor='mm')
    d.text((310, 1075), '(photo library se)', font=f, fill=130, anchor='mm')
    return im.convert('RGB')

def prep_photo(path):
    if not path:
        return placeholder_photo()
    p = Image.open(path).convert('RGB')
    p = ImageOps.fit(p, (W, H), centering=(0.3, 0.3))
    p = ImageOps.grayscale(p)
    p = ImageOps.autocontrast(p, cutoff=1)
    return p.convert('RGB')

def vignette(base, bg):
    """Dark gradient so the right column stays readable."""
    mask = Image.new('L', (W, H), 0)
    px = mask.load()
    for x in range(W):
        a = 0 if x < 380 else min(255, int((x - 380) / 260 * 255))
        for y in range(0, H, 1):
            px[x, y] = a
    mask = mask.filter(ImageFilter.GaussianBlur(30))
    dark = Image.new('RGB', (W, H), bg)
    out = Image.composite(dark, base, mask)
    # edge darkening top/bottom
    v = Image.new('L', (W, H), 0)
    ImageDraw.Draw(v).rectangle((0, 0, W, 120), fill=140)
    ImageDraw.Draw(v).rectangle((0, H - 160, W, H), fill=170)
    return Image.composite(dark, out, v.filter(ImageFilter.GaussianBlur(60)))

def brush(w, h, color, seed):
    rnd = random.Random(seed)
    m = Image.new('L', (w + 60, h + 30), 0)
    d = ImageDraw.Draw(m)
    d.rectangle((30, 15, w + 30, h + 15), fill=255)
    for _ in range(140):               # ragged ends and edges
        side = rnd.choice(['l', 'r', 't', 'b'])
        if side in 'lr':
            y = rnd.randint(15, h + 15); ln = rnd.randint(8, 34)
            x = 30 if side == 'l' else w + 30
            d.line((x, y, x + (-ln if side == 'l' else ln), y + rnd.randint(-3, 3)), fill=255, width=rnd.randint(1, 4))
        else:
            x = rnd.randint(30, w + 30)
            y = 15 if side == 't' else h + 15
            d.line((x, y, x + rnd.randint(4, 20), y + (-rnd.randint(1, 7) if side == 't' else rnd.randint(1, 7))), fill=255, width=2)
    for _ in range(25):                # dry-brush gaps
        x = rnd.randint(30, w + 30); y = rnd.randint(15, h + 15)
        d.line((x, y, x + rnd.randint(10, 60), y), fill=0, width=1)
    m = m.filter(ImageFilter.GaussianBlur(0.8))
    layer = Image.new('RGBA', m.size, color + (0,))
    layer.putalpha(m)
    return layer.rotate(rnd.uniform(-1.6, 1.6), expand=True, resample=Image.BICUBIC)

def fit_font(text, max_w, max_size):
    s = max_size
    while s > 20:
        f = ImageFont.truetype(ANTON, s)
        if f.getlength(text) * 1.0 <= max_w:
            return f
        s -= 2
    return ImageFont.truetype(ANTON, 20)

def text_img(text, font, fill):
    bb = font.getbbox(text)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    pad = int(th * SHEAR) + 10
    im = Image.new('RGBA', (tw + pad * 2, th + 20), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((pad - bb[0], 10 - bb[1]), text, font=font, fill=fill)
    # italic via shear
    return im.transform(im.size, Image.AFFINE, (1, SHEAR, -SHEAR * im.size[1] / 2, 0, 1, 0), resample=Image.BICUBIC)

SIZES = {'s': 54, 'm': 78, 'l': 104, 'xl': 220}

def render(lines, photo, theme, page, total, out, seed=1):
    t = THEMES[theme]
    base = vignette(prep_photo(photo), t['bg']).convert('RGBA')
    colw = COL_X1 - COL_X0
    blocks = []
    for kind, txt in lines:
        if kind == 'div':
            blocks.append(('div', None, 34)); continue
        if kind == 'sign':
            f = ImageFont.truetype(SIGN, 96)
            blocks.append(('sign', (txt, f), 140)); continue
        size_key, style = kind.split('-') if '-' in kind else (kind, 'w')
        f = fit_font(txt, colw - (60 if style == 'hl' else 30), SIZES[size_key])
        col = {'w': (255, 255, 255), 'a': t['accent'], 'hl': t['on_accent']}[style]
        im = text_img(txt, f, col)
        gap = 8 if style != 'hl' else 34
        blocks.append((style, im, im.size[1] + gap))
    total_h = sum(b[2] for b in blocks)
    y = max(110, (H - total_h) // 2 - 10)
    cx = (COL_X0 + COL_X1) // 2
    for i, (style, im, h) in enumerate(blocks):
        if style == 'div':
            line = Image.new('RGBA', (int(colw * 0.62), 4), (0, 0, 0, 0))
            ld = ImageDraw.Draw(line)
            for x in range(line.size[0]):
                a = int(255 * (1 - abs(x - line.size[0] / 2) / (line.size[0] / 2)) ** 0.6)
                ld.line((x, 0, x, 3), fill=(255, 255, 255, a))
            base.alpha_composite(line, (cx - line.size[0] // 2, y + 14))
        elif style == 'sign':
            txt, f = im
            sl = Image.new('RGBA', (620, 160), (0, 0, 0, 0))
            sd = ImageDraw.Draw(sl)
            sd.text((310, 70), txt, font=f, fill=(255, 255, 255), anchor='mm')
            sd.arc((150, 95, 620, 175), 205, 320, fill=t['accent'], width=4)
            base.alpha_composite(sl, (cx - 310, y))
        else:
            x = cx - im.size[0] // 2
            if style == 'hl':
                b = brush(im.size[0] + 24, im.size[1] + 14, t['accent'], seed + i)
                base.alpha_composite(b, (cx - b.size[0] // 2, y + im.size[1] // 2 - b.size[1] // 2 - 2))
            base.alpha_composite(im, (x, y))
        y += h
    d = ImageDraw.Draw(base)
    d.text((W - 50, 48), f'{page}/{total}', font=ImageFont.truetype(ANTON, 34), fill=(255, 255, 255), anchor='ra')
    if os.path.exists(LOGO):
        lg = Image.open(LOGO).convert('RGBA'); lg.thumbnail((110, 110))
        base.alpha_composite(lg, (36, 30))
    d.text((W // 2, H - 46), '@marketingguru_vp', font=ImageFont.truetype(ANTON, 30), fill=(200, 200, 200), anchor='mm')
    base.convert('RGB').save(out, quality=92)

if __name__ == '__main__':
    od = os.path.join(HERE, 'out'); os.makedirs(od, exist_ok=True)
    cover = [('m', 'PICHHLA MAHINA'), ('l-hl', 'KHARAB GAYA?'), ('div', ''),
             ('m', 'KOI BAAT NAHI.'), ('xl-a', '1 TARIKH'), ('m', 'PHIR SE AATI HAI.')]
    mid = [('m', '25 SAAL FIELD MEIN'), ('m', 'EK BAAT SEEKHI:'), ('div', ''),
           ('m', 'TARGET MISS'), ('l-hl', 'HAAR NAHI HAI.'), ('div', ''),
           ('s', 'HAAR TAB HAI JAB AAP'), ('l-a', 'AGLE DIN'), ('s', 'BAG UTHANA CHHOD DO.')]
    last = [('m', 'CHAHE AAP'), ('m-a', 'MR, ASM YA RSM HO...'), ('div', ''),
            ('m', 'KAL SE PHIR'), ('l-hl', 'SHURU KARO.'), ('div', ''),
            ('m', 'ZERO SE NAHI.'), ('l-hl', 'EXPERIENCE SE.'), ('sign', 'Vinay Pandey')]
    photo = sys.argv[1] if len(sys.argv) > 1 else None
    render(cover, photo, 'red', 1, 7, f'{od}/cover_red.jpg', 3)
    render(cover, photo, 'gold', 1, 7, f'{od}/cover_gold.jpg', 3)
    render(mid, photo, 'red', 4, 7, f'{od}/mid_red.jpg', 5)
    render(last, photo, 'red', 7, 7, f'{od}/last_red.jpg', 9)
    render(last, photo, 'gold', 7, 7, f'{od}/last_gold.jpg', 9)
    print('ok')
