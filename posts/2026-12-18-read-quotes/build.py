import asyncio, json
from playwright.async_api import async_playwright
S=[
 ("p1.jpg","50% 30%","Every great <em>marketer</em> was a curious <em>student</em> first."),
 ("p2.jpg","50% 30%","Aim higher than your target. The <em>market rewards</em> those who reach."),
 ("p3.jpg","50% 25%","One <em>good idea</em>, picked at the right time, can change a whole year of sales."),
 ("p4.jpg","50% 35%","Read your <em>customer</em> the way you read a good book: with full attention, till the <em>last page</em>."),
 ("p5.jpg","50% 30%","Marketing is not what you sell. It is the <em>story</em> people remember."),
]
CSS="""
@font-face{font-family:Pop;src:url(Poppins-Bold.ttf);font-weight:700}
@font-face{font-family:Pop;src:url(Poppins-Medium.ttf);font-weight:500}
@font-face{font-family:PF;src:url(playfairb.ttf)}
html,body{margin:0}
.c{position:relative;width:1080px;height:1350px;overflow:hidden;background:#0B1F3A}
.ph{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.top{position:absolute;inset:0 0 auto 0;height:300px;background:linear-gradient(rgba(6,12,28,.55),rgba(6,12,28,0))}
.bot{position:absolute;inset:auto 0 0 0;height:640px;background:linear-gradient(rgba(6,12,28,0),rgba(6,12,28,.78) 42%,rgba(6,12,28,.94))}
.badge{position:absolute;top:40px;left:40px;display:flex;align-items:center}
.circ{width:176px;height:176px;border-radius:50%;background:radial-gradient(#12284a,#060c1c);border:4px solid #D6A63E;overflow:hidden;position:relative;z-index:2;box-shadow:0 6px 18px rgba(0,0,0,.5)}
.circ img{position:absolute;width:250px;left:-36px;top:-16px}
.pill{margin-left:-40px;padding:16px 34px 16px 64px;border-radius:0 60px 60px 0;background:rgba(10,20,40,.92);border:2px solid #D6A63E;border-left:none}
.t1{font-family:Pop;font-weight:700;font-size:33px;color:#fff;letter-spacing:.3px;line-height:1.15}
.t2{font-family:Pop;font-weight:500;font-size:27px;color:#E9B949;line-height:1.3}
.qm{position:absolute;left:72px;bottom:%QM%px;font-family:PF;font-size:150px;color:#E9B949;line-height:1}
.q{position:absolute;left:72px;right:90px;bottom:200px;font-family:PF;font-size:%FS%px;line-height:1.22;color:#fff;text-shadow:0 3px 12px rgba(0,0,0,.6)}
.q em{font-style:normal;color:#F2C04E}
.rule{width:120px;height:5px;background:#D6A63E;margin-top:34px}
.foot{position:absolute;left:72px;right:72px;bottom:58px;display:flex;justify-content:space-between;font-family:Pop;font-weight:500;font-size:29px;color:#fff}
.foot b{color:#E9B949;font-weight:700}
.swipe{position:absolute;right:60px;bottom:112px;font-family:Pop;font-weight:700;font-size:26px;color:#E9B949;letter-spacing:2px}
"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1350})
    for i,(img,pos,q) in enumerate(S,1):
      n=len(q.replace('<em>','').replace('</em>',''))
      fs=72 if n<60 else 64 if n<80 else 58
      extra = '<div class="swipe">SWIPE &rarr;</div>' if i==1 else ''
      last = i==len(S)
      foot = '<span>Follow <b>@marketingguru_vp</b></span>' if last else '<span>&mdash; Vinay Kumar Pandey &nbsp;|&nbsp; The Marketing Guru</span>'
      html=f"""<!doctype html><html><head><meta charset=utf-8><style>{CSS.replace('%FS%',str(fs))}</style></head><body><div class=c>
<img class=ph src="{img}" style="object-position:{pos}"><div class=top></div><div class=bot></div>
<div class=badge><div class=circ><img src="logo.png"></div><div class=pill><div class=t1>THE MARKETING GURU</div><div class=t2>Vinay Kumar Pandey</div></div></div>
<div class=q id=q>{q}<div class=rule></div></div>{extra}
<div class=foot>{foot}<b>{i}/{len(S)}</b></div></div></body></html>"""
      html=html.replace('%QM%','0')
      open(f'_s{i}.html','w').write(html)
      await pg.goto('file://'+__import__('os').path.abspath(f'_s{i}.html')); await pg.wait_for_timeout(300)
      h=await pg.evaluate("document.getElementById('q').getBoundingClientRect().top")
      await pg.evaluate(f"document.querySelector('.qm')||0")
      await pg.evaluate(f"""(()=>{{const d=document.createElement('div');d.className='qm';d.textContent='\u201c';d.style.bottom=(1350-{h}-30)+'px';document.querySelector('.c').appendChild(d)}})()""")
      await pg.screenshot(path=f'VP_Read_Carousel_{i}.png')
    await b.close()
asyncio.run(main())
