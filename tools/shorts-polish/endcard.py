"""VP logo on every frame + animated SUBSCRIBE end card (YouTube Short)."""
import os, math, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
REPO = '/home/claude/marketingguru-reels'
W, H = 1080, 1920
END_DUR = 4.5
GOLD = (245, 179, 1); NAVY = (11, 31, 58); WHITE = (255, 255, 255)
F = lambda n, s: ImageFont.truetype(os.path.join(REPO, 'fonts', n), s)
ease = lambda x: 0.0 if x <= 0 else 1.0 if x >= 1 else 1 - (1 - x) ** 3

_lg = Image.open(os.path.join(REPO, 'assets', 'vp_logo.png')).convert('RGBA')
def _logo(w):
    return _lg.resize((w, int(_lg.height * w / _lg.width)), Image.LANCZOS)

# ---- logo layer: top-right, with a soft dark halo so gold reads on the white room
_L = _logo(190)
_layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
LX, LY = W - _L.width - 30, 34
halo = Image.new('RGBA', (W, H), (0, 0, 0, 0))
ImageDraw.Draw(halo).ellipse([LX - 10, LY - 14, LX + _L.width + 10, LY + _L.height + 14], fill=(0, 0, 0, 120))
_layer.alpha_composite(halo.filter(ImageFilter.GaussianBlur(18)))
_layer.alpha_composite(_L, (LX, LY))
_la = np.asarray(_layer).astype(np.float32)
_la_rgb = _la[..., 2::-1]; _la_a = _la[..., 3:4] / 255.0   # to BGR
_box = (slice(0, LY + _L.height + 40), slice(LX - 40, W))
def logo_layer(bgr):
    y, x = _box
    roi = bgr[y, x].astype(np.float32)
    a = _la_a[y, x]
    bgr = bgr.copy()
    bgr[y, x] = (roi * (1 - a) + _la_rgb[y, x] * a).astype(np.uint8)
    return bgr

# ---- end card assets
_av = Image.open(os.path.join(REPO, 'assets', 'vinay_avatar.png')).convert('RGBA')
_bigL = _logo(230)
fN, fS, fB, fT = F('Poppins-Bold.ttf', 60), F('Poppins-Medium.ttf', 36), F('Poppins-Bold.ttf', 54), F('anton.ttf', 74)

def _bg():
    g = np.linspace(0, 1, H)[:, None]
    top, bot = np.array([18, 40, 72]), np.array([4, 10, 22])
    arr = (top * (1 - g) + bot * g)[:, None, :].repeat(W, 1).astype(np.uint8).reshape(H, W, 3)
    im = Image.fromarray(arr).convert('RGBA')
    glow = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse([140, 520, 940, 1320], fill=GOLD + (55,))
    im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(120)))
    return im
BG = _bg()

def ctext(d, y, s, f, fill):
    d.text(((W - d.textlength(s, font=f)) / 2, y), s, font=f, fill=fill)

def endcard_frame(last_bgr, t):
    a0 = ease(t / 0.35)
    base = Image.fromarray(cv2.cvtColor(last_bgr, cv2.COLOR_BGR2RGB)).convert('RGBA')
    im = Image.blend(base, BG, a0)
    a1, a2, a3 = ease((t - .25) / .4), ease((t - .55) / .45), ease((t - .95) / .4)
    a4, a6 = ease((t - 1.35) / .35), ease((t - 3.1) / .4)
    # logo
    if a1 > 0:
        L = _bigL.copy(); L.putalpha(L.getchannel('A').point(lambda v: int(v * a1)))
        im.alpha_composite(L, ((W - L.width) // 2, 150 - int(30 * (1 - a1))))
    # avatar in gold ring, pops in
    if a2 > 0:
        r = int(190 * (0.8 + 0.2 * a2)); cx, cy = W // 2, 820
        ring = Image.new('RGBA', (W, H), (0, 0, 0, 0)); rd = ImageDraw.Draw(ring)
        rd.ellipse([cx - r - 26, cy - r - 26, cx + r + 26, cy + r + 26], fill=GOLD + (int(120 * a2),))
        im.alpha_composite(ring.filter(ImageFilter.GaussianBlur(22)))
        rd = ImageDraw.Draw(im)
        rd.ellipse([cx - r - 9, cy - r - 9, cx + r + 9, cy + r + 9], fill=GOLD + (int(255 * a2),))
        av = _av.resize((2 * r, 2 * r), Image.LANCZOS)
        m = Image.new('L', (2 * r, 2 * r), 0); ImageDraw.Draw(m).ellipse([0, 0, 2 * r - 1, 2 * r - 1], fill=int(255 * a2))
        im.paste(av.convert('RGB'), (cx - r, cy - r), m)
    d = ImageDraw.Draw(im)
    if a3 > 0:
        ctext(d, 1055 + int(25 * (1 - a3)), 'Vinay Pandey', fN, WHITE + (int(255 * a3),))
        ctext(d, 1135 + int(25 * (1 - a3)), '@themarketingguru_vp  •  25 saal field ka sach', fS, (201, 204, 212, int(255 * a3)))
    # subscribe button: pulse -> tap -> SUBSCRIBED
    if a4 > 0:
        done = t > 2.55
        pulse = 1 + (0.05 * math.sin(t * 10) if not done else 0)
        bw, bh = int(560 * pulse * (0.85 + 0.15 * a4)), int(124 * pulse * (0.85 + 0.15 * a4))
        cx, cy = W // 2, 1300
        col = (62, 64, 72) if done else (230, 33, 23)
        sh = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle([cx - bw // 2, cy - bh // 2 + 10, cx + bw // 2, cy + bh // 2 + 10], 60, fill=(0, 0, 0, int(140 * a4)))
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([cx - bw // 2, cy - bh // 2, cx + bw // 2, cy + bh // 2], 60, fill=col + (int(255 * a4),))
        lbl = 'SUBSCRIBED  ✓' if done else 'SUBSCRIBE KARO'
        f = fB if done else fT
        if done:
            lbl = 'SUBSCRIBED'
        tw = d.textlength(lbl, font=f)
        ty = cy - (f.size * (0.62 if f is fT else 0.66))
        d.text((cx - tw / 2 - (24 if done else 0), ty), lbl, font=f, fill=WHITE + (int(255 * a4),))
        if done:   # tick
            x0 = cx + tw / 2 - 4
            d.line([(x0, cy), (x0 + 18, cy + 18), (x0 + 50, cy - 18)], fill=WHITE, width=9)
        if 2.3 < t < 3.1:   # tap ripple
            k = (t - 2.3) / 0.8; tx, ty2 = cx + 150, cy + 40
            rr = 20 + 100 * k
            d.ellipse([tx - rr, ty2 - rr, tx + rr, ty2 + rr], outline=WHITE + (int(220 * (1 - k)),), width=6)
            d.ellipse([tx - 20, ty2 - 20, tx + 20, ty2 + 20], fill=WHITE + (int(230 * (1 - k)),))
    if a6 > 0:
        ctext(d, 1450, 'Roz ek nayi kahani', fB, GOLD + (int(255 * a6),))
        ctext(d, 1525, 'Sales + Motivation, Hindi mein', fS, WHITE + (int(255 * a6),))
    return cv2.cvtColor(np.asarray(im.convert('RGB')), cv2.COLOR_RGB2BGR)
