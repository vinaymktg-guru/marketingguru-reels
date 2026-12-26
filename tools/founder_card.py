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

    cf = font(MED, 20)
    credit = spec.get("credit", "")
    if credit:
        d.text(((W - d.textlength(credit, font=cf)) / 2, H - 36), credit, font=cf, fill=(170, 180, 200))

    out = spec["out"]
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    canvas.save(out, "JPEG", quality=92)
    print("wrote", out, "headline font", f.size)


if __name__ == "__main__":
    build(json.load(open(sys.argv[1])))
