import os, random
from PIL import Image, ImageDraw, ImageFilter, ImageOps, ImageEnhance
import style_d as S

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = S.W, S.H

def studio_bg(seed=0):
    """Dark navy studio: spotlight behind the figure + faint gold bokeh."""
    bg = Image.new('RGB', (W, H), (5, 8, 18))
    glow = Image.new('L', (W, H), 0)
    ImageDraw.Draw(glow).ellipse((-180, 120, 760, 1180), fill=95)
    glow = glow.filter(ImageFilter.GaussianBlur(170))
    bg = Image.composite(Image.new('RGB', (W, H), (52, 60, 82)), bg, glow)
    rnd = random.Random(seed)
    bk = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(bk)
    for _ in range(14):
        x, y, r = rnd.randint(0, 520), rnd.randint(80, 700), rnd.randint(10, 34)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(214, 166, 62, rnd.randint(18, 45)))
    bk = bk.filter(ImageFilter.GaussianBlur(7))
    out = bg.convert('RGBA'); out.alpha_composite(bk)
    return out.convert('RGB')

def compose(cut_path, seed=0, cx=300, max_w=640, hfrac=0.86):
    fig = Image.open(cut_path).convert('RGBA')
    a = fig.getchannel('A')
    g = ImageOps.grayscale(fig.convert('RGB'))
    g = ImageOps.autocontrast(g, cutoff=1)
    g = ImageEnhance.Contrast(g).enhance(1.15)
    fig = Image.merge('RGBA', (g, g, g, a))
    sc = min(H * hfrac / fig.height, max_w / fig.width)
    fig = fig.resize((int(fig.width * sc), int(fig.height * sc)), Image.LANCZOS)
    bg = studio_bg(seed).convert('RGBA')
    # soft rim glow
    P = 50
    am = Image.new('L', (fig.width + 2 * P, fig.height + 2 * P), 0); am.paste(fig.getchannel('A'), (P, P))
    rim = Image.new('RGBA', am.size, (214, 166, 62, 0))
    rim.putalpha(am.filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * 0.35)))
    x = max(0, cx - fig.width // 2); y = H - fig.height
    bg.alpha_composite(rim, (x - P, y - P)) if x >= P else bg.paste(rim, (x - P, y - P), rim)
    bg.alpha_composite(fig, (x, y))
    return bg.convert('RGB')

_orig = S.prep_photo
def prep(p):
    if isinstance(p, tuple):
        return compose(*p)
    return _orig(p)
S.prep_photo = prep

def C(n, **kw):
    return (os.path.join(HERE, 'cut', n + '.png'),) + tuple(kw.get(k, d) for k, d in (('seed', 0), ('cx', 300), ('max_w', 640), ('hfrac', 0.86)))

POSTS = {
 'restart': [
  (C('saffron_close', cx=215, max_w=720, hfrac=0.7), [('m', 'PICHHLA MAHINA'), ('l-hl', 'KHARAB GAYA?'), ('div', ''), ('m', 'KOI BAAT NAHI.'), ('xl-a', '1 TARIKH'), ('m', 'PHIR SE AATI HAI.')]),
  (C('side_close', cx=250, max_w=660, hfrac=0.95), [('m', 'TARGET MISS HUA.'), ('m', 'MANAGER KA CALL AAYA.'), ('div', ''), ('l-hl', 'SAB KUCH'), ('m', 'GALAT LAG RAHA HAI.'), ('div', ''), ('s', 'AISA HAR SALESMAN KE'), ('s', 'SAATH HOTA HAI. MERE BHI.')]),
  (C('lean_up', cx=290, max_w=720, hfrac=0.94), [('m', '25 SAAL FIELD MEIN'), ('m', 'EK BAAT SEEKHI:'), ('div', ''), ('m', 'TARGET MISS'), ('l-hl', 'HAAR NAHI HAI.'), ('div', ''), ('s', 'HAAR TAB HAI JAB AAP'), ('l-a', 'AGLE DIN'), ('s', 'BAG UTHANA CHHOD DO.')]),
  (C('reading', cx=270, max_w=600, hfrac=0.95), [('m', 'TO KYA KARO?'), ('div', ''), ('xl-a', '1.'), ('l-hl', 'ROYO MAT, GINO.'), ('s', 'KAUN SE 5 CUSTOMER'), ('s', 'CHHOOT GAYE?'), ('m-a', 'NAAM LIKHO.')]),
  (C('arms_crossed', cx=280, max_w=680, hfrac=0.94), [('xl-a', '2.'), ('m', 'PEHLE HAFTE'), ('l-hl', 'DOUBLE CALLS.'), ('div', ''), ('s', 'JO PICHHLE MAHINE'), ('s', 'NAHI MILE,'), ('m-a', 'UNSE PEHLE MILO.')]),
  (C('stage_mic', cx=270, max_w=640, hfrac=0.9), [('xl-a', '3.'), ('m', 'MANAGER SE'), ('l-hl', 'PLAN LEKAR MILO,'), ('m', 'BAHANA LEKAR NAHI.'), ('div', ''), ('s', 'PLAN WALE KO'), ('m-a', 'SUPPORT MILTA HAI.')]),
  (C('grey_smile', cx=300, max_w=760, hfrac=0.82), [('m', 'CHAHE AAP'), ('m-a', 'MR, ASM YA RSM HO...'), ('div', ''), ('m', 'KAL SE PHIR'), ('l-hl', 'SHURU KARO.'), ('div', ''), ('m', 'ZERO SE NAHI.'), ('l-hl', 'EXPERIENCE SE.'), ('sign', 'Vinay Pandey')]),
 ],
 'leader': [
  (C('stage_mic', cx=270, max_w=640, hfrac=0.9), [('m', 'MANAGER KEHTA HAI'), ('l-hl', 'TARGET DO.'), ('div', ''), ('m', 'LEADER KEHTA HAI'), ('xl-a', 'CHALO,'), ('l-a', 'SAATH CHALTE HAIN.')]),
  (C('dark_suit', cx=260, max_w=560, hfrac=0.95), [('m', '25 SAAL MEIN'), ('m', 'DONO KE SAATH'), ('m', 'KAAM KIYA.'), ('div', ''), ('s', 'FARAK SIRF EK HAI:'), ('l-hl', 'TEAM KISKE LIYE'), ('m-a', 'JAAN LAGATI HAI.')]),
  (C('lean_cam', cx=290, max_w=720, hfrac=0.94), [('xl-a', '1.'), ('m', 'MANAGER GALTI PE'), ('m', 'SAWAAL KARTA HAI.'), ('div', ''), ('m', 'LEADER GALTI SE'), ('l-hl', 'SIKHATA HAI.')]),
  (C('finger_lips', cx=300, max_w=600, hfrac=0.7), [('xl-a', '2.'), ('m', 'MANAGER'), ('m', 'PEHLE BOLTA HAI.'), ('div', ''), ('m', 'LEADER'), ('l-hl', 'PEHLE SUNTA HAI.')]),
  (C('sitting', cx=280, max_w=660, hfrac=0.92), [('xl-a', '3.'), ('m', 'MANAGER OFFICE SE'), ('m', 'REPORT MAANGTA HAI.'), ('div', ''), ('m', 'LEADER'), ('l-hl', 'FIELD MEIN'), ('m-a', 'SAATH CHALTA HAI.')]),
  (C('grey_full', cx=270, max_w=600, hfrac=0.95), [('xl-a', '4.'), ('m', 'MANAGER CREDIT'), ('m', 'KHUD LETA HAI.'), ('div', ''), ('m', 'LEADER CREDIT'), ('l-hl', 'TEAM KO DETA HAI.')]),
  (C('saffron_close', cx=215, max_w=720, hfrac=0.7), [('m', 'AAP KAUN HO?'), ('div', ''), ('s', 'TITLE AAPKO'), ('l-hl', 'MANAGER BANATA HAI.'), ('s', 'AAPKA KAAM AAPKO'), ('xl-a', 'LEADER.'), ('sign', 'Vinay Pandey')]),
 ],
}

if __name__ == '__main__':
    for name, slides in POSTS.items():
        od = os.path.join(HERE, 'posts', name); os.makedirs(od, exist_ok=True)
        for i, (photo, lines) in enumerate(slides, 1):
            S.render(lines, photo, 'gold', i, len(slides), os.path.join(od, f'{name}_{i:02d}.jpg'), seed=i * 7)
        ims = [Image.open(os.path.join(od, f'{name}_{i:02d}.jpg')).resize((360, 450)) for i in range(1, len(slides) + 1)]
        sh = Image.new('RGB', (370 * len(ims), 450), 'white')
        for i, im in enumerate(ims): sh.paste(im, (i * 370, 0))
        sh.save(os.path.join(HERE, 'posts', f'{name}_sheet.jpg'))
    print('done')
