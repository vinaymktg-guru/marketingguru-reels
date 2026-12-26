#!/usr/bin/env python3
"""Founder Story card for @marketingguru_vp (1080x1350, IG + FB feed).

Look: photo on top (~62%), fading into navy; handle; headline in gold bands
(navy text) + white lines; optional body with gold key words; attribution
bottom-right; VP logo top-left; small photo credit line at the very bottom.

Usage:  python3 tools/founder_card.py posts/founder-stories/<week>/<slug>.json
Spec JSON:
{
  "photo": "path/to/licensed_photo.jpg",      # supplied by Vinay (Drive), never from the web
  "photo_focus": 0.35,                          # 0 = keep top of photo, 1 = keep bottom
  "headline": [["\"Customer ki baat", "band"], ["suno, wahi product", "band"], ["bana dega.\"", "plain"]],
  "body": "Optional line. Wrap **key words** in double stars for gold.",
  "who": "Ritesh Agarwal,", "role": "Founder of OYO",
  "credit": "Photo: Wikimedia Commons, CC BY-SA 4.0, <author>",
  "out": "posts/founder-stories/<week>/<slug>.jpg"
}
"""
import json, sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1350
NAVY = (11, 31, 58)
GOLD = (232, 182, 64)
WHITE = (255, 255, 255)
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOLD = os.path.join(ROOT, "fonts", "Poppins-Bold.ttf")
MED = os.path.join(ROOT, "fonts", "Poppins-Medium.ttf")
LOGO = os.path.join(ROOT, "assets", "vp_logo.png")


def font(path, size):
    return ImageFont.truetype(path, size)


def cover_crop(img, w, h, focus):
    s = max(w / img.width, h / img.height)
    img = img.resize((round(img.width * s), round(img.height * s)), Image.LANCZOS)
    x = (img.width - w) // 2
    y = round((img.height - h) * focus)
    return img.crop((x, y, x + w, y + h))


def fit_size(draw, lines, path, start, max_w):
    size = start
    while size > 40:
        f = font(path, size)
        if all(draw.textlength(t, font=f) <= max_w for t, _ in lines):
            return f
        size -= 2
    return font(path, size)


def rich_wrap(draw, text, f, max_w):
    """Split text into lines of (word, is_gold) honouring **gold** markers."""
    words, gold = [], False
    for tok in text.split(" "):
        g = gold or tok.startswith("**")
        clean = tok.replace("**", "")
        if tok.startswith("**"):
            gold = True
        if tok.endswith("**") or tok.endswith("**,") or tok.endswith("**."):
            words.append((clean, True)); gold = False; continue
        words.append((clean, g))
    lines, cur = [], []
    for w in words:
        test = " ".join(x for x, _ in cur + [w])
        if cur and draw.textlength(test, font=f) > max_w:
            lines.append(cur); cur = [w]
        else:
            cur.append(w)
    if cur:
        lines.append(cur)
    return lines


