"""VP news posters (original design) - 1080x1350.
Run: python3 build.py  -> news_1.jpg ... news_5.jpg
"""
import math, random, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
F = lambda n: os.path.join(ROOT, "fonts", n)
W, H = 1080, 1350
NAVY = (7, 19, 48); DEEP = (3, 8, 22)
GOLD = (255, 190, 40); SAFF = (255, 122, 0); WHITE = (255, 255, 255); GREY = (170, 180, 200)

def font(name, size): return ImageFont.truetype(F(name), size)
def rupee_for(fnt):
    if "anton" in str(getattr(fnt, "path", "")):
        return font("anton-ext.ttf", fnt.size)
    return font("Poppins-Bold.ttf", int(fnt.size * 0.95))

def has_glyph(fnt, ch):
    try:
        return ch == " " or fnt.getmask(ch).getbbox() is not None
    except Exception:
        return False

def text_w(d, s, fnt):
    w = 0
    for ch in s:
        f = fnt if (ch != "₹") else rupee_for(fnt)
        w += d.textlength(ch, font=f)
    return w

def draw_run(d, xy, s, fnt, fill):
    x, y = xy
    for ch in s:
        f = fnt if ch != "₹" else rupee_for(fnt)
        dy = 0 if (ch != "₹" or "anton" in str(getattr(fnt, "path", ""))) else int(fnt.size * 0.02)
        d.text((x, y + dy), ch, font=f, fill=fill)
        x += d.textlength(ch, font=f)
    return x

def rich_lines(d, markup, fnt, maxw):
    """markup: words; *word* = gold highlight, _word_ = saffron. Returns list of lines of (word,color)."""
    toks = []
    for w in markup.split():
        col = WHITE
        if w.startswith("*") and w.endswith("*") or ("*" in w):
            col = GOLD; w = w.replace("*", "")
        elif w.startswith("_") and w.endswith("_"):
            col = SAFF; w = w.strip("_")
        toks.append((w, col))
    lines, cur, cw = [], [], 0
    sp = d.textlength(" ", font=fnt)
    for w, c in toks:
        ww = text_w(d, w, fnt)
        if cur and cw + sp + ww > maxw:
            lines.append(cur); cur, cw = [], 0
        cw += (sp if cur else 0) + ww; cur.append((w, c))
    if cur: lines.append(cur)
    return lines

def draw_rich(img, markup, fnt, y, maxw=960, lh=1.18, shadow=True):
    d = ImageDraw.Draw(img)
    lines = rich_lines(d, markup, fnt, maxw)
    sp = d.textlength(" ", font=fnt)
    for ln in lines:
        lw = sum(text_w(d, w, fnt) for w, _ in ln) + sp * (len(ln) - 1)
        x = (W - lw) / 2
        for w, c in ln:
            if shadow:
                draw_run(d, (x + 3, y + 4), w, fnt, (0, 0, 0))
            x = draw_run(d, (x, y), w, fnt, c) + sp
        y += int(fnt.size * lh)
    return y

def background():
    img = Image.new("RGB", (W, H), DEEP)
    px = img.load()
    for yy in range(H):
        t = yy / H
        for xx in range(0, W):
            r = math.hypot(xx - W * 0.5, yy - H * 0.62) / 900
            k = max(0, 1 - r)
            px[xx, yy] = (int(DEEP[0] + (NAVY[0] + 10 - DEEP[0]) * k), int(DEEP[1] + (NAVY[1] + 20 - DEEP[1]) * k), int(DEEP[2] + (NAVY[2] + 60 - DEEP[2]) * k))
    # subtle diagonal light streaks
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    for i in range(6):
        x0 = 120 + i * 190
        od.polygon([(x0, H), (x0 + 60, H), (x0 + 460, 300), (x0 + 430, 300)], fill=(255, 190, 40, 6))
    img = Image.alpha_composite(img.convert("RGBA"), ov)
    # grain
    random.seed(7)
    g = Image.effect_noise((W, H), 18).convert("L").point(lambda v: int((v - 128) * 0.25 + 128))
    img = Image.blend(img.convert("RGB"), Image.merge("RGB", (g, g, g)), 0.05)
    return img.convert("RGBA")

def logo_img(h):
    lg = Image.open(os.path.join(ROOT, "assets", "vp_logo.png")).convert("RGBA")
    lg = lg.crop((90, 0, 1047, 700))  # drop the cut "The"
    return lg.resize((int(lg.width * h / lg.height), h), Image.LANCZOS)

