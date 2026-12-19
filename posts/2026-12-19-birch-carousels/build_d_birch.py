import sys, os
sys.path.insert(0,'/home/claude/marketingguru-reels/tools/style_d')
import numpy as np
from PIL import Image
from scipy import ndimage as nd
import style_d as S, build_d as B
from PIL import ImageOps, ImageEnhance, ImageFilter
def compose(cut_path, seed=0, cx=300, max_w=600, hfrac=0.86):
    # PHOTO PLACEMENT RULE: whole figure inside the slide (x >= 20, right edge <= 640), bottom edge hidden at the slide bottom
    fig = Image.open(cut_path).convert('RGBA'); a = fig.getchannel('A')
    g = ImageEnhance.Contrast(ImageOps.autocontrast(ImageOps.grayscale(fig.convert('RGB')), cutoff=1)).enhance(1.15)
    fig = Image.merge('RGBA', (g, g, g, a))
    sc = min(S.H * hfrac / fig.height, max_w / fig.width)
    fig = fig.resize((int(fig.width * sc), int(fig.height * sc)), Image.LANCZOS)
    bg = B.studio_bg(seed).convert('RGBA')
    x = max(20, min(cx - fig.width // 2, 640 - fig.width)); y = S.H - fig.height
    P = 50; am = Image.new('L', (fig.width + 2 * P, fig.height + 2 * P), 0); am.paste(fig.getchannel('A'), (P, P))
    rim = Image.new('RGBA', am.size, (214, 166, 62, 0)); rim.putalpha(am.filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * 0.35)))
    bg.paste(rim, (x - P, y - P), rim); bg.alpha_composite(fig, (x, y))
    return bg.convert('RGB')
B.compose = compose
# clean cut 3 (drop the chair), then upper-body crops
c3=Image.open('cut_3.png'); c3=c3.crop((0,0,600,c3.height)); a=np.array(c3)
lab,k=nd.label(a[...,3]>0); sz=nd.sum(a[...,3]>0,lab,range(1,k+1)); a[...,3]=np.where(lab==(np.argmax(sz)+1),a[...,3],0)
ys,xs=np.where(a[...,3]>0); Image.fromarray(a[ys.min():ys.max()+1,xs.min():xs.max()+1]).save('cut_3c.png')
def up(n,frac,name):
    c=Image.open(n); c.crop((0,0,c.width,int(c.height*frac))).save(name); return os.path.abspath(name)
U={'c4f':os.path.abspath('cut_4.png'),'c5m':up('cut_5.png',0.62,'u5m.png'),'c3m':up('cut_3c.png',0.62,'u3m.png'),'c5w':up('cut_5.png',0.52,'u5w.png'),'c5k':up('cut_5.png',0.72,'u5k.png'),
   'c3w':up('cut_3c.png',0.55,'u3w.png'),'c3k':up('cut_3c.png',0.75,'u3k.png'),
   'c4w':up('cut_4.png',0.55,'u4w.png'),'c4k':up('cut_4.png',0.72,'u4k.png')}
def P(k,cx=260,max_w=620,hfrac=0.9,seed=0): return (U[k],seed,cx,max_w,hfrac)
SL=[
 (P('c5w',cx=300,max_w=560,hfrac=0.8),[('m','SALES MEIN'),('l-hl','ATTITUDE HI'),('xl-a','ALTITUDE'),('m','HAI.')]),
 (P('c3k',cx=300,max_w=600,hfrac=0.92),[('m','25 SAAL FIELD MEIN'),('m','EK BAAT DEKHI:'),('div',''),('s','TALENT SABME HOTA HAI.'),('l-hl','FARAK'),('m-a','ATTITUDE KA HAI.')]),
 (P('c4f',cx=275,max_w=520,hfrac=0.95),[('xl-a','1.'),('m','"NA" SUNKAR'),('m','MOOD MAT GIRAO.'),('div',''),('m','AGLA CALL'),('l-hl','USI JOSH SE.')]),
 (P('c5k',cx=300,max_w=600,hfrac=0.92),[('xl-a','2.'),('m','DOCTOR WAIT KARAYE?'),('m','SHIKAYAT NAHI.'),('div',''),('l-hl','TAYYARI KARO.'),('s','WAIT KA TIME'),('m-a','PREP KA TIME HAI.')]),
 (P('c3m',cx=320,max_w=600,hfrac=0.85),[('xl-a','3.'),('m','DRESS AUR BAAT'),('m','DONO SAAF.'),('div',''),('l-hl','PEHLI NAZAR'),('m-a','BHAROSA BANATI HAI.')]),
 (P('c5m',cx=300,max_w=580,hfrac=0.86),[('m','ATTITUDE'),('m','KOI SIKHATA NAHI.'),('div',''),('s','ROZ SUBAH'),('l-hl','KHUD CHUNNA'),('m-a','PADTA HAI.'),('sign','Vinay Pandey')]),
]
os.makedirs('attitude',exist_ok=True)
for i,(ph,lines) in enumerate(SL,1):
    S.render(lines,ph,'gold',i,len(SL),f'attitude/attitude_{i}.jpg',seed=i*7)
ims=[Image.open(f'attitude/attitude_{i}.jpg').resize((360,450)) for i in range(1,len(SL)+1)]
sh=Image.new('RGB',(370*len(ims),450),'white')
for k,im in enumerate(ims): sh.paste(im,(k*370,0))
sh.save('attitude_sheet.jpg')
