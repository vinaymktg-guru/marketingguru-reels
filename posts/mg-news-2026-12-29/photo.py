"""Photo version of the VP news posters.
Usage: python3 photo.py <post_no 1-5> <photo_path> [label]
Photo fills the page; headline on a dark fade at top; sabak strip at bottom.
"""
import sys, os
from PIL import Image, ImageDraw, ImageFilter
import build as B

def cover(im, w, h, focus_y=0.5):
    s = max(w / im.width, h / im.height)
    im = im.resize((int(im.width * s + 1), int(im.height * s + 1)), Image.LANCZOS)
    x = (im.width - w) // 2
    y = int((im.height - h) * focus_y)
    return im.crop((x, y, x + w, y + h))

def fade(h_top, h_bot):
    m = Image.new("L", (B.W, B.H), 0); px = m.load()
    for y in range(B.H):
        a = 0
        if y < h_top:
            a = 255 if y < h_top * 0.55 else int(255 * (1 - (y - h_top * 0.55) / (h_top * 0.45)))
        elif y > B.H - h_bot:
            a = int(235 * min(1, (y - (B.H - h_bot)) / (h_bot * 0.55)))
        for x in range(B.W):
            px[x, y] = a
    return m

def build_photo(i, photo, label="", out=None):
    p = B.POSTS[i - 1]
    img = Image.new("RGBA", (B.W, B.H), B.DEEP + (255,))
    ph = cover(Image.open(photo).convert("RGB"), B.W, B.H - 240, focus_y=0.3)
    img.paste(ph, (0, 240))
    dark = Image.new("RGBA", (B.W, B.H), (3, 8, 22, 255))
    img = Image.composite(dark, img, fade(600, 420))
    B.header(img, p["tag"])
    B.draw_rich(img, p["head"], B.font("mont900.ttf", p["hs"]), 205)
    B.footer(img, p["lesson"], p["source"])
    if label:
        d = ImageDraw.Draw(img)
        d.text((B.W - 44 - d.textlength(label, font=B.font("mont600.ttf", 20)), B.H - 300), label,
               font=B.font("mont600.ttf", 20), fill=(220, 225, 235))
    out = out or os.path.join(B.HERE, f"news_{i}_photo.jpg")
    img.convert("RGB").save(out, quality=92)
    return out

if __name__ == "__main__":
    print(build_photo(int(sys.argv[1]), sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else ""))