def header(img, tag):
    d = ImageDraw.Draw(img)
    lg = logo_img(118)
    img.alpha_composite(lg, (W - lg.width - 36, 22))
    d.text((44, 40), "THE MARKETING GURU", font=font("mont900.ttf", 30), fill=WHITE)
    d.text((44, 78), "@marketingguru_vp", font=font("mont600.ttf", 24), fill=GOLD)
    # tag pill
    tf = font("mont900.ttf", 24)
    tw = d.textlength(tag, font=tf)
    d.rounded_rectangle((44, 122, 44 + tw + 36, 162), radius=20, fill=SAFF)
    d.text((44 + 18, 127), tag, font=tf, fill=WHITE)

def footer(img, lesson, source):
    d = ImageDraw.Draw(img)
    y0 = H - 250
    # lesson strip
    d.rounded_rectangle((40, y0, W - 40, y0 + 148), radius=22, fill=(255, 190, 40))
    d.text((70, y0 + 14), "SALESMAN KA SABAK", font=font("mont900.ttf", 24), fill=NAVY)
    lf = font("mont800.ttf", 34)
    lines = rich_lines(d, lesson, lf, W - 140)
    y = y0 + 52
    for ln in lines[:2]:
        x = 70
        for w, c in ln:
            x = draw_run(d, (x, y), w, lf, NAVY if c == WHITE else (200, 40, 0)) + d.textlength(" ", font=lf)
        y += 42
    # bottom bar
    d.text((44, H - 84), "Source: " + source, font=font("mont600.ttf", 20), fill=GREY)
    cta = "SAVE KARO  •  TEAM KO BHEJO"
    cf = font("mont900.ttf", 24)
    d.text((W - 44 - d.textlength(cta, font=cf), H - 52), cta, font=cf, fill=GOLD)
    d.text((44, H - 52), "Follow @marketingguru_vp", font=font("mont800.ttf", 24), fill=WHITE)

def glow_card(img, box, color=GOLD, r=28, fill=(10, 28, 70, 235)):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    od.rounded_rectangle(box, radius=r, outline=color + (255,), width=10)
    ov = ov.filter(ImageFilter.GaussianBlur(14))
    img.alpha_composite(ov)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle(box, radius=r, fill=fill, outline=color, width=4)

def centered(d, s, fnt, y, fill, cx=W / 2):
    w = text_w(d, s, fnt)
    draw_run(d, (cx - w / 2, y), s, fnt, fill)

def arrow(d, x0, y0, x1, y1, col, w=14):
    d.line((x0, y0, x1, y1), fill=col, width=w)
    a = math.atan2(y1 - y0, x1 - x0)
    L = 38
    p1 = (x1 + L * 0.6 * math.cos(a), y1 + L * 0.6 * math.sin(a))
    p2 = (x1 - L * math.cos(a - 0.6), y1 - L * math.sin(a - 0.6))
    p3 = (x1 - L * math.cos(a + 0.6), y1 - L * math.sin(a + 0.6))
    d.polygon([p1, p2, p3], fill=col)

# ---------- visuals ----------
def vis_maezawa(img, y):
    glow_card(img, (70, y, W - 70, y + 470))
    d = ImageDraw.Draw(img)
    # 1000 people dots: 40 x 25
    cols, rows = 40, 25
    x0, y1 = 120, y + 40
    sx, sy = (W - 240) / (cols - 1), 11.5
    for r in range(rows):
        for c in range(cols):
            cx, cy = x0 + c * sx, y1 + r * sy
            d.ellipse((cx - 4, cy - 4, cx + 4, cy + 4), fill=GOLD if (r * cols + c) % 37 else SAFF)
    centered(d, "1,000 LOG  ×  10 LAKH YEN", font("anton.ttf", 66), y + 330, WHITE)
    centered(d, "har ek ko lagbhag ₹6.4 lakh  |  kul lagbhag ₹64 crore", font("mont800.ttf", 28), y + 418, GOLD)

def vis_katkar(img, y):
    d = ImageDraw.Draw(img)
    glow_card(img, (70, y, 470, y + 330), color=(150, 160, 185), fill=(25, 32, 55, 240))
    glow_card(img, (600, y - 20, W - 70, y + 350), color=GOLD)
    d = ImageDraw.Draw(img)
    centered(d, "PEHLI NAUKRI", font("mont900.ttf", 28), y + 34, GREY, cx=270)
    centered(d, "₹400", font("anton.ttf", 130), y + 80, WHITE, cx=270)
    centered(d, "mahina", font("mont800.ttf", 30), y + 250, GREY, cx=270)
    centered(d, "2016 IPO", font("mont900.ttf", 30), y + 14, GOLD, cx=805)
    centered(d, "₹451", font("anton.ttf", 150), y + 60, GOLD, cx=805)
    centered(d, "CRORE", font("anton.ttf", 70), y + 250, WHITE, cx=805)
    arrow(d, 482, y + 165, 572, y + 165, SAFF)
    # timeline
    ty = y + 410
    steps = ["Calculator repair", "Apni dukaan", "Quick Heal", "IPO"]
    d.line((150, ty, W - 150, ty), fill=GOLD, width=6)
    for i, s in enumerate(steps):
        cx = 150 + i * (W - 300) / 3
        d.ellipse((cx - 16, ty - 16, cx + 16, ty + 16), fill=SAFF if i == 3 else GOLD)
        centered(d, s, font("mont800.ttf", 25), ty + 28, WHITE, cx=cx)