def build(spec):
    canvas = Image.new("RGB", (W, H), NAVY)
    photo_h = int(H * 0.64)
    ph = Image.open(spec["photo"]).convert("RGB")
    ph = cover_crop(ph, W, photo_h, spec.get("photo_focus", 0.3))
    canvas.paste(ph, (0, 0))
    # fade photo into navy
    fade = Image.new("L", (W, photo_h), 0)
    fd = ImageDraw.Draw(fade)
    start = int(photo_h * 0.62)
    for y in range(start, photo_h):
        fd.line([(0, y), (W, y)], fill=int(255 * ((y - start) / (photo_h - start)) ** 1.3))
    canvas.paste(Image.new("RGB", (W, photo_h), NAVY), (0, 0), fade)

    d = ImageDraw.Draw(canvas)
    # logo top-left on a navy patch
    logo = Image.open(LOGO).convert("RGBA")
    lw = 170
    logo = logo.resize((lw, round(logo.height * lw / logo.width)), Image.LANCZOS)
    patch = Image.new("RGBA", (lw + 28, logo.height + 22), (0, 0, 0, 0))
    ImageDraw.Draw(patch).rounded_rectangle([0, 0, patch.width - 1, patch.height - 1], radius=18, fill=NAVY + (215,))
    canvas.paste(patch, (26, 26), patch)
    canvas.paste(logo, (40, 37), logo)

    lines = spec["headline"]
    f = fit_size(d, lines, BOLD, 66, W - 140)
    lh = f.size + 30
    bf = font(BOLD, 32)
    body = rich_wrap(d, spec["body"], bf, W - 150) if spec.get("body") else []
    has_who = bool(spec.get("who"))
    # measure, then anchor the block so it ends above the attribution + credit
    block = 58 + len(lines) * (lh + 4) + (8 + len(body) * 46 if body else 0)
    bottom = H - (150 if has_who else 70)
    y = min(photo_h - 70, bottom - block)
    hf = font(MED, 32)
    handle = "@marketingguru_vp"
    d.text(((W - d.textlength(handle, font=hf)) / 2, y), handle, font=hf, fill=WHITE)
    y += 58
    for text, kind in lines:
        tw = d.textlength(text, font=f)
        x = (W - tw) / 2
        if kind == "band":
            d.rounded_rectangle([x - 22, y - 4, x + tw + 22, y + lh - 10], radius=6, fill=GOLD)
            d.text((x, y + 2), text, font=f, fill=NAVY)
        else:
            d.text((x, y + 2), text, font=f, fill=WHITE)
        y += lh + 4
    if body:
        y += 8
        for line in body:
            full = " ".join(w for w, _ in line)
            x = (W - d.textlength(full, font=bf)) / 2
            for w, g in line:
                d.text((x, y), w, font=bf, fill=GOLD if g else WHITE)
                x += d.textlength(w + " ", font=bf)
            y += 46
    if has_who:
        wf, rf = font(BOLD, 32), font(BOLD, 30)
        wy = H - 140
        who = "- " + spec["who"]
        d.text((W - 80 - d.textlength(who, font=wf), wy), who, font=wf, fill=WHITE)
        if spec.get("role"):
            d.text((W - 80 - d.textlength(spec["role"], font=rf), wy + 42), spec["role"], font=rf, fill=GOLD)

    # category tag (top-right) and trust chip / swipe hint
    if spec.get("tag"):
        tf = font(BOLD, 26)
        tw = d.textlength(spec["tag"], font=tf)
        d.rounded_rectangle([W - 60 - tw - 36, 40, W - 60, 92], radius=26, fill=GOLD)
        d.text((W - 60 - tw - 18, 49), spec["tag"], font=tf, fill=NAVY)
    if spec.get("slides"):
        sf = font(BOLD, 28)
        cf2 = font(BOLD, 24)
        cw = d.textlength("SOURCE CHECKED", font=cf2)
        d.rounded_rectangle([70, H - 142, 70 + cw + 76, H - 96], radius=23, outline=GOLD, width=3)
        d.line([(88, H - 120), (97, H - 110), (114, H - 131)], fill=GOLD, width=5)
        d.text((126, H - 134), "SOURCE CHECKED", font=cf2, fill=GOLD)
        d.text((80, H - 84), "Swipe karo  >>", font=sf, fill=WHITE)

    cf = font(MED, 20)
    credit = spec.get("credit", "")
    if credit:
        d.text(((W - d.textlength(credit, font=cf)) / 2, H - 36), credit, font=cf, fill=(170, 180, 200))

    return canvas, f.size


def circle_photo(path, focus, size):
    ph = Image.open(path).convert("RGB")
    ph = cover_crop(ph, size, size, focus)
    m = Image.new("L", (size, size), 0)
    ImageDraw.Draw(m).ellipse([0, 0, size - 1, size - 1], fill=255)
    return ph, m


def inner_slide(spec, sl, n, total):
    c = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(c)
    # thin gold frame line on top
    d.rectangle([0, 0, W, 10], fill=GOLD)
    ph, m = circle_photo(spec["photo"], spec.get("photo_focus", 0.3), 150)
    d.ellipse([66, 76, 224, 234], fill=GOLD)
    c.paste(ph, (70, 80), m)
    d.text((250, 105), spec.get("who", "").rstrip(","), font=font(BOLD, 38), fill=WHITE)
    d.text((250, 158), spec.get("role", ""), font=font(MED, 30), fill=GOLD)
    y = 340
    kf = font(BOLD, 34)
    d.text((80, y), sl.get("kicker", "").upper(), font=kf, fill=GOLD)
    y += 60
    tf = font(BOLD, 76)
    for line in rich_wrap(d, sl.get("title", ""), tf, W - 160):
        x = 80
        for w, g in line:
            d.text((x, y), w, font=tf, fill=GOLD if g else WHITE)
            x += d.textlength(w + " ", font=tf)
        y += 94
    y += 30
    d.rectangle([80, y, 200, y + 6], fill=GOLD)
    y += 50
    bf = font(MED, 46)
    for para in sl.get("body", "").split("\n"):
        for line in rich_wrap(d, para, bf, W - 160):
            x = 80
            for w, g in line:
                d.text((x, y), w, font=font(BOLD, 46) if g else bf, fill=GOLD if g else WHITE)
                x += d.textlength(w + " ", font=font(BOLD, 46) if g else bf)
            y += 66
        y += 34
    foot(c, d, n, total)
    return c


