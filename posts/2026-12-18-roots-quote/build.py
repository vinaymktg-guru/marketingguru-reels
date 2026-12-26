# Single quote post: Vinay in B&W on a colour background (bw_color.jpg made with rembg masks).
import asyncio, os
from playwright.async_api import async_playwright
Q='Everyone wants the <em>bright lights</em>. Very few are ready to <em>grow roots</em> in the dark, where no one claps and no one watches. That\'s exactly where <em>winners are built</em>.'
HTML=f"""<!doctype html><html><head><meta charset=utf-8><style>
@font-face{{font-family:Pop;src:url(Poppins-Bold.ttf);font-weight:700}}
@font-face{{font-family:Pop;src:url(Poppins-Medium.ttf);font-weight:500}}
@font-face{{font-family:PF;src:url(playfairb.ttf)}}
html,body{{margin:0}}
.c{{position:relative;width:1080px;height:1350px;overflow:hidden;background:#0B1F3A}}
.ph{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 50%}}
.top{{position:absolute;inset:0 0 auto 0;height:280px;background:linear-gradient(rgba(6,12,28,.55),rgba(6,12,28,0))}}
.bot{{position:absolute;inset:auto 0 0 0;height:700px;background:linear-gradient(rgba(6,12,28,0),rgba(6,12,28,.85) 40%,rgba(6,12,28,.97))}}
.badge{{position:absolute;top:40px;left:40px;display:flex;align-items:center}}
.circ{{width:176px;height:176px;border-radius:50%;background:radial-gradient(#12284a,#060c1c);border:4px solid #D6A63E;overflow:hidden;position:relative;z-index:2;box-shadow:0 6px 18px rgba(0,0,0,.5)}}
.circ img{{position:absolute;width:250px;left:-36px;top:-16px}}
.pill{{margin-left:-40px;padding:16px 34px 16px 64px;border-radius:0 60px 60px 0;background:rgba(10,20,40,.92);border:2px solid #D6A63E;border-left:none}}
.t1{{font-family:Pop;font-weight:700;font-size:33px;color:#fff;line-height:1.15}}
.t2{{font-family:Pop;font-weight:500;font-size:27px;color:#E9B949;line-height:1.3}}
.qm{{font-family:PF;font-size:150px;color:#E9B949;line-height:.6;height:70px}}
.q{{position:absolute;left:68px;right:68px;bottom:150px;font-family:Pop;font-weight:700;font-size:47px;line-height:1.32;letter-spacing:-.2px;color:#fff;text-shadow:0 3px 14px rgba(0,0,0,.75)}}
.q em{{font-style:normal;color:#F2C04E}}
.rule{{width:120px;height:5px;background:#D6A63E;margin-top:30px}}
.foot{{position:absolute;left:72px;right:72px;bottom:58px;display:flex;justify-content:space-between;font-family:Pop;font-weight:500;font-size:28px;color:#fff}}
.foot b{{color:#E9B949;font-weight:700}}
</style></head><body><div class=c>
<img class=ph src="bw_color_close.jpg"><div class=top></div><div class=bot></div>
<div class=badge><div class=circ><img src="logo.png"></div><div class=pill><div class=t1>THE MARKETING GURU</div><div class=t2>Vinay Kumar Pandey</div></div></div>
<div class=q><div class=qm>&ldquo;</div>{Q}<div class=rule></div></div>
<div class=foot><span>&mdash; Vinay Kumar Pandey</span><b>@marketingguru_vp</b></div>
</div></body></html>"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1350})
    open('_s.html','w').write(HTML)
    await pg.goto('file://'+os.path.abspath('_s.html')); await pg.wait_for_timeout(400)
    await pg.screenshot(path='VP_Roots_Quote.png'); await b.close()
asyncio.run(main())