def vis_donut(img, y):
    d = ImageDraw.Draw(img)
    # box
    bx0, by0, bx1, by1 = 150, y + 40, 640, y + 420
    d.polygon([(bx0, by0 + 70), (bx1, by0 + 70), (bx1 - 30, by0), (bx0 + 30, by0)], fill=(245, 240, 230))  # lid
    d.rectangle((bx0, by0 + 70, bx1, by1), fill=(250, 248, 242))
    d.rectangle((bx0 + 14, by0 + 84, bx1 - 14, by1 - 14), fill=(236, 226, 205))
    for i, (cx, cy) in enumerate([(275, y + 210), (515, y + 210), (275, y + 340), (515, y + 340)]):
        d.ellipse((cx - 85, cy - 55, cx + 85, cy + 55), fill=(214, 140, 60))
        d.ellipse((cx - 72, cy - 46, cx + 72, cy + 42), fill=(232, 166, 82))
        d.ellipse((cx - 20, cy - 14, cx + 20, cy + 12), fill=(170, 30, 50) if i % 2 == 0 else (250, 210, 60))
    # resume paper tucked
    paper = Image.new("RGBA", (230, 300), (255, 255, 255, 255)); pd = ImageDraw.Draw(paper)
    pd.rectangle((0, 0, 229, 299), outline=(200, 200, 200), width=3)
    pd.text((22, 20), "RESUME", font=font("mont900.ttf", 34), fill=NAVY)
    for k in range(8):
        pd.rectangle((22, 80 + k * 24, 22 + (180 if k % 3 else 120), 90 + k * 24), fill=(190, 198, 215))
    paper = paper.rotate(-12, expand=True, resample=Image.BICUBIC)
    img.alpha_composite(paper, (560, y + 10))
    d = ImageDraw.Draw(img)
    # stats
    centered(d, "40", font("anton.ttf", 120), y + 70, GOLD, cx=905)
    centered(d, "DABBE", font("mont900.ttf", 30), y + 210, WHITE, cx=905)
    arrow(d, 905, y + 255, 905, y + 300, SAFF, w=10)
    centered(d, "10", font("anton.ttf", 120), y + 310, GOLD, cx=905)
    centered(d, "INTERVIEW", font("mont900.ttf", 30), y + 450, WHITE, cx=905)

def vis_student(img, y):
    glow_card(img, (70, y, 525, y + 400), color=(110, 170, 255))
    glow_card(img, (555, y, W - 70, y + 400), color=SAFF)
    d = ImageDraw.Draw(img)
    # book icon
    cx = 297
    d.polygon([(cx - 120, y + 70), (cx - 5, y + 95), (cx - 5, y + 215), (cx - 120, y + 190)], fill=WHITE)
    d.polygon([(cx + 120, y + 70), (cx + 5, y + 95), (cx + 5, y + 215), (cx + 120, y + 190)], fill=(220, 230, 255))
    for k in range(4):
        d.line((cx - 100, y + 105 + k * 22, cx - 25, y + 120 + k * 22), fill=(120, 140, 190), width=4)
        d.line((cx + 25, y + 120 + k * 22, cx + 100, y + 105 + k * 22), fill=(120, 140, 190), width=4)
    centered(d, "MON – SAT", font("anton.ttf", 64), y + 245, WHITE, cx=cx)
    centered(d, "COLLEGE", font("mont900.ttf", 34), y + 330, (150, 195, 255), cx=cx)
    # scooter icon
    cx = 782
    d.ellipse((cx - 130, y + 160, cx - 60, y + 230), outline=WHITE, width=12)
    d.ellipse((cx + 50, y + 160, cx + 120, y + 230), outline=WHITE, width=12)
    d.polygon([(cx - 70, y + 190), (cx + 70, y + 190), (cx + 40, y + 140), (cx - 40, y + 150)], fill=WHITE)
    d.rectangle((cx - 120, y + 70, cx - 20, y + 150), fill=SAFF)
    d.rectangle((cx - 112, y + 78, cx - 28, y + 92), fill=(255, 190, 120))
    d.line((cx + 40, y + 140, cx + 75, y + 70), fill=WHITE, width=10)
    d.line((cx + 55, y + 70, cx + 100, y + 70), fill=WHITE, width=10)
    centered(d, "SUNDAY", font("anton.ttf", 64), y + 245, WHITE, cx=cx)
    centered(d, "DELIVERY", font("mont900.ttf", 34), y + 330, SAFF, cx=cx)