def cta_slide(spec, n, total):
    c = Image.new("RGB", (W, H), GOLD)
    d = ImageDraw.Draw(c)
    # paper-plane (send) icon
    cx, cy = W // 2, 300
    d.polygon([(cx - 120, cy + 10), (cx + 130, cy - 90), (cx + 40, cy + 110), (cx + 5, cy + 40)], fill=NAVY)
    d.polygon([(cx + 5, cy + 40), (cx + 130, cy - 90), (cx - 10, cy + 100)], fill=(30, 60, 100))
    y = 500
    tf = font(BOLD, 66)
    for line in rich_wrap(d, spec.get("cta", "Ye post us dost ko bhejo jise aaj iski zaroorat hai."), tf, W - 160):
        full = " ".join(w for w, _ in line)
        d.text(((W - d.textlength(full, font=tf)) / 2, y), full, font=tf, fill=NAVY)
        y += 84
    y += 50
    q = spec.get("question", "")
    if q:
        qf = font(MED, 40)
        for line in rich_wrap(d, q, qf, W - 200):
            full = " ".join(w for w, _ in line)
            d.text(((W - d.textlength(full, font=qf)) / 2, y), full, font=qf, fill=NAVY)
            y += 56
    sf = font(MED, 26)
    src = spec.get("source", "")
    if src:
        sl = rich_wrap(d, src, sf, W - 200)
        sy = H - 220 - 36 * len(sl)
        for line in sl:
            full = " ".join(w for w, _ in line)
            d.text(((W - d.textlength(full, font=sf)) / 2, sy), full, font=sf, fill=NAVY)
            sy += 36
    ff = font(BOLD, 40)
    t = "Follow @marketingguru_vp"
    d.rounded_rectangle([(W - d.textlength(t, font=ff)) / 2 - 40, H - 190, (W + d.textlength(t, font=ff)) / 2 + 40, H - 110], radius=40, fill=NAVY)
    d.text(((W - d.textlength(t, font=ff)) / 2, H - 175), t, font=ff, fill=GOLD)
    return c


def foot(c, d, n, total):
    logo = Image.open(LOGO).convert("RGBA")
    lw = 110
    logo = logo.resize((lw, round(logo.height * lw / logo.width)), Image.LANCZOS)
    c.paste(logo, (W - lw - 60, H - logo.height - 50), logo)
    d.text((80, H - 92), "@marketingguru_vp", font=font(MED, 28), fill=(190, 200, 215))
    pg = f"{n}/{total}"
    pf = font(BOLD, 28)
    d.text(((W - d.textlength(pg, font=pf)) / 2, H - 92), pg, font=pf, fill=GOLD)


def build_all(spec):
    cover, fs = build(spec)
    outs = []
    base = spec["out"]
    os.makedirs(os.path.dirname(base) or ".", exist_ok=True)
    slides = spec.get("slides")
    if not slides:
        cover.save(base, "JPEG", quality=92); print("wrote", base, "headline font", fs); return
    total = len(slides) + 2
    pages = [cover] + [inner_slide(spec, sl, i + 2, total) for i, sl in enumerate(slides)] + [cta_slide(spec, total, total)]
    stem = base[:-4] if base.endswith(".jpg") else base
    for i, pg in enumerate(pages, 1):
        o = f"{stem}_{i}.jpg"; pg.save(o, "JPEG", quality=92); outs.append(o)
    print("wrote", *outs, "headline font", fs)


if __name__ == "__main__":
    build_all(json.load(open(sys.argv[1])))
