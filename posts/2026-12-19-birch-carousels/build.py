import asyncio, os, sys, json
from PIL import Image
from playwright.async_api import async_playwright
# crop boxes (x0,y0,w) in photo pixels, 4:5
CROPS={'p1':('p1.jpg',0,100,1659),'p2':('p2.jpg',0,100,1659),'p3':('p3.jpg',230,330,1200),
 'p3t':('p3.jpg',430,420,880),'p4':('p4.jpg',0,0,1659),'p5':('p5.jpg',120,300,1100),'p5t':('p5.jpg',230,450,800)}
for k,(f,x,y,w) in CROPS.items():
    h=int(w*1.25); Image.open(f).crop((x,y,x+w,y+h)).resize((1080,1350),Image.LANCZOS).save(f'c_{k}.jpg',quality=95)
CSS="""
@font-face{font-family:Pop;src:url(Poppins-Bold.ttf);font-weight:700}
@font-face{font-family:Pop;src:url(Poppins-Medium.ttf);font-weight:500}
@font-face{font-family:PF;src:url(playfairb.ttf)}
html,body{margin:0}
.c{position:relative;width:1080px;height:1350px;overflow:hidden;background:#0B1F3A}
.ph{position:absolute;inset:0;width:100%;height:100%}
.top{position:absolute;inset:0 0 auto 0;height:300px;background:linear-gradient(rgba(6,12,28,.55),rgba(6,12,28,0))}
.bot{position:absolute;inset:auto 0 0 0;height:720px;background:linear-gradient(rgba(6,12,28,0),rgba(6,12,28,.82) 40%,rgba(6,12,28,.96))}
.badge{position:absolute;top:40px;left:40px;display:flex;align-items:center}
.badge.r{left:auto;right:40px;flex-direction:row-reverse}
.circ{width:176px;height:176px;border-radius:50%;background:radial-gradient(#12284a,#060c1c);border:4px solid #D6A63E;overflow:hidden;position:relative;z-index:2;box-shadow:0 6px 18px rgba(0,0,0,.5)}
.circ img{position:absolute;width:250px;left:-36px;top:-16px}
.pill{margin-left:-40px;padding:16px 34px 16px 64px;border-radius:0 60px 60px 0;background:rgba(10,20,40,.92);border:2px solid #D6A63E;border-left:none}
.r .pill{margin-left:0;margin-right:-40px;padding:16px 64px 16px 34px;border-radius:60px 0 0 60px;border:2px solid #D6A63E;border-right:none;text-align:right}
.t1{font-family:Pop;font-weight:700;font-size:33px;color:#fff;line-height:1.15}
.t2{font-family:Pop;font-weight:500;font-size:27px;color:#E9B949;line-height:1.3}
.q{position:absolute;left:72px;right:80px;bottom:150px}
.lab{display:inline-block;font-family:Pop;font-weight:700;font-size:28px;letter-spacing:3px;color:#0B1F3A;background:#E9B949;padding:8px 22px;border-radius:40px;margin-bottom:22px}
.h{font-family:PF;font-size:%FS%px;line-height:1.15;color:#fff;text-shadow:0 3px 12px rgba(0,0,0,.6)}
.h em{font-style:normal;color:#F2C04E}
.s{font-family:Pop;font-weight:500;font-size:36px;line-height:1.4;color:#EDEFF5;margin-top:22px;text-shadow:0 2px 10px rgba(0,0,0,.7)}
.s b{color:#F2C04E;font-weight:700}
.rule{width:120px;height:5px;background:#D6A63E;margin-top:30px}
.foot{position:absolute;left:72px;right:72px;bottom:58px;display:flex;justify-content:space-between;font-family:Pop;font-weight:500;font-size:29px;color:#fff}
.foot b{color:#E9B949;font-weight:700}
.swipe{position:absolute;right:72px;bottom:112px;font-family:Pop;font-weight:700;font-size:26px;color:#E9B949;letter-spacing:2px}
"""
async def run(name, S, handle):
  async with async_playwright() as p:
    b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1350})
    os.makedirs(name,exist_ok=True)
    for i,(img,side,lab,h,s) in enumerate(S,1):
      n=len(h.replace('<em>','').replace('</em>',''))
      fs=86 if n<22 else 76 if n<40 else 66
      extra='<div class="swipe">SWIPE &rarr;</div>' if i==1 else ''
      foot=f'<span>Follow <b>{handle}</b></span>' if i==len(S) else '<span>&mdash; Vinay Kumar Pandey &nbsp;|&nbsp; The Marketing Guru</span>'
      html=f"""<!doctype html><html><head><meta charset=utf-8><style>{CSS.replace('%FS%',str(fs))}</style></head><body><div class=c>
<img class=ph src="c_{img}.jpg"><div class=top></div><div class=bot></div>
<div class="badge {side}"><div class=circ><img src="logo.png"></div><div class=pill><div class=t1>THE MARKETING GURU</div><div class=t2>Vinay Kumar Pandey</div></div></div>
<div class=q><div class=lab>{lab}</div><div class=h>{h}</div><div class=s>{s}</div><div class=rule></div></div>{extra}
<div class=foot>{foot}<b>{i}/{len(S)}</b></div></div></body></html>"""
      open('_s.html','w').write(html)
      await pg.goto('file://'+os.path.abspath('_s.html')); await pg.wait_for_timeout(300)
      await pg.screenshot(path=f'{name}/{name}_{i}.jpg',type='jpeg',quality=92)
    await b.close()
  ims=[Image.open(f'{name}/{name}_{i}.jpg').resize((360,450)) for i in range(1,len(S)+1)]
  sh=Image.new('RGB',(370*len(ims),450),'white')
  for k,im in enumerate(ims): sh.paste(im,(k*370,0))
  sh.save(f'{name}_sheet.jpg')
POSTS=json.load(open(sys.argv[1]))
for name,(handle,S) in POSTS.items(): asyncio.run(run(name,S,handle))