def vis_chennai(img, y):
    glow_card(img, (70, y, W - 70, y + 420))
    d = ImageDraw.Draw(img)
    # bottle
    bx = 270
    d.rounded_rectangle((bx - 55, y + 110, bx + 55, y + 330), radius=30, fill=(120, 200, 255))
    d.rectangle((bx - 25, y + 70, bx + 25, y + 112), fill=(120, 200, 255))
    d.rectangle((bx - 30, y + 50, bx + 30, y + 75), fill=(30, 110, 220))
    d.rectangle((bx - 55, y + 180, bx + 55, y + 240), fill=(255, 255, 255))
    centered(d, "1 BOTTLE", font("anton.ttf", 56), y + 345, WHITE, cx=bx)
    arrow(d, 400, y + 210, 660, y + 210, GOLD, w=18)
    centered(d, "MACHINE", font("mont900.ttf", 28), y + 150, GOLD, cx=530)
    # cloth bag
    gx = 810
    d.arc((gx - 70, y + 50, gx + 70, y + 190), 180, 360, fill=(240, 225, 190), width=16)
    d.polygon([(gx - 115, y + 120), (gx + 115, y + 120), (gx + 135, y + 330), (gx - 135, y + 330)], fill=(240, 225, 190))
    centered(d, "THAILA", font("anton.ttf", 56), y + 200, (60, 120, 60), cx=gx)
    centered(d, "1 CLOTH BAG", font("anton.ttf", 56), y + 345, WHITE, cx=gx)

POSTS = [
    dict(tag="EXPERIMENT", vis=vis_maezawa, vh=470, hs=56,
         head="Ek *Japanese* *billionaire* ne *1,000* anjaan logon ko *₹64* *crore* baant diye... sirf ye jaanne ke liye ki kya _paisa_ _khushi_ _khareed_ _sakta_ _hai?_",
         lesson="Paisa motivate karta hai. Team ko *jodta* *hai* *purpose.*",
         source="NBC News, Business Today (Jan 2020) – Yusaku Maezawa"),
    dict(tag="FOUNDER STORY", vis=vis_katkar, vh=480, hs=58,
         head="*9th* *fail.* Calculator repair ki naukri, *₹400* *mahina.* Phir khadi kar di _₹451_ _crore_ _IPO_ wali company.",
         lesson="Degree nahi, *skill* *+* *customer* *ka* *bharosa* business banata hai.",
         source="YourStory, Business Standard – Kailash Katkar, Quick Heal (IPO Feb 2016)"),
    dict(tag="JOB HACK", vis=vis_donut, vh=490, hs=56,
         head="Delivery boy ban kar *40* *companies* mein *donut* ke dabbe ke andar apna *resume* bheja... aur mile _10_ _interview._",
         lesson="Doctor ke cabin tak pahunchna hai? Pehle *alag* *dikhna* *seekho.*",
         source="ABC7 News (Oct 2016) – Lukas Yla, San Francisco"),
    dict(tag="ASLI HERO", vis=vis_student, vh=400, hs=56,
         head="Hafte bhar *college.* *Sunday* ko *delivery.* Pita ke jaane ke baad ye student _parivaar_ aur _padhai_ dono sambhal raha hai.",
         lesson="Bahaane sabke paas hain. Kuch log *zimmedaari* *chunte* *hain.*",
         source="Business Today (May 2026) – Bhubaneswar, Odisha"),
    dict(tag="SMART IDEA", vis=vis_chennai, vh=420, hs=60,
         head="Kya idea hai! *Plastic* *bottle* daalo, _kapde_ _ka_ _thaila_ lo. *Chennai* ki *Marina* *Beach* par lagi hain aisi machines.",
         lesson="Badle mein kuch do, *customer* *ki* *aadat* *khud* *badlegi.*",
         source="Curly Tales – reverse vending machines, Marina Beach, Chennai"),
]

def build(i, p):
    img = background()
    header(img, p["tag"])
    y = draw_rich(img, p["head"], font("mont900.ttf", p["hs"]), 205)
    top, bot = y + 20, H - 250 - 20
    p["vis"](img, int(top + max(0, (bot - top - p["vh"]) / 2)))
    footer(img, p["lesson"], p["source"])
    out = os.path.join(HERE, f"news_{i}.jpg")
    img.convert("RGB").save(out, quality=92)
    return out, y

if __name__ == "__main__":
    for i, p in enumerate(POSTS, 1):
        print(build(i, p))
