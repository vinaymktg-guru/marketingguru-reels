import asyncio, sys
src=open('/home/claude/mbc/gen.py').read(); exec(src[:src.index('files={}')])
from playwright.async_api import async_playwright
OUT=sys.argv[1]
FONT="@font-face{font-family:Outfit;src:url(file:///home/claude/fonts/Outfit.ttf);font-weight:100 900}body{margin:0;background:transparent}"
badge=f'''<div style="width:200px;height:200px;border-radius:999px;background:#FFFFFF;border:6px solid {GOLD};box-sizing:border-box;display:flex;flex-direction:column;align-items:center;justify-content:center;font-family:Outfit;box-shadow:0 4px 14px rgba(0,0,0,.18)">{MARK(PLUM,GOLD,92)}<div style="margin-top:2px;font-size:25px;font-weight:600;color:{PLUM};letter-spacing:-0.5px;line-height:1">mera bachcha</div></div>'''
def card(pill,title,sub,note,uid):
    return f'''<div style="width:1080px;height:651px;box-sizing:border-box;background:{PLUM};font-family:Outfit;display:flex;align-items:center;gap:40px;padding:0 64px">
<div style="flex:1">
<div style="display:inline-block;background:{GOLD};color:{PLUM};border-radius:999px;padding:10px 28px;font-size:30px;font-weight:700;letter-spacing:4px">{pill}</div>
<div style="margin-top:26px;font-size:76px;line-height:1.04;font-weight:700;color:#FFFFFF;letter-spacing:-2px">{title}</div>
<div style="margin-top:20px;font-size:36px;line-height:1.3;color:#F3DCE7">{sub}</div>
<div style="margin-top:22px;font-size:28px;line-height:1.35;color:{GOLD};font-weight:600">{note}</div>
</div>
<div style="flex:none">{MAA(300,"spoon",uid)}</div></div>'''
items={
 "badge":(badge,200,200),
 "card1":(card("MISTAKE 02","Baar baar doodh pilana","Pet hamesha doodh se bhara, to khane ki bhookh kam.","Maa ka doodh jaari rakhein, bas khane ka time tay karein.","c1"),1080,651),
 "card2":(card("BETTER CHOICE","Feeding routine rakhein","Doodh aur khane ka time roz ek jaisa.","Bhookh lagegi, to bachcha khana khushi se khaayega.","c2"),1080,651),
}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files"])
        for k,(h,w,hh) in items.items():
            pg=await b.new_page(viewport={"width":w,"height":hh})
            open(f"{OUT}/{k}.html","w").write(f"<!doctype html><html><head><meta charset=utf-8><style>{FONT}</style></head><body>{h}</body></html>")
            await pg.goto(f"file://{OUT}/{k}.html"); await pg.wait_for_timeout(300)
            await pg.screenshot(path=f"{OUT}/{k}.png",omit_background=True)
        await b.close()
asyncio.run(main())
